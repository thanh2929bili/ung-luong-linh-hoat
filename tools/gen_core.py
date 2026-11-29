# -*- coding: utf-8 -*-
"""Phần 1: tham số, hàm tiện ích, doanh nghiệp, công nhân, chấm công."""
import random, calendar, datetime as dt
from collections import Counter, defaultdict
from schema import T

D = dt.timedelta
rng = random.Random(2026)
SNAP = dt.date(2026, 11, 27)                     # ngày dữ liệu
SNAP_DT = dt.datetime(2026, 11, 27, 18, 30, 0)

# ---------------- Cấu hình (khớp sheet Gia_dinh của file Excel cũ) ----------------
MH, BS = "mo_hinh_excel", "bo_sung_cho_du_lieu_gia_lap"
CFG = [
    ("Ngay_cong_chuan", "chu_ky", "Ngày công chuẩn mỗi tháng", 26, "so_ngay", "Lương ngày = lương tháng / ngày công chuẩn", MH),
    ("Chu_ky_luong", "chu_ky", "Chu kỳ lương (ngày)", 30, "so_ngay", "Dùng để tính số ngày ứng đến kỳ lương", MH),
    ("Ngay_cho_tra_luong", "chu_ky", "Ngày từ chốt công đến trả lương", 5, "so_ngay", "Trả lương vào ngày 5 tháng sau", MH),
    ("Ty_le_han_muc", "han_muc", "Tỷ lệ hạn mức trên lương đã kiếm", 0.5, "ty_le", "Hạn mức = tỷ lệ này x lương đã kiếm, có trần", MH),
    ("Tran_ung", "han_muc", "Trần tuyệt đối mỗi lần ứng", 3000000, "tien", "Hạn mức không vượt quá số này", MH),
    ("Tham_nien_toi_thieu", "han_muc", "Thâm niên tối thiểu (tháng)", 3, "so_thang", "Dưới mức này bị từ chối", MH),
    ("Phi_toi_thieu", "phi", "Phí tối thiểu mỗi lần", 15000, "tien", "Phí = MAX(phí tối thiểu, tỷ lệ phí x số tiền)", MH),
    ("Ty_le_phi", "phi", "Tỷ lệ phí", 0.02, "ty_le", "Phần trăm trên số tiền ứng", MH),
    ("Nguong_lai_suat", "phi", "Ngưỡng lãi suất tham chiếu (năm)", 0.20, "ty_le", "Mức dùng để so với chi phí quy đổi theo năm", MH),
    ("Chi_phi_chuyen_tien", "chi_phi", "Chi phí chuyển tiền mỗi lượt", 3000, "tien", "Trả cho ngân hàng/ví đối tác", MH),
    ("Chi_phi_ekyc", "chi_phi", "Chi phí eKYC mỗi công nhân (một lần)", 10000, "tien", "Phân bổ theo số tháng bên dưới", MH),
    ("So_thang_phan_bo", "chi_phi", "Số tháng phân bổ eKYC", 12, "so_thang", "", MH),
    ("Lai_suat_von", "chi_phi", "Lãi suất vốn huy động (năm)", 0.10, "ty_le", "Chi phí vốn = số tiền x lãi suất x số ngày / 365", MH),
    ("Chi_phi_co_dinh", "chi_phi", "Chi phí cố định mỗi tháng", 30000000, "tien", "Vận hành, nhân sự, hạ tầng", MH),
    ("Phi_dich_vu_DN", "phi", "Phí dịch vụ doanh nghiệp trả mỗi công nhân mỗi tháng", 8000, "tien", "Doanh thu từ doanh nghiệp", MH),
    ("Quy_mo_CN", "quy_mo", "Quy mô công nhân đăng ký", 3000, "so_luong", "Bằng số công nhân đang làm trong dữ liệu", MH),
    ("Xs_LQ", "rui_ro", "Xác suất bỏ việc trước kỳ lương - lạc quan", 0.008, "ty_le", "", MH),
    ("Xs_CS", "rui_ro", "Xác suất bỏ việc trước kỳ lương - cơ sở", 0.015, "ty_le", "", MH),
    ("Xs_BQ", "rui_ro", "Xác suất bỏ việc trước kỳ lương - bi quan", 0.035, "ty_le", "", MH),
    ("Thu_hoi_LQ", "rui_ro", "Tỷ lệ thu hồi sau khi bỏ việc - lạc quan", 0.60, "ty_le", "", MH),
    ("Thu_hoi_CS", "rui_ro", "Tỷ lệ thu hồi sau khi bỏ việc - cơ sở", 0.50, "ty_le", "", MH),
    ("Thu_hoi_BQ", "rui_ro", "Tỷ lệ thu hồi sau khi bỏ việc - bi quan", 0.30, "ty_le", "", MH),
    ("DN_LQ", "rui_ro", "Tỷ lệ khoản ứng mất do doanh nghiệp không hoàn - lạc quan", 0.0, "ty_le", "", MH),
    ("DN_CS", "rui_ro", "Tỷ lệ khoản ứng mất do doanh nghiệp không hoàn - cơ sở", 0.002, "ty_le", "", MH),
    ("DN_BQ", "rui_ro", "Tỷ lệ khoản ứng mất do doanh nghiệp không hoàn - bi quan", 0.010, "ty_le", "", MH),
    ("So_tien_ung_toi_thieu", "han_muc", "Số tiền ứng tối thiểu mỗi lần", 500000, "tien", "Giao diện A khóa nút nếu hạn mức còn dưới mức này", BS),
    ("Buoc_truot", "han_muc", "Bước thanh trượt chọn số tiền", 100000, "tien", "Giao diện A", BS),
    ("Han_hoan_tien_ngay", "chu_ky", "Số ngày doanh nghiệp được hoàn tiền sau ngày trả lương", 2, "so_ngay", "Hạn hoàn tiền = ngày trả lương + số ngày này", BS),
    ("Ngay_no_xau", "rui_ro", "Số ngày quá hạn để chuyển sang nợ xấu", 30, "so_ngay", "Quá hạn trên số ngày này mà còn nợ = nợ xấu", BS),
]
P = {c[0]: c[3] for c in CFG}
TN = [(0, 2.0), (6, 1.3), (12, 0.8), (24, 0.5)]
AMTS = [500000, 1000000, 1500000, 2000000, 2500000, 3000000, 4000000]
AMTW = [12, 30, 22, 18, 8, 7, 3]
P_REQ = 0.65                                      # xác suất có yêu cầu ứng mỗi kỳ


