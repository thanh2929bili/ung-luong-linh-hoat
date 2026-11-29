# -*- coding: utf-8 -*-
import json, datetime as dt, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.workbook.defined_name import DefinedName
from schema import T

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "du_lieu_ung_luong_linh_hoat.xlsx"
DB = json.load(open(ROOT / "data" / "du_lieu_ung_luong.json", encoding="utf-8"))
ORDER = ["ky_luong", "doi_tac_thanh_toan", "doanh_nghiep", "nhan_vien", "cham_cong", "khoan_ung", "doi_soat_ky_luong",
         "doi_soat_doi_tac_ngay", "canh_bao", "nhat_ky_he_thong", "tai_khoan_quan_tri", "cau_hinh", "he_so_tham_nien"]
TEAL = "0B6E5F"
F = lambda **k: Font(name="Arial", size=k.pop("size", 10), **k)
HEAD_FILL = PatternFill("solid", fgColor=TEAL)
SOFT = PatternFill("solid", fgColor="DDF0EA")
YELLOW = PatternFill("solid", fgColor="FFFF00")
THIN = Side(style="thin", color="D5DEDB")
FMT = {"money": "#,##0", "ratio": "0.0%", "int": "0", "float": "0.00", "date": "dd/mm/yyyy",
       "datetime": "dd/mm/yyyy hh:mm:ss", "text": "@"}
WID = {"money": 15, "ratio": 11, "int": 11, "float": 11, "date": 12, "datetime": 19}

wb = Workbook()
wb.remove(wb.active)
doc = wb.create_sheet("Doc_truoc")
dic = wb.create_sheet("Cau_truc_du_lieu")
th = wb.create_sheet("Tong_hop_doi_chieu")


def conv(v, typ):
    if v is None:
        return None
    if typ == "date":
        return dt.date.fromisoformat(v)
    if typ == "datetime":
        return dt.datetime.fromisoformat(v)
    return v


COL = {}
for name in ORDER:
    spec = T[name]
    ws = wb.create_sheet(name)
    cols = spec["cols"]
    COL[name] = {c[0]: get_column_letter(i) for i, c in enumerate(cols, 1)}
    for j, c in enumerate(cols, 1):
        cell = ws.cell(1, j, c[0])
        cell.font = F(bold=True, color="FFFFFF")
        cell.fill = HEAD_FILL
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    rows = DB[name]
    for i, row in enumerate(rows, 2):
        for j, c in enumerate(cols, 1):
            v = conv(row[c[0]], c[1])
            cell = ws.cell(i, j, v)
            cell.font = F()
            fmt = FMT[c[1]]
            if name == "cau_hinh" and c[0] == "gia_tri":
                fmt = {"ty_le": "0.0%", "tien": "#,##0"}.get(row["kieu"], "0")
                cell.font = F(color="0000FF")
            if c[1] != "text":
                cell.number_format = fmt
    for j, c in enumerate(cols, 1):
        w = WID.get(c[1])
        if w is None:
            L = max([len(str(c[0]))] + [len(str(r[c[0]])) for r in rows[:300] if r[c[0]] is not None])
            w = min(max(L + 2, 10), 46)
        ws.column_dimensions[get_column_letter(j)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(rows) + 1}"
    ws.row_dimensions[1].height = 30

# named range cho tham số (giống file Excel mô hình cũ)
for i, r in enumerate(DB["cau_hinh"], 2):
    wb.defined_names[r["ma_tham_so"]] = DefinedName(r["ma_tham_so"], attr_text=f"cau_hinh!$D${i}")


def R(tbl, col):
    L = COL[tbl][col]
    return f"{tbl}!${L}$2:${L}${len(DB[tbl]) + 1}"


