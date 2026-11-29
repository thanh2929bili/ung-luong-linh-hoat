# -*- coding: utf-8 -*-
import json, math, string, pathlib
from gen_core import *

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "du_lieu_ung_luong.json"
OUT.parent.mkdir(exist_ok=True)

KU_COLS = [c[0] for c in T["khoan_ung"]["cols"]]
emps = build_active_employees()
EMP = {e["ma_nv"]: e for e in emps}
for e in emps:
    e["pattern"] = gen_pattern(only_forced_k={5, 13, 20}) if e["ma_nv"] == "CN0003" else gen_pattern()

# 3 công nhân DN03 dùng chung một thiết bị, cùng yêu cầu ứng trong 12 phút (kịch bản gian lận minh họa)
cand = [e for e in emps if e["ma_dn"] == "DN03" and months_between(e["vao_lam"], SNAP) >= 12
        and e["luong"] >= 9000000 and e["dk"] <= dt.date(2026, 11, 1)]
TRIO = rng.sample(cand, 3)
TRIO_DEVICE = "TB-9C41AF"
TRIO_TIMES = [(9, 12, 41), (9, 17, 8), (9, 23, 55)]
TRIO_IDS = {e["ma_nv"] for e in TRIO}

HOURS = list(range(6, 22))
HW = [6, 12, 8, 4, 3, 10, 6, 3, 3, 4, 7, 12, 12, 9, 5, 3]


def rand_time():
    return rng.choices(HOURS, HW)[0], rng.randint(0, 59), rng.randint(0, 59)