def he_so(tn):
    h = TN[0][1]
    for thr, v in TN:
        if tn >= thr:
            h = v
    return h


def add_months(d, m):
    y = d.year + (d.month - 1 + m) // 12
    mo = (d.month - 1 + m) % 12 + 1
    return dt.date(y, mo, min(d.day, calendar.monthrange(y, mo)[1]))


def months_between(a, b):
    m = (b.year - a.year) * 12 + b.month - a.month
    if b.day < a.day:
        m -= 1
    return max(m, 0)


def wdays(y, m):
    n = calendar.monthrange(y, m)[1]
    return [dt.date(y, m, d) for d in range(1, n + 1) if dt.date(y, m, d).weekday() != 6]


# ---------------- Kỳ lương ----------------
CYC = []
for m in (9, 10, 11):
    s = dt.date(2026, m, 1)
    e = dt.date(2026, m, calendar.monthrange(2026, m)[1])
    pay = e + D(days=P["Ngay_cho_tra_luong"])
    CYC.append(dict(ma=f"2026-{m:02d}", m=m, s=s, e=e, pay=pay,
                    han=pay + D(days=P["Han_hoan_tien_ngay"]), closed=(m < 11)))
CYC_BY = {c["ma"]: c for c in CYC}

# ---------------- Doanh nghiệp ----------------
COMPS = [
    dict(ma="DN01", nganh="May mặc", luong=8.6e6, n=460, tong=700, hop=dt.date(2026, 8, 25), tinh="Hải Dương", sync="api"),
    dict(ma="DN02", nganh="May mặc", luong=8.4e6, n=250, tong=420, hop=dt.date(2026, 9, 8), tinh="Nam Định", sync="tai_file"),
    dict(ma="DN03", nganh="Điện tử", luong=9.6e6, n=420, tong=600, hop=dt.date(2026, 9, 1), tinh="Bắc Ninh", sync="api"),
    dict(ma="DN04", nganh="Điện tử", luong=9.8e6, n=220, tong=350, hop=dt.date(2026, 9, 15), tinh="Thái Nguyên", sync="api"),
    dict(ma="DN05", nganh="Giày da", luong=8.8e6, n=840, tong=1200, hop=dt.date(2026, 8, 18), tinh="Hải Phòng", sync="tai_file"),
    dict(ma="DN06", nganh="Giày da", luong=8.7e6, n=230, tong=380, hop=dt.date(2026, 10, 6), tinh="Long An", sync="tai_file"),
    dict(ma="DN07", nganh="Chế biến thực phẩm", luong=8.2e6, n=280, tong=400, hop=dt.date(2026, 9, 29), tinh="Bình Dương", sync="api"),
    dict(ma="DN08", nganh="Lắp ráp cơ khí", luong=10.2e6, n=300, tong=450, hop=dt.date(2026, 10, 13), tinh="Đồng Nai", sync="tai_file"),
]
COMP_BY = {c["ma"]: c for c in COMPS}
TEN_NGANH = {"May mặc": "May mặc", "Điện tử": "Điện tử", "Giày da": "Giày da",
             "Chế biến thực phẩm": "Chế biến thực phẩm", "Lắp ráp cơ khí": "Cơ khí lắp ráp"}