# ---------------- Tong_hop_doi_chieu ----------------
TH = {(r["pham_vi"], r["ky_luong"], r["chi_so"]): r["gia_tri"] for r in DB["tong_hop"]}
th["A1"] = "Tổng hợp đối chiếu: công thức tính thẳng từ các sheet dữ liệu"
th["A1"].font = F(bold=True, size=13)
th["A2"] = ("Mục đích: kiểm tra các con số trên dashboard B và C. App tính từ các bảng dữ liệu phải ra đúng các số ở cột B. "
            "Cột C là số do chương trình sinh dữ liệu tính độc lập, cột D phải bằng 0.")
th["A2"].font = F(italic=True)
th["A4"], th["B4"] = "Kỳ lương xem", "2026-11"
th["A4"].font = F(bold=True)
th["B4"].font, th["B4"].fill = F(color="0000FF", bold=True), YELLOW
th["C4"] = "Ô nhập. Đổi sang 2026-09 hoặc 2026-10 để xem kỳ khác (cột C chỉ đúng với 2026-11)."
th["C4"].font = F(italic=True)
KY = "$B$4"
ky, dn, tt = R("khoan_ung", "ky_luong"), R("khoan_ung", "ma_dn"), R("khoan_ung", "trang_thai_xet_duyet")
M, PH, KT = R("khoan_ung", "so_tien_duyet"), R("khoan_ung", "phi"), R("khoan_ung", "so_tien_khau_tru")
APR, NG, DNO, TTH = R("khoan_ung", "lai_suat_quy_doi_nam"), R("khoan_ung", "so_ngay_ung"), R("khoan_ung", "so_du_no"), R("khoan_ung", "trang_thai_thu_hoi")


def header(row, labels):
    for j, t in enumerate(labels, 1):
        c = th.cell(row, j, t)
        c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD_FILL
        c.alignment = Alignment(wrap_text=True, vertical="center")


def put(row, col, val, fmt=None, bold=False, blue=False):
    c = th.cell(row, col, val)
    c.font = F(bold=bold, color="0000FF" if blue else "000000")
    if fmt:
        c.number_format = fmt
    return c