def build(e, cyc, d, F, yc, hms, device=None):
    luong = e["luong"]
    tn = months_between(e["vao_lam"], d)
    kiem = round(luong / P["Ngay_cong_chuan"] * F)
    ok = tn >= P["Tham_nien_toi_thieu"]
    han = int(min(kiem * P["Ty_le_han_muc"], P["Tran_ung"]) // 1000 * 1000) if ok else 0
    r = dict.fromkeys(KU_COLS)
    r.update(ma_nv=e["ma_nv"], ma_dn=e["ma_dn"], ky_luong=cyc["ma"],
             thoi_diem_yeu_cau=dt.datetime(d.year, d.month, d.day, *hms), ngay_cong_luc_ung=F,
             tham_nien_luc_ung_thang=tn, luong_da_kiem_luc_ung=kiem, han_muc_luc_ung=han,
             so_tien_yeu_cau=yc, thiet_bi_id=device or e["device"], so_tien_duyet=0, phi=0,
             so_tien_khau_tru=0, so_tien_da_thu=0, so_du_no=0)
    if not ok:
        r.update(trang_thai_xet_duyet="tu_choi", ly_do_tu_choi="chua_du_tham_nien")
        return r
    M = min(yc, han)
    fee = int(max(P["Phi_toi_thieu"], round(P["Ty_le_phi"] * M)))
    ndays = int(P["Chu_ky_luong"] - round(F * P["Chu_ky_luong"] / P["Ngay_cong_chuan"]) + P["Ngay_cho_tra_luong"])
    S = he_so(tn)
    r.update(trang_thai_xet_duyet="duyet_du" if M >= yc else "duyet_mot_phan", so_tien_duyet=M, phi=fee,
             so_tien_khau_tru=M + fee, so_ngay_ung=ndays,
             lai_suat_quy_doi_nam=round(fee / M * 365 / ndays, 6), he_so_rui_ro_tham_nien=S,
             ma_doi_tac=e["dt"], ngay_khau_tru_du_kien=cyc["pay"])
    for k, key in (("lac_quan", "LQ"), ("co_so", "CS"), ("bi_quan", "BQ")):
        r[f"ton_that_ky_vong_{k}"] = round(M * min(1, P[f"Xs_{key}"] * S) * (1 - P[f"Thu_hoi_{key}"]), 2)
    return r


rows = []
# ---- Yêu cầu của công nhân đang làm ----
for cyc in CYC:
    ws = wdays(2026, cyc["m"])
    for e in emps:
        if e["ma_nv"] == "CN0003" or (cyc["ma"] == "2026-11" and e["ma_nv"] in TRIO_IDS):
            continue
        if rng.random() > P_REQ:
            continue
        F0 = rng.randint(6, 22)
        d = ws[F0 - 1]
        if e["dk"] > d:
            continue
        if cyc["closed"]:
            F = F0
        else:
            F = cong_den_ngay(e["pattern"], d)
            if F < 5:
                continue
        yc = rng.choices(AMTS, AMTW)[0]
        rows.append(build(e, cyc, d, F, yc, rand_time()))

# ---- Nhân vật mẫu CN0003: lịch sử tháng 9 và 10, kỳ 11 chưa ứng để chạy demo ----
pe = EMP["CN0003"]
rows.append(build(pe, CYC_BY["2026-09"], wdays(2026, 9)[17], 18, 1500000, (19, 12, 5)))
rows.append(build(pe, CYC_BY["2026-10"], wdays(2026, 10)[15], 16, 1000000, (18, 40, 22)))

# ---- Bộ ba cùng thiết bị ngày 26/11 ----
d26 = dt.date(2026, 11, 26)
for e, hms in zip(TRIO, TRIO_TIMES):
    rows.append(build(e, CYC_BY["2026-11"], d26, cong_den_ngay(e["pattern"], d26), 3000000, hms, device=TRIO_DEVICE))

# ---- Công nhân đã nghỉ việc đột xuất trước kỳ lương (chỉ các kỳ đã đóng) ----
quitters = []
qid = 3000
for cyc in CYC[:2]:
    appr = [r for r in rows if r["ky_luong"] == cyc["ma"] and r["so_tien_duyet"] > 0]
    nq = round(0.016 * len(appr))
    cw = Counter(r["ma_dn"] for r in appr)
    ws = wdays(2026, cyc["m"])
    for _ in range(nq):
        while True:
            ma = rng.choices(list(cw), list(cw.values()))[0]
            c = COMP_BY[ma]
            F0 = rng.randint(6, 22)
            d = ws[F0 - 1]
            tn = int(min(84, max(3, 1 + rng.expovariate(1 / 20))))
            if rng.random() > he_so(tn) / 2.0:
                continue
            e = gen_emp(c, tenure=tn, ref=d)
            if months_between(e["vao_lam"], d) < 3 or c["hop"] + D(days=2) > d:
                continue
            if (d - D(days=1) - max(c["hop"], e["vao_lam"])).days < 0:
                continue
            e["dk"] = gen_dk(e, c, d - D(days=1))
            break
        qid += 1
        e.update(ma_nv=f"CN{qid:04d}", sdt=f"0900{qid:06d}", trang_thai="da_nghi_viec",
                 nghi_viec=d + D(days=rng.randint(1, max(1, (cyc["pay"] - d).days - 1))))
        quitters.append(e)
        EMP[e["ma_nv"]] = e
        rows.append(build(e, cyc, d, F0, rng.choices(AMTS, AMTW)[0], rand_time()))

# ---- Mã yêu cầu, mã giao dịch, mã tham chiếu đối tác ----
rows.sort(key=lambda r: (r["thoi_diem_yeu_cau"], r["ma_nv"]))
used = set()
pd_seq = Counter()
for i, r in enumerate(rows, 1):
    r["ma_yeu_cau"] = f"YC-{i:06d}"
    if r["so_tien_duyet"] > 0:
        while True:
            code = "UL-" + "".join(rng.choice(string.ascii_uppercase + string.digits) for _ in range(6))
            if code not in used:
                used.add(code)
                break
        r["ma_giao_dich"] = code
        r["thoi_diem_giai_ngan"] = r["thoi_diem_yeu_cau"] + D(seconds=rng.randint(4, 40))
        key = (r["ma_doi_tac"], r["thoi_diem_giai_ngan"].date())
        pd_seq[key] += 1
        r["ma_tham_chieu_doi_tac"] = f"{r['ma_doi_tac']}-{key[1]:%Y%m%d}-{pd_seq[key]:05d}"

# ---- Thu hồi / khấu trừ ----
BATCH = {}
for cyc in CYC:
    if cyc["closed"]:
        for c in COMPS:
            BATCH[(c["ma"], cyc["ma"])] = cyc["pay"] + D(days=rng.choice([1, 1, 2]))
BATCH[("DN03", "2026-10")] = CYC_BY["2026-10"]["han"] + D(days=2)     # DN03 hoàn trễ 2 ngày


def settle(r):
    cyc = CYC_BY[r["ky_luong"]]
    if r["so_tien_duyet"] == 0:
        return
    kt = r["so_tien_khau_tru"]
    e = EMP[r["ma_nv"]]
    if not cyc["closed"]:
        r.update(trang_thai_thu_hoi="cho_khau_tru", so_tien_da_thu=0, so_du_no=kt)
        return
    if e["trang_thai"] == "da_nghi_viec":
        frac = rng.choice([0, 0.25, 0.5, 0.75, 1.0])
        da = kt if frac == 1.0 else int(kt * frac)
        r["ly_do_thu_thieu"] = "nghi_viec_dot_xuat"
        if da > 0:
            r["ngay_khau_tru_thuc_te"] = cyc["pay"] + D(days=rng.randint(0, 10))
            r["ngay_nen_tang_nhan_tien"] = r["ngay_khau_tru_thuc_te"] + D(days=rng.randint(1, 2))
    elif rng.random() < P["DN_CS"]:
        da = 0
        r["ly_do_thu_thieu"] = "doanh_nghiep_chua_hoan"
    else:
        da = kt
        r["ngay_khau_tru_thuc_te"] = cyc["pay"]
        r["ngay_nen_tang_nhan_tien"] = BATCH[(r["ma_dn"], cyc["ma"])]
    r["so_tien_da_thu"] = da
    r["so_du_no"] = kt - da
    if kt - da > 0:
        r["so_ngay_qua_han"] = (SNAP - cyc["han"]).days
        r["trang_thai_thu_hoi"] = "no_xau" if r["so_ngay_qua_han"] > P["Ngay_no_xau"] else "dang_thu_hoi"
    else:
        r["trang_thai_thu_hoi"] = "da_khau_tru"


for r in rows:
    settle(r)
# Nhân vật mẫu: hai khoản cũ đã khấu trừ đủ, đúng hạn
for r in rows:
    if r["ma_nv"] == "CN0003":
        assert r["trang_thai_thu_hoi"] == "da_khau_tru", r

# ---------------- Bảng nhan_vien / cham_cong / doanh_nghiep ----------------
t_nv = []
for e in sorted(emps + quitters, key=lambda x: x["ma_nv"]):
    end = e["nghi_viec"] or SNAP
    t_nv.append(dict(ma_nv=e["ma_nv"], ho_ten=e["ho_ten"], so_dien_thoai=e["sdt"], ma_dn=e["ma_dn"], bo_phan=e["bo_phan"],
                     luong_thang=e["luong"], ngay_vao_lam=e["vao_lam"], tham_nien_thang=months_between(e["vao_lam"], end),
                     ngay_dang_ky=e["dk"], ma_doi_tac_nhan_tien=e["dt"], tai_khoan_nhan_tien=e["tk"],
                     trang_thai=e["trang_thai"], ngay_nghi_viec=e["nghi_viec"]))

t_cc = []
for e in emps:
    pat = e["pattern"]
    cong = sum(1 for ch in pat if ch in "XP")
    nganh = COMP_BY[e["ma_dn"]]["nganh"]
    t_cc.append(dict(ma_nv=e["ma_nv"], ky_luong="2026-11", ngay_cong_chuan=26, ngay_cong_den_hien_tai=cong,
                     ngay_nghi_co_phep=pat.count("P"), ngay_nghi_khong_luong=pat.count("K"),
                     gio_tang_ca=max(0, int(rng.gauss(OT_MEAN[nganh], 7) * cong / 23)),
                     so_lan_di_muon=rng.choices([0, 1, 2, 3, 4], [50, 25, 12, 8, 5])[0], mau_cham_cong=pat,
                     luong_ngay=round(e["luong"] / 26), luong_da_kiem=round(e["luong"] / 26 * cong),
                     cap_nhat_luc=sync_time(e["ma_dn"])))

# Tài khoản quản trị
t_tk = []
mgr_of = {}
for c in COMPS:
    for k in range(1, 3 if c["ma"] == "DN05" else 2):
        ma_tk = f"QL-{c['ma']}-{k:02d}"
        mgr_of.setdefault(c["ma"], ma_tk)
        t_tk.append(dict(ma_tai_khoan=ma_tk, ho_ten=gen_name(rng.random() < 0.5), vai_tro="quan_ly_cong_ty", ma_dn=c["ma"],
                         email=f"ql{k}.{c['ma'].lower()}@{c['ma'].lower()}.example", trang_thai="hoat_dong",
                         lan_dang_nhap_cuoi=dt.datetime(2026, 11, rng.choice([25, 26, 27]), rng.randint(7, 9), rng.randint(0, 59), rng.randint(0, 59))))
OPS = ["VH-01", "VH-02", "VH-03", "VH-04"]
for k, ma_tk in enumerate(OPS, 1):
    t_tk.append(dict(ma_tai_khoan=ma_tk, ho_ten=gen_name(rng.random() < 0.5), vai_tro="van_hanh_nen_tang", ma_dn=None,
                     email=f"vh{k:02d}@ungluong.example", trang_thai="hoat_dong",
                     lan_dang_nhap_cuoi=dt.datetime(2026, 11, rng.choice([26, 27]), rng.randint(8, 9), rng.randint(0, 59), rng.randint(0, 59))))

active = Counter(e["ma_dn"] for e in emps)
t_dn = []
for c in COMPS:
    t_dn.append(dict(ma_dn=c["ma"], ten=f"Công ty TNHH {TEN_NGANH[c['nganh']]} {c['ma']}", nganh=c["nganh"], tinh_thanh=c["tinh"],
                     ngay_ky_hop_dong=c["hop"], tong_nhan_su=c["tong"], so_nv_dang_ky=active[c["ma"]],
                     ty_le_dang_ky=round(active[c["ma"]] / c["tong"], 4), phi_dich_vu_moi_nv=P["Phi_dich_vu_DN"],
                     hinh_thuc_dong_bo=c["sync"], dong_bo_cham_cong_lan_cuoi=sync_time(c["ma"]), trang_thai="hoat_dong",
                     nguoi_lien_he=mgr_of[c["ma"]], email_lien_he=f"ql1.{c['ma'].lower()}@{c['ma'].lower()}.example"))

# ---------------- Kỳ lương, đối tác, cấu hình ----------------
t_ky = [dict(ma_ky=c["ma"], ten_ky=f"Kỳ lương tháng {c['m']}/2026", ngay_bat_dau=c["s"], ngay_chot_cong=c["e"],
             ngay_tra_luong=c["pay"], han_hoan_tien=c["han"], trang_thai="da_dong" if c["closed"] else "dang_mo") for c in CYC]
t_dt = [dict(ma_doi_tac="DT01", ten="Ngân hàng đối tác A", loai="ngan_hang", phi_chuyen_tien=P["Chi_phi_chuyen_tien"], trang_thai="hoat_dong"),
        dict(ma_doi_tac="DT02", ten="Ví điện tử đối tác B", loai="vi_dien_tu", phi_chuyen_tien=P["Chi_phi_chuyen_tien"], trang_thai="hoat_dong"),
        dict(ma_doi_tac="DT03", ten="Ví điện tử đối tác C", loai="vi_dien_tu", phi_chuyen_tien=P["Chi_phi_chuyen_tien"], trang_thai="hoat_dong")]
t_cfg = [dict(ma_tham_so=a, nhom=b, ten_hien_thi=c, gia_tri=d, kieu=e, mo_ta=f, nguon=g) for a, b, c, d, e, f, g in CFG]
t_tn = [dict(tu_thang=a, he_so=b) for a, b in TN]

# ---------------- Đối soát kỳ lương theo doanh nghiệp ----------------
t_dsk = []
for cyc in CYC:
    for c in COMPS:
        rs = [r for r in rows if r["ky_luong"] == cyc["ma"] and r["ma_dn"] == c["ma"] and r["so_tien_duyet"] > 0]
        if not rs:
            continue
        tong = sum(r["so_tien_khau_tru"] for r in rs)
        da = sum(r["so_tien_da_thu"] for r in rs)
        row = dict(ma_dn=c["ma"], ky_luong=cyc["ma"], ngay_tra_luong=cyc["pay"], han_hoan_tien=cyc["han"],
                   so_khoan_can_khau_tru=len(rs), so_nv_bi_khau_tru=len({r["ma_nv"] for r in rs}), tong_can_khau_tru=tong,
                   tong_da_hoan=da, tong_con_no=tong - da, ngay_hoan_thuc_te=None, so_ngay_tre=None)
        if not cyc["closed"]:
            row.update(trang_thai="cho_ky_luong", ghi_chu=f"Chờ trả lương ngày {cyc['pay']:%d/%m/%Y}, hạn hoàn tiền {cyc['han']:%d/%m/%Y}")
        else:
            b = BATCH[(c["ma"], cyc["ma"])]
            tre = max(0, (b - cyc["han"]).days)
            nno = sum(1 for r in rs if r["so_du_no"] > 0)
            notes = []
            if tre:
                notes.append(f"Hoàn trễ {tre} ngày so với hạn")
            if nno:
                notes.append(f"Còn nợ {nno} khoản ({tong - da:,} đ)".replace(",", "."))
            row.update(ngay_hoan_thuc_te=b, so_ngay_tre=tre, ghi_chu="; ".join(notes) or "Hoàn đủ, đúng hạn",
                       trang_thai="hoan_cham" if tre else ("hoan_thieu" if tong - da > 0 else "hoan_du_dung_han"))
        t_dsk.append(row)

# ---------------- Đối soát với ngân hàng/ví theo ngày ----------------
grp = defaultdict(list)
for r in rows:
    if r["ma_giao_dich"]:
        grp[(r["thoi_diem_giai_ngan"].date(), r["ma_doi_tac"])].append(r)
t_dsd = []
for (d, dtac), lst in sorted(grp.items()):
    n, s = len(lst), sum(x["so_tien_duyet"] for x in lst)
    row = dict(ngay=d, ma_doi_tac=dtac, so_lenh_he_thong=n, tong_tien_he_thong=s, so_lenh_doi_tac=n, tong_tien_doi_tac=s,
               chenh_lech=0, trang_thai="khop", ghi_chu=None)
    if n >= 2 and rng.random() < 0.04:
        x = rng.choice(lst)
        row.update(so_lenh_doi_tac=n - 1, tong_tien_doi_tac=s - x["so_tien_duyet"], chenh_lech=x["so_tien_duyet"])
        if (SNAP - d).days <= 2:
            row.update(trang_thai="lech_cho_xu_ly", ghi_chu=f"Lệnh {x['ma_giao_dich']} chưa có trên sao kê của đối tác")
        else:
            row.update(trang_thai="lech_da_xu_ly", ghi_chu=f"Lệnh {x['ma_giao_dich']} về chậm, đã đối soát lại sau 1 ngày")
    t_dsd.append(row)

# ---------------- Tổng hợp để đối chiếu ----------------
def ky_rows(ma):
    return [r for r in rows if r["ky_luong"] == ma]


def pnl(ma):
    rs = [r for r in ky_rows(ma) if r["so_tien_duyet"] > 0]
    n_nv = len(emps)
    giai = sum(r["so_tien_duyet"] for r in rs)
    rev = sum(r["phi"] for r in rs) + n_nv * P["Phi_dich_vu_DN"]
    fixed_var = len(rs) * P["Chi_phi_chuyen_tien"] + n_nv * P["Chi_phi_ekyc"] / P["So_thang_phan_bo"] \
        + sum(r["so_tien_duyet"] * r["so_ngay_ung"] for r in rs) * P["Lai_suat_von"] / 365
    out = {}
    for k, key in (("lac_quan", "LQ"), ("co_so", "CS"), ("bi_quan", "BQ")):
        loss = sum(r[f"ton_that_ky_vong_{k}"] for r in rs) + giai * P[f"DN_{key}"]
        var = fixed_var + loss
        contrib = (rev - var) / n_nv
        out[k] = dict(doanh_thu=rev, chi_phi=var + P["Chi_phi_co_dinh"], loi_nhuan=rev - var - P["Chi_phi_co_dinh"],
                      hoa_von=math.ceil(P["Chi_phi_co_dinh"] / contrib) if contrib > 0 else None)
    return out


t_th = []


def th(pv, ky, cs, gt, dv):
    t_th.append(dict(pham_vi=pv, ky_luong=ky, chi_so=cs, gia_tri=gt, don_vi=dv))


th("toan_he_thong", "2026-11", "so_doanh_nghiep", len(COMPS), "so")
th("toan_he_thong", "2026-11", "nhan_vien_dang_ky", len(emps), "nguoi")
for cyc in CYC:
    rs = ky_rows(cyc["ma"])
    ap = [r for r in rs if r["so_tien_duyet"] > 0]
    ky = cyc["ma"]
    th("toan_he_thong", ky, "so_yeu_cau", len(rs), "luot")
    th("toan_he_thong", ky, "so_duyet_du", sum(1 for r in rs if r["trang_thai_xet_duyet"] == "duyet_du"), "luot")
    th("toan_he_thong", ky, "so_duyet_mot_phan", sum(1 for r in rs if r["trang_thai_xet_duyet"] == "duyet_mot_phan"), "luot")
    th("toan_he_thong", ky, "so_tu_choi", sum(1 for r in rs if r["trang_thai_xet_duyet"] == "tu_choi"), "luot")
    th("toan_he_thong", ky, "so_luot_giai_ngan", len(ap), "luot")
    th("toan_he_thong", ky, "tong_giai_ngan", sum(r["so_tien_duyet"] for r in ap), "dong")
    th("toan_he_thong", ky, "tong_phi_nv", sum(r["phi"] for r in ap), "dong")
    th("toan_he_thong", ky, "tong_can_khau_tru", sum(r["so_tien_khau_tru"] for r in ap), "dong")
    apr = sum(r["lai_suat_quy_doi_nam"] for r in ap) / len(ap)
    th("toan_he_thong", ky, "lai_suat_quy_doi_tb", apr, "ty_le")
    if ky == "2026-11":
        th("toan_he_thong", ky, "vuot_nguong_tham_chieu", 1 if apr > P["Nguong_lai_suat"] else 0, "so")
th("toan_he_thong", "tat_ca", "tong_du_no", sum(r["so_du_no"] for r in rows), "dong")
for st in ("cho_khau_tru", "dang_thu_hoi", "no_xau"):
    th("toan_he_thong", "tat_ca", f"du_no_{st}", sum(r["so_du_no"] for r in rows if r["trang_thai_thu_hoi"] == st), "dong")
for c in COMPS:
    ap = [r for r in ky_rows("2026-11") if r["ma_dn"] == c["ma"] and r["so_tien_duyet"] > 0]
    th(c["ma"], "2026-11", "tong_nhan_su", c["tong"], "nguoi")
    th(c["ma"], "2026-11", "nhan_vien_dang_ky", active[c["ma"]], "nguoi")
    th(c["ma"], "2026-11", "so_luot_giai_ngan", len(ap), "luot")
    th(c["ma"], "2026-11", "tong_giai_ngan", sum(r["so_tien_duyet"] for r in ap), "dong")
    th(c["ma"], "2026-11", "tong_phi_nv", sum(r["phi"] for r in ap), "dong")
    th(c["ma"], "2026-11", "tong_can_khau_tru", sum(r["so_tien_khau_tru"] for r in ap), "dong")
    th(c["ma"], "2026-11", "phi_dich_vu_dn", active[c["ma"]] * P["Phi_dich_vu_DN"], "dong")
PL = pnl("2026-11")
for k, v in PL.items():
    for cs, gt in v.items():
        th(f"kich_ban_{k}", "2026-11", cs, gt, "so_nv" if cs == "hoa_von" else "dong")

# ---------------- Cảnh báo ----------------
alerts = []


def A(ts, muc, loai, tieu, mo, dl, did, tt, nguoi=None, xl=None, gc=None):
    alerts.append(dict(thoi_diem=ts, muc_do=muc, loai=loai, tieu_de=tieu, mo_ta=mo, doi_tuong_loai=dl, doi_tuong_id=did,
                       trang_thai=tt, nguoi_xu_ly=nguoi, xu_ly_luc=xl, ghi_chu_xu_ly=gc))


money = lambda x: f"{int(x):,}".replace(",", ".")
r03 = next(x for x in t_dsk if x["ma_dn"] == "DN03" and x["ky_luong"] == "2026-10")
A(dt.datetime.combine(r03["han_hoan_tien"] + D(days=1), dt.time(8, 0)), "canh_bao", "hoan_tien_cham",
  "DN03 hoàn tiền khấu trừ chậm 2 ngày",
  f"DN03 hoàn {money(r03['tong_da_hoan'])} đ của kỳ 2026-10 vào {r03['ngay_hoan_thuc_te']:%d/%m/%Y}, trễ {r03['so_ngay_tre']} ngày so với hạn {r03['han_hoan_tien']:%d/%m/%Y}.",
  "cong_ty", "DN03", "dang_xu_ly", "VH-02", None, "Đã nhắc doanh nghiệp, chờ văn bản giải trình")
apr_nov = next(x["gia_tri"] for x in t_th if x["chi_so"] == "lai_suat_quy_doi_tb" and x["ky_luong"] == "2026-11")
A(dt.datetime(2026, 11, 27, 8, 0), "canh_bao", "lai_suat_vuot_nguong", "Lãi suất quy đổi vượt ngưỡng tham chiếu",
  f"Chi phí quy đổi bình quân kỳ 2026-11 là {apr_nov * 100:.1f}%/năm, vượt ngưỡng tham chiếu {P['Nguong_lai_suat'] * 100:.0f}%/năm.",
  "he_thong", "he_thong", "moi")
A(dt.datetime(2026, 11, 6, 8, 0), "canh_bao", "lai_suat_vuot_nguong", "Lãi suất quy đổi vượt ngưỡng tham chiếu",
  "Chi phí quy đổi bình quân kỳ 2026-10 vượt ngưỡng tham chiếu.", "he_thong", "he_thong", "da_xu_ly", "VH-01",
  dt.datetime(2026, 11, 6, 15, 20), "Đã xem xét, giữ nguyên cấu hình; ghi vào phần thảo luận của báo cáo")
A(dt.datetime(2026, 11, 26, 9, 30), "canh_bao", "ung_lien_tiep", "3 tài khoản ứng liên tiếp trên cùng một thiết bị",
  f"{', '.join(sorted(TRIO_IDS))} (DN03) cùng thiết bị {TRIO_DEVICE} yêu cầu ứng 3.000.000 đ trong 12 phút ngày 26/11.",
  "nhan_vien", ",".join(sorted(TRIO_IDS)), "moi")
for ky, mucd, tt in (("2026-09", "nghiem_trong", "dang_xu_ly"), ("2026-10", "canh_bao", "moi")):
    lst = [r for r in rows if r["ky_luong"] == ky and r["so_du_no"] > 0]
    if lst:
        tot = sum(r["so_du_no"] for r in lst)
        if ky == "2026-09":
            A(dt.datetime(2026, 11, 7, 9, 0), mucd, "no_qua_han", f"{len(lst)} khoản kỳ {ky} chuyển nợ xấu",
              f"Quá hạn hơn {P['Ngay_no_xau']} ngày, còn phải thu {money(tot)} đ.", "he_thong", "he_thong", tt, "VH-03", None,
              "Đang thu hồi từ lương cuối và làm việc với doanh nghiệp")
        else:
            A(dt.datetime(2026, 11, 8, 9, 0), mucd, "no_qua_han", f"{len(lst)} khoản kỳ {ky} quá hạn đang thu hồi",
              f"Còn phải thu {money(tot)} đ sau hạn hoàn tiền {CYC_BY[ky]['han']:%d/%m/%Y}.", "he_thong", "he_thong", tt)
for x in t_dsd:
    if x["trang_thai"] == "lech_cho_xu_ly":
        A(dt.datetime.combine(x["ngay"], dt.time(23, 30)), "canh_bao", "doi_soat_lech",
          f"Đối soát lệch với {x['ma_doi_tac']} ngày {x['ngay']:%d/%m}", f"Chênh lệch {money(x['chenh_lech'])} đ. {x['ghi_chu']}.",
          "doi_tac", x["ma_doi_tac"], "moi")
    elif x["trang_thai"] == "lech_da_xu_ly":
        ts = dt.datetime.combine(x["ngay"], dt.time(23, 30))
        A(ts, "thong_tin", "doi_soat_lech", f"Đối soát lệch với {x['ma_doi_tac']} ngày {x['ngay']:%d/%m}",
          f"Chênh lệch {money(x['chenh_lech'])} đ. {x['ghi_chu']}.", "doi_tac", x["ma_doi_tac"], "da_xu_ly",
          rng.choice(OPS), ts + D(days=1, hours=rng.randint(9, 14)), "Đã đối soát lại, khớp")
alerts.sort(key=lambda a: a["thoi_diem"])
t_cb = []
for i, a in enumerate(alerts, 1):
    t_cb.append(dict(ma_canh_bao=f"CB-{i:04d}", **a))
    if a["trang_thai"] == "dang_xu_ly" and a["nguoi_xu_ly"] is None:
        a["nguoi_xu_ly"] = "VH-02"

# ---------------- Nhật ký hệ thống ----------------
log = []


def L(ts, tk, vt, hd, dtuong, ct, kq="thanh_cong"):
    log.append(dict(thoi_diem=ts, ma_tai_khoan=tk, vai_tro=vt, hanh_dong=hd, doi_tuong=dtuong, chi_tiet=ct, ket_qua=kq))


n_by_dn = Counter(e["ma_dn"] for e in emps)
recon_by_day = defaultdict(list)
for x in t_dsd:
    recon_by_day[x["ngay"]].append(x)
for day in range(1, 28):
    d = dt.date(2026, 11, day)
    prev = recon_by_day.get(d - D(days=1), [])
    L(dt.datetime(2026, 11, day, 2, 0, rng.randint(0, 40)), "HE_THONG", "he_thong", "chay_doi_soat_ngay", "doi_tac",
      f"Đối soát giải ngân ngày {d - D(days=1):%d/%m}: {sum(x['so_lenh_he_thong'] for x in prev)} lệnh, {sum(1 for x in prev if x['trang_thai'] != 'khop')} lệch")
    if d.weekday() != 6:
        for c in COMPS:
            if c["sync"] == "api":
                L(dt.datetime(2026, 11, day, 18, 0, rng.randint(0, 20)), "HE_THONG", "he_thong", "dong_bo_cham_cong_api", c["ma"],
                  f"Đồng bộ chấm công {n_by_dn[c['ma']]} bản ghi")
            else:
                t = SYNC_FILE[c["ma"]]
                L(dt.datetime(2026, 11, day, t.hour, t.minute, rng.randint(0, 59)) if day < 27 else dt.datetime.combine(d, t),
                  mgr_of[c["ma"]], "quan_ly_cong_ty", "tai_bang_cham_cong", c["ma"], f"Tải bảng chấm công ngày {d:%d/%m}, {n_by_dn[c['ma']]} dòng")
            if rng.random() < 0.8:
                L(dt.datetime(2026, 11, day, rng.randint(7, 9), rng.randint(0, 59), rng.randint(0, 59)), mgr_of[c["ma"]],
                  "quan_ly_cong_ty", "dang_nhap", c["ma"], "Đăng nhập giao diện quản lý công ty")
        L(dt.datetime(2026, 11, day, 8, rng.randint(0, 59), rng.randint(0, 59)), rng.choice(OPS), "van_hanh_nen_tang", "dang_nhap",
          "he_thong", "Đăng nhập giao diện vận hành")
        if d.weekday() == 4:
            L(dt.datetime(2026, 11, day, 16, rng.randint(0, 30), 0), "VH-01", "van_hanh_nen_tang", "xuat_bao_cao", "he_thong", "Xuất báo cáo tuần")
for day in (6, 9):
    for c in COMPS:
        if rng.random() < 0.6:
            L(dt.datetime(2026, 11, day, rng.randint(9, 16), rng.randint(0, 59), rng.randint(0, 59)), mgr_of[c["ma"]],
              "quan_ly_cong_ty", "xuat_file_doi_soat", c["ma"], "Xuất file đối soát kỳ 2026-10")
for i, a in enumerate(t_cb, 1):
    if a["trang_thai"] in ("dang_xu_ly", "da_xu_ly") and a["nguoi_xu_ly"] and a["thoi_diem"].date() >= dt.date(2026, 11, 1):
        L(a["xu_ly_luc"] or a["thoi_diem"] + D(hours=2), a["nguoi_xu_ly"], "van_hanh_nen_tang", "xu_ly_canh_bao", a["ma_canh_bao"],
          a["ghi_chu_xu_ly"] or "Tiếp nhận xử lý cảnh báo")
log = [x for x in log if x["thoi_diem"] <= SNAP_DT]
log.sort(key=lambda x: x["thoi_diem"])
t_nk = [dict(ma_nhat_ky=f"NK-{i:06d}", **x) for i, x in enumerate(log, 1)]

# ---------------- Gói lại ----------------
DB = dict(meta=dict(
    ten="Dữ liệu giả lập đồ án Fintech: Ứng lương linh hoạt", ngay_du_lieu=SNAP, thoi_diem_du_lieu=SNAP_DT,
    mui_gio="Asia/Ho_Chi_Minh (giờ Việt Nam, không ghi múi giờ trong chuỗi)", ky_luong_hien_tai="2026-11",
    ghi_chu="TOÀN BỘ LÀ DỮ LIỆU GIẢ LẬP phục vụ đồ án: tên người, doanh nghiệp, số điện thoại, email, tài khoản đều không có thật.",
    seed=2026, phien_ban="1.0"),
    ky_luong=t_ky, doi_tac_thanh_toan=t_dt, doanh_nghiep=t_dn, nhan_vien=t_nv, cham_cong=t_cc, khoan_ung=rows,
    doi_soat_ky_luong=t_dsk, doi_soat_doi_tac_ngay=t_dsd, canh_bao=t_cb, nhat_ky_he_thong=t_nk,
    tai_khoan_quan_tri=t_tk, cau_hinh=t_cfg, he_so_tham_nien=t_tn, tong_hop=t_th)

# Kiểm tra khớp schema và sắp thứ tự cột
for name, spec in T.items():
    cols = [c[0] for c in spec["cols"]]
    DB[name] = [{k: row[k] for k in cols} for row in DB[name]]     # KeyError nếu thiếu cột
    extra = set(DB[name][0]) ^ set(cols)
    assert not extra, (name, extra)
DB["meta"]["so_dong"] = {k: len(v) for k, v in DB.items() if isinstance(v, list)}


def ser(o):
    if isinstance(o, dt.datetime):
        return o.isoformat(timespec="seconds")
    if isinstance(o, dt.date):
        return o.isoformat()
    raise TypeError(type(o))


with open(OUT, "w", encoding="utf-8") as f:
    json.dump(DB, f, ensure_ascii=False, separators=(",", ":"), default=ser)
print("Đã ghi", OUT)
print("Số dòng mỗi bảng:", DB["meta"]["so_dong"])