SYNC_FILE = {"DN02": dt.time(16, 45), "DN05": dt.time(17, 30), "DN06": dt.time(17, 10), "DN08": dt.time(17, 55)}


def sync_time(ma):
    c = COMP_BY[ma]
    t = dt.time(18, 0, 0) if c["sync"] == "api" else SYNC_FILE[ma]
    return dt.datetime.combine(SNAP, t)


DEPTS = {
    "May mặc": ["Tổ may 1", "Tổ may 2", "Tổ may 3", "Tổ cắt", "Hoàn thiện", "Kiểm hàng (QC)", "Đóng gói", "Kho"],
    "Điện tử": ["Dây chuyền SMT", "Lắp ráp", "Kiểm tra (QC)", "Đóng gói", "Kho", "Bảo trì"],
    "Giày da": ["Cắt", "May mũ giày", "Đế", "Gò ráp", "Hoàn thiện", "Đóng gói", "Kho"],
    "Chế biến thực phẩm": ["Sơ chế", "Chế biến", "Đóng gói", "Kiểm tra chất lượng", "Kho lạnh", "Vệ sinh"],
    "Lắp ráp cơ khí": ["Gia công", "Hàn", "Lắp ráp", "Sơn", "Kiểm tra (QC)", "Kho"],
}
FEMALE = {"May mặc": 0.78, "Điện tử": 0.62, "Giày da": 0.70, "Chế biến thực phẩm": 0.65, "Lắp ráp cơ khí": 0.25}
OT_MEAN = {"May mặc": 20, "Điện tử": 16, "Giày da": 22, "Chế biến thực phẩm": 12, "Lắp ráp cơ khí": 14}

HO = [("Nguyễn", 38), ("Trần", 11), ("Lê", 9), ("Phạm", 7), ("Hoàng", 4), ("Huỳnh", 3), ("Phan", 4), ("Vũ", 4),
      ("Võ", 3), ("Đặng", 3), ("Bùi", 3), ("Đỗ", 2), ("Hồ", 1.5), ("Ngô", 1.5), ("Dương", 1.5), ("Lý", 1.5),
      ("Đinh", 1), ("Lương", 1), ("Trịnh", 1), ("Mai", 0.8)]
DEM_NU = ["Thị", "Thị", "Thị", "Ngọc", "Thu", "Kim", "Hồng", "Thanh", "Bích", "Mỹ"]
DEM_NAM = ["Văn", "Văn", "Văn", "Đức", "Minh", "Quốc", "Hữu", "Thanh", "Công", "Xuân"]
TEN_NU = ["Lan", "Hoa", "Mai", "Hương", "Linh", "Thảo", "Trang", "Nhung", "Hạnh", "Loan", "Yến", "Phương", "Huyền",
          "Ngân", "Oanh", "Dung", "Thủy", "Hằng", "Tuyết", "Nga", "Liên", "Chi", "Vân", "My", "Quyên", "Diệp", "Thu",
          "Cúc", "Xuân", "Hiền", "Nhi", "Tâm", "Phượng", "Hồng", "Thơm", "Sương"]