th["A6"] = "A. Toàn hệ thống"
th["A6"].font = F(bold=True, size=11)
header(7, ["Chỉ số", "Giá trị (công thức)", "Số kiểm (Python)", "Chênh lệch", "Ghi chú"])
A = [  # key, nhãn, công thức (dùng {k} cho hàng khác), khóa kiểm, định dạng, ghi chú
    ("dn", "Số doanh nghiệp đối tác", f"=COUNTA(doanh_nghiep!$A$2:$A${len(DB['doanh_nghiep']) + 1})", ("toan_he_thong", "2026-11", "so_doanh_nghiep"), "#,##0", ""),
    ("nv", "Công nhân đang làm đã đăng ký", f'=COUNTIFS({R("nhan_vien", "trang_thai")},"dang_lam")', ("toan_he_thong", "2026-11", "nhan_vien_dang_ky"), "#,##0", ""),
    ("yc", "Số yêu cầu ứng trong kỳ", f"=COUNTIFS({ky},{KY})", ("toan_he_thong", "2026-11", "so_yeu_cau"), "#,##0", "Gồm cả bị từ chối"),
    ("du", "  duyệt đủ", f'=COUNTIFS({ky},{KY},{tt},"duyet_du")', ("toan_he_thong", "2026-11", "so_duyet_du"), "#,##0", ""),
    ("mp", "  duyệt một phần", f'=COUNTIFS({ky},{KY},{tt},"duyet_mot_phan")', ("toan_he_thong", "2026-11", "so_duyet_mot_phan"), "#,##0", ""),
    ("tc", "  từ chối (chưa đủ thâm niên)", f'=COUNTIFS({ky},{KY},{tt},"tu_choi")', ("toan_he_thong", "2026-11", "so_tu_choi"), "#,##0", ""),
    ("luot", "Số lượt giải ngân", "={du}+{mp}", ("toan_he_thong", "2026-11", "so_luot_giai_ngan"), "#,##0", "Duyệt đủ + duyệt một phần"),
    ("gn", "Tổng giải ngân (đ)", f"=SUMIFS({M},{ky},{KY})", ("toan_he_thong", "2026-11", "tong_giai_ngan"), "#,##0", ""),
    ("phi", "Tổng phí thu từ công nhân (đ)", f"=SUMIFS({PH},{ky},{KY})", ("toan_he_thong", "2026-11", "tong_phi_nv"), "#,##0", ""),
    ("kt", "Tổng cần khấu trừ vào kỳ lương (đ)", f"=SUMIFS({KT},{ky},{KY})", ("toan_he_thong", "2026-11", "tong_can_khau_tru"), "#,##0", "Giải ngân + phí"),
    ("apr", "Chi phí quy đổi theo năm, bình quân", f"=AVERAGEIFS({APR},{ky},{KY})", ("toan_he_thong", "2026-11", "lai_suat_quy_doi_tb"), "0.0%", "Trung bình đơn giản các khoản được duyệt"),
    ("vn", "So với ngưỡng tham chiếu", '=IF({apr}>Nguong_lai_suat,"Vượt","Không vượt")', "TEXT_VN", "@", "Ngưỡng lấy từ sheet cau_hinh"),
    ("dno", "Dư nợ còn phải thu, mọi kỳ (đ)", f"=SUM({DNO})", ("toan_he_thong", "tat_ca", "tong_du_no"), "#,##0", ""),
    ("n1", "  trong đó chờ khấu trừ (chưa tới hạn)", f'=SUMIFS({DNO},{TTH},"cho_khau_tru")', ("toan_he_thong", "tat_ca", "du_no_cho_khau_tru"), "#,##0", ""),
    ("n2", "  trong đó đang thu hồi (quá hạn tới 30 ngày)", f'=SUMIFS({DNO},{TTH},"dang_thu_hoi")', ("toan_he_thong", "tat_ca", "du_no_dang_thu_hoi"), "#,##0", ""),
    ("n3", "  trong đó nợ xấu (quá hạn trên 30 ngày)", f'=SUMIFS({DNO},{TTH},"no_xau")', ("toan_he_thong", "tat_ca", "du_no_no_xau"), "#,##0", ""),
    ("kc", "Kiểm tra: tổng dư nợ trừ 3 loại (phải bằng 0)", "={dno}-{n1}-{n2}-{n3}", 0, "#,##0", ""),
]
RA = {a[0]: 8 + i for i, a in enumerate(A)}
ref = {k: f"B{r}" for k, r in RA.items()}
for key, label, f, chk, fmt, note in A:
    r = RA[key]
    put(r, 1, label)
    put(r, 2, f.format(**ref) if "{" in f else f, fmt)
    if chk == "TEXT_VN":
        put(r, 3, "Vượt" if TH[("toan_he_thong", "2026-11", "vuot_nguong_tham_chieu")] else "Không vượt")
        put(r, 4, f'=IF(B{r}=C{r},0,1)', "0")
    else:
        put(r, 3, TH[chk] if isinstance(chk, tuple) else chk, fmt, blue=True)
        put(r, 4, f"=ROUND(B{r}-C{r},4)", "#,##0.0000" if fmt == "0.0%" else "#,##0")
    put(r, 5, note)

rB = 8 + len(A) + 2
th.cell(rB, 1, "B. Theo từng doanh nghiệp (kỳ đang xem)").font = F(bold=True, size=11)
header(rB + 1, ["Mã DN", "Tổng nhân sự", "Đã đăng ký", "Tỷ lệ đăng ký", "Số lượt giải ngân", "Giải ngân (đ)",
                "Phí công nhân trả (đ)", "Cần khấu trừ (đ)", "Phí dịch vụ DN trả (đ)"])
nd = len(DB["doanh_nghiep"])
r0 = rB + 2
for i in range(nd):
    r, s = r0 + i, i + 2
    put(r, 1, f"=doanh_nghiep!A{s}")
    put(r, 2, f"=doanh_nghiep!{COL['doanh_nghiep']['tong_nhan_su']}{s}", "#,##0")
    put(r, 3, f'=COUNTIFS({R("nhan_vien", "ma_dn")},$A{r},{R("nhan_vien", "trang_thai")},"dang_lam")', "#,##0")
    put(r, 4, f"=IF(B{r}=0,0,C{r}/B{r})", "0.0%")
    put(r, 5, f'=COUNTIFS({ky},{KY},{dn},$A{r},{tt},"<>tu_choi")', "#,##0")
    put(r, 6, f"=SUMIFS({M},{ky},{KY},{dn},$A{r})", "#,##0")
    put(r, 7, f"=SUMIFS({PH},{ky},{KY},{dn},$A{r})", "#,##0")
    put(r, 8, f"=SUMIFS({KT},{ky},{KY},{dn},$A{r})", "#,##0")
    put(r, 9, f"=C{r}*Phi_dich_vu_DN", "#,##0")
r1 = r0 + nd
put(r1, 1, "Tổng", bold=True)
for c in (2, 3, 5, 6, 7, 8, 9):
    L = get_column_letter(c)
    put(r1, c, f"=SUM({L}{r0}:{L}{r1 - 1})", "#,##0", bold=True)
put(r1, 4, f"=IF(B{r1}=0,0,C{r1}/B{r1})", "0.0%", bold=True)
put(r1 + 1, 1, "Chênh lệch với phần A (phải bằng 0)")
for c, key in ((3, "nv"), (5, "luot"), (6, "gn"), (7, "phi"), (8, "kt")):
    put(r1 + 1, c, f"={get_column_letter(c)}{r1}-B{RA[key]}", "#,##0")

rC = r1 + 4
th.cell(rC, 1, "C. Lợi nhuận một tháng theo 3 kịch bản (kỳ đang xem, quy mô thật của dữ liệu)").font = F(bold=True, size=11)
header(rC + 1, ["Khoản mục (đ)", "Lạc quan", "Cơ sở", "Bi quan"])
LN = {"B": ("lac_quan", "LQ"), "C": ("co_so", "CS"), "D": ("bi_quan", "BQ")}
items = ["Doanh thu từ phí công nhân", "Doanh thu phí dịch vụ doanh nghiệp", "Tổng doanh thu", "Chi phí chuyển tiền",
         "Chi phí eKYC phân bổ", "Chi phí vốn", "Tổn thất do công nhân bỏ việc", "Tổn thất do doanh nghiệp không hoàn",
         "Chi phí cố định", "Tổng chi phí", "Lợi nhuận", "Đóng góp mỗi công nhân", "Số công nhân hòa vốn",
         "Lợi nhuận, số kiểm (Python)", "Chênh lệch (phải bằng 0)", "Hòa vốn, số kiểm (Python)"]
rr = {n: rC + 2 + i for i, n in enumerate(items)}
for n in items:
    put(rr[n], 1, n, bold=n in ("Tổng doanh thu", "Tổng chi phí", "Lợi nhuận"))