TEN_NAM = ["Hùng", "Dũng", "Nam", "Tuấn", "Long", "Hải", "Sơn", "Thành", "Đạt", "Quân", "Trung", "Hiếu", "Khánh",
           "Phúc", "Bình", "Tài", "Cường", "Kiên", "Toàn", "Việt", "Huy", "Phong", "Lâm", "Thịnh", "Nghĩa", "Hưng",
           "Duy", "Tú", "Quang", "Thắng", "Đông", "Lộc"]


def gen_name(female):
    ho = rng.choices([h for h, _ in HO], [w for _, w in HO])[0]
    if female:
        return f"{ho} {rng.choice(DEM_NU)} {rng.choice(TEN_NU)}"
    return f"{ho} {rng.choice(DEM_NAM)} {rng.choice(TEN_NAM)}"


def hexid(prefix, n=6):
    return prefix + "".join(rng.choice("0123456789ABCDEF") for _ in range(n))


def gen_emp(c, luong=None, tenure=None, ref=None, lo_dk=None, hi_dk=None):
    """Sinh một công nhân của doanh nghiệp c. ref = ngày mốc tính thâm niên (mặc định ngày dữ liệu)."""
    ref = ref or SNAP
    if luong is None:
        luong = int(min(14e6, max(6.5e6, round(rng.gauss(c["luong"], 1.1e6) / 1e5) * 1e5)))
    if tenure is None:
        tenure = int(min(84, max(1, 1 + rng.expovariate(1 / 20))))
    vao_lam = add_months(ref, -tenure) - D(days=rng.randint(0, 27))
    return dict(ho_ten=gen_name(rng.random() < FEMALE[c["nganh"]]), ma_dn=c["ma"],
                bo_phan=rng.choice(DEPTS[c["nganh"]]), luong=luong, vao_lam=vao_lam,
                dt=rng.choices(["DT01", "DT02", "DT03"], [45, 35, 20])[0],
                tk="****" + f"{rng.randint(0, 9999):04d}", device=hexid("TB-"),
                trang_thai="dang_lam", nghi_viec=None)


def gen_dk(e, c, latest):
    """Ngày đăng ký: sau ngày ký hợp đồng và ngày vào làm, phân phối mũ (trung bình 20 ngày) cắt ở latest."""
    start = max(c["hop"], e["vao_lam"])
    span = (latest - start).days
    if span <= 0:
        return start
    while True:
        o = rng.expovariate(1 / 20)
        if o <= span:
            return start + D(days=int(o))


def gen_pattern(only_forced_k=None):
    rate = rng.choice([0.02, 0.03, 0.04, 0.06])
    p = []
    for d in range(1, 31):
        day = dt.date(2026, 11, d)
        if day.weekday() == 6:
            p.append("N")
        elif day > SNAP:
            p.append("-")
        elif only_forced_k is not None:
            p.append("K" if d in only_forced_k else "X")
        elif rng.random() < rate:
            p.append("P" if rng.random() < 0.4 else "K")
        else:
            p.append("X")
    return "".join(p)


def cong_den_ngay(pattern, d):
    return sum(1 for ch in pattern[:d.day] if ch in "XP")


def build_active_employees():
    pool = []
    for c in COMPS:
        k = c["n"] - (1 if c["ma"] == "DN05" else 0)
        for _ in range(k):
            e = gen_emp(c)
            e["dk"] = gen_dk(e, c, SNAP - D(days=1))
            pool.append(e)
    rng.shuffle(pool)
    ids = [i for i in range(1, 3001) if i != 3]
    assert len(pool) == len(ids)
    for e, i in zip(pool, ids):
        e["ma_nv"] = f"CN{i:04d}"
        e["sdt"] = f"0900{i:06d}"
    # Nhân vật mẫu CN0003 (khớp bản thiết kế): DN05, lương 8.600.000, thâm niên 18 tháng
    c5 = COMP_BY["DN05"]
    persona = gen_emp(c5, luong=8600000, tenure=18)
    persona.update(ma_nv="CN0003", sdt="0900000003", ho_ten="Nguyễn Thị Lan", bo_phan="May mũ giày",
                   dk=dt.date(2026, 8, 20), dt="DT02", tk="****4217")
    pool.append(persona)
    pool.sort(key=lambda e: e["ma_nv"])
    return pool