for L, (k, key) in LN.items():
    c = ord(L) - 64
    X = lambda n: f"{L}{rr[n]}"
    put(rr[items[0]], c, f"=$B${RA['phi']}", "#,##0")
    put(rr[items[1]], c, f"=$B${RA['nv']}*Phi_dich_vu_DN", "#,##0")
    put(rr[items[2]], c, f"={X(items[0])}+{X(items[1])}", "#,##0", bold=True)
    put(rr[items[3]], c, f"=$B${RA['luot']}*Chi_phi_chuyen_tien", "#,##0")
    put(rr[items[4]], c, f"=$B${RA['nv']}*Chi_phi_ekyc/So_thang_phan_bo", "#,##0")
    put(rr[items[5]], c, f"=SUMPRODUCT(({ky}={KY})*{M}*{NG})*Lai_suat_von/365", "#,##0")
    put(rr[items[6]], c, f"=SUMIFS({R('khoan_ung', 'ton_that_ky_vong_' + k)},{ky},{KY})", "#,##0")
    put(rr[items[7]], c, f"=$B${RA['gn']}*DN_{key}", "#,##0")
    put(rr[items[8]], c, "=Chi_phi_co_dinh", "#,##0")
    put(rr[items[9]], c, f"=SUM({L}{rr[items[3]]}:{L}{rr[items[8]]})", "#,##0", bold=True)
    put(rr[items[10]], c, f"={X(items[2])}-{X(items[9])}", "#,##0", bold=True)
    var = f"({X(items[9])}-{X(items[8])})"
    put(rr[items[11]], c, f"=({X(items[2])}-{var})/$B${RA['nv']}", "#,##0")
    put(rr[items[12]], c, f'=IF({X(items[11])}<=0,"Không hòa vốn",ROUNDUP(Chi_phi_co_dinh/{X(items[11])},0))', "#,##0")
    put(rr[items[13]], c, TH[(f"kich_ban_{k}", "2026-11", "loi_nhuan")], "#,##0", blue=True)
    put(rr[items[14]], c, f"=ROUND({X(items[10])}-{X(items[13])},0)", "#,##0")
    hv = TH[(f"kich_ban_{k}", "2026-11", "hoa_von")]
    put(rr[items[15]], c, hv if hv is not None else "Không hòa vốn", "#,##0", blue=True)
th.cell(rr[items[15]] + 2, 1, "Ghi chú: số liệu ở đây là số cố định của dữ liệu giả lập; tổn thất theo kịch bản là tổn thất kỳ vọng (công thức của mô hình Excel cũ), không phải tổn thất đã xảy ra.").font = F(italic=True)
th.column_dimensions["A"].width = 52
for L in "BCDEFGHI":
    th.column_dimensions[L].width = 20
th.column_dimensions["E"].width = 22
th.freeze_panes = "A5"

# ---------------- Cau_truc_du_lieu ----------------
dic["A1"] = "Cấu trúc dữ liệu: từng bảng (sheet) và từng cột"
dic["A1"].font = F(bold=True, size=13)
dic["A2"] = "Loại cột: gốc = dữ liệu do hệ thống ghi nhận hoặc sinh ngẫu nhiên; tính = tính ra từ các cột khác (công thức ghi ở cột ý nghĩa)."
dic["A2"].font = F(italic=True)
for j, t in enumerate(["Bảng", "Cột", "Kiểu", "Loại", "Ý nghĩa", "Khóa ngoại / ghi chú"], 1):
    c = dic.cell(4, j, t)
    c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD_FILL
r = 5
KIEU = {"text": "chữ", "int": "số nguyên", "float": "số thực", "money": "tiền (đ)", "ratio": "tỷ lệ (0-1)", "date": "ngày", "datetime": "ngày giờ"}
for name in ORDER + ["tong_hop"]:
    spec = T[name]
    c = dic.cell(r, 1, f"{name}  |  {spec['title']}  |  {len(DB[name])} dòng  |  dùng cho: {spec['used']}")
    c.font = F(bold=True)
    for j in range(1, 7):
        dic.cell(r, j).fill = SOFT
    r += 1
    d = dic.cell(r, 1, spec["desc"])
    d.font = F(italic=True)
    r += 1
    for col in spec["cols"]:
        vals = [name, col[0], KIEU[col[1]], "gốc" if col[3] == "goc" else "tính", col[2], col[4]]
        for j, v in enumerate(vals, 1):
            cc = dic.cell(r, j, v)
            cc.font = F()
            cc.alignment = Alignment(wrap_text=(j == 5), vertical="top")
        r += 1
    r += 1
for L, w in zip("ABCDEF", (24, 30, 13, 8, 90, 38)):
    dic.column_dimensions[L].width = w
dic.freeze_panes = "A5"

# ---------------- Doc_truoc ----------------
nq = sum(1 for x in DB["nhan_vien"] if x["trang_thai"] == "da_nghi_viec")
lines = [
    ("T", "Dữ liệu giả lập cho đồ án Fintech: Ứng lương linh hoạt"),
    ("I", "Ngày dữ liệu 27/11/2026 lúc 18:30. Kỳ lương hiện tại 2026-11 (chốt công 30/11, trả lương 05/12/2026)."),
    ("W", "TOÀN BỘ LÀ DỮ LIỆU GIẢ LẬP: tên người, doanh nghiệp, số điện thoại, email, tài khoản đều không có thật. Khi đưa vào báo cáo phải ghi rõ đây là dữ liệu giả lập và tham số là giả định."),
    ("", ""),
    ("H", "1. Các sheet và giao diện dùng chúng"),
    ("TABLE", None),
    ("", ""),
    ("H", "2. Cách các bảng nối với nhau"),
    ("L", "doanh_nghiep.ma_dn  ←  nhan_vien.ma_dn  ←  khoan_ung.ma_nv  (một doanh nghiệp có nhiều công nhân, một công nhân có nhiều khoản ứng)"),
    ("L", "nhan_vien.ma_nv  ←  cham_cong.ma_nv  (chấm công kỳ hiện tại của từng công nhân đang làm)"),
    ("L", "ky_luong.ma_ky  ←  khoan_ung.ky_luong, cham_cong.ky_luong, doi_soat_ky_luong.ky_luong"),
    ("L", "doi_tac_thanh_toan.ma_doi_tac  ←  nhan_vien.ma_doi_tac_nhan_tien, khoan_ung.ma_doi_tac, doi_soat_doi_tac_ngay.ma_doi_tac"),
    ("L", "doi_soat_ky_luong và doi_soat_doi_tac_ngay là bảng tổng hợp của khoan_ung theo doanh nghiệp và theo đối tác. canh_bao, nhat_ky_he_thong tham chiếu tài khoản trong tai_khoan_quan_tri."),
    ("", ""),
    ("H", "3. Quy ước"),
    ("L", "Mã: công nhân CN0001 đến CN3000 (người đã nghỉ việc CN3001 trở đi), doanh nghiệp DN01 đến DN08, yêu cầu ứng YC-000001, giao dịch UL-XXXXXX."),
    ("L", "Tiền tính bằng đồng (đ). Tỷ lệ lưu dạng số thập phân (0,5 = 50%). Ngày giờ theo giờ Việt Nam. Giá trị trạng thái viết dạng chữ thường nối bằng gạch dưới, ví dụ duyet_du, cho_khau_tru."),
    ("L", "Dữ liệu trong các sheet là giá trị cố định (không phải công thức). Chỉ sheet Tong_hop_doi_chieu dùng công thức. Ô chữ xanh là số nhập tay hoặc tham số."),
    ("", ""),
    ("H", "4. Giả định khi sinh dữ liệu"),
    ("L", f"Quy mô: 8 doanh nghiệp, 3.000 công nhân đang làm đã đăng ký (số theo từng doanh nghiệp lấy từ bản thiết kế B và C), cộng {nq} công nhân đã nghỉ việc đột xuất còn lại trong lịch sử khoản ứng."),
    ("L", "Thời gian: doanh nghiệp ký hợp tác từ 18/08 đến 13/10/2026 và công nhân đăng ký dần, nên kỳ 9 và 10 có ít khoản ứng hơn kỳ 11. Đây là giả định để dữ liệu có xu hướng tăng."),
    ("L", "Lương, thâm niên, xác suất ứng 65%, số tiền yêu cầu: sinh theo cách của file Excel mô hình cũ (lương chuẩn quanh mức trung bình của doanh nghiệp, thâm niên phân phối mũ trung bình 20 tháng). Hạt giống ngẫu nhiên 2026 nhưng không tái hiện đúng 300 dòng cũ."),
    ("L", "Hạn mức, phí, số ngày ứng, chi phí quy đổi theo năm tính đúng công thức Excel cũ; khác biệt duy nhất là hạn mức được làm tròn xuống 1.000 đ. Mỗi công nhân tối đa một yêu cầu mỗi kỳ (như Excel); app nhân viên cho ứng nhiều lần là phần mở rộng."),
    ("L", "Kỳ 11: ngày yêu cầu là một ngày công từ thứ 6 đến thứ 22, số ngày công lúc ứng lấy theo chấm công thật của người đó (có nghỉ phép, nghỉ không lương)."),
    ("L", f"Rủi ro: {nq} công nhân bỏ việc đột xuất trước kỳ lương (xác suất 1,5% nhân hệ số thâm niên, thu hồi được 0/25/50/75/100% khoản nợ); 2 khoản doanh nghiệp không hoàn (0,2%); DN03 hoàn tiền kỳ 10 trễ 2 ngày."),
    ("L", "Nhân vật mẫu để chạy demo giao diện A: CN0003, số điện thoại 0900000003, DN05, lương 8.600.000 đ, thâm niên 18 tháng, 20 ngày công (lương đã kiếm khoảng 6.615.000 đ), đã ứng và trả xong 2 khoản ở kỳ 9 và 10, chưa ứng ở kỳ 11."),
    ("L", "Tài khoản mẫu: QL-DN05-01 (giao diện B, quản lý DN05) và VH-01 đến VH-04 (giao diện C, vận hành nền tảng). Tình huống cảnh báo: 3 công nhân DN03 dùng chung một thiết bị ứng 3.000.000 đ trong 12 phút ngày 26/11."),
    ("L", "Các con số minh họa trên bản thiết kế B và C (ví dụ chờ khấu trừ 412,8 triệu, tỷ lệ 59%, 318 nhân viên bị khấu trừ) không còn khớp: app phải tính lại từ dữ liệu và đối chiếu với sheet Tong_hop_doi_chieu."),
    ("L", "Chưa có: chi tiết thực lĩnh trên bảng lương từng tháng, từng giao dịch hoàn tiền của doanh nghiệp (mới có tổng theo kỳ), lịch sử thay đổi cấu hình."),
]
r = 1
for kind, txt in lines:
    if kind == "TABLE":
        for j, t in enumerate(["Sheet", "Nội dung", "Số dòng", "Dùng cho giao diện"], 1):
            c = doc.cell(r, j, t)
            c.font, c.fill = F(bold=True, color="FFFFFF"), HEAD_FILL
        r += 1
        for name in ["Tong_hop_doi_chieu", "Cau_truc_du_lieu"] + ORDER:
            if name in T:
                vals = [name, T[name]["title"], len(DB[name]), T[name]["used"]]
            elif name == "Tong_hop_doi_chieu":
                vals = [name, "Số liệu tổng hợp bằng công thức để đối chiếu", "", "B, C"]
            else:
                vals = [name, "Từ điển: ý nghĩa từng cột của từng bảng", "", "Tài liệu"]
            for j, v in enumerate(vals, 1):
                doc.cell(r, j, v).font = F()
            r += 1
        continue
    c = doc.cell(r, 1, txt)
    if kind == "T":
        c.font = F(bold=True, size=14)
    elif kind == "H":
        c.font = F(bold=True, size=11, color=TEAL)
    elif kind == "W":
        c.font = F(bold=True, color="5C3B00")
        c.fill = PatternFill("solid", fgColor="FFF1CC")
        doc.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
        c.alignment = Alignment(wrap_text=True, vertical="top")
        doc.row_dimensions[r].height = 44
    else:
        c.font = F()
        if kind == "L":
            doc.merge_cells(start_row=r, start_column=1, end_row=r, end_column=4)
            c.alignment = Alignment(wrap_text=True, vertical="top")
            doc.row_dimensions[r].height = 15 * (1 + len(txt) // 120)
    r += 1
for L, w in zip("ABCD", (28, 52, 11, 52)):
    doc.column_dimensions[L].width = w

wb.move_sheet("Doc_truoc", offset=-wb.index(doc))
wb.save(OUT)
print("Đã ghi", OUT)
print("Các sheet:", wb.sheetnames)
