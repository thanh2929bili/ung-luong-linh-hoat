# -*- coding: utf-8 -*-
"""Cấu trúc dữ liệu: mỗi cột = (tên, kiểu, ý nghĩa, loại, khóa ngoại).
loại: 'goc' = dữ liệu gốc (sinh ngẫu nhiên / hệ thống ghi nhận); 'tinh' = tính từ cột khác."""
T = {}
G, C = "goc", "tinh"


def add(name, title, used, desc, cols):
    T[name] = {"title": title, "used": used, "desc": desc, "cols": cols}


add("ky_luong", "Kỳ lương", "A, B, C",
    "Lịch kỳ lương: 2 kỳ đã đóng (tháng 9, 10/2026) và kỳ đang mở (tháng 11/2026).", [
    ("ma_ky", "text", "Mã kỳ lương dạng năm-tháng, ví dụ 2026-11 (khóa chính)", G, ""),
    ("ten_ky", "text", "Tên hiển thị của kỳ", G, ""),
    ("ngay_bat_dau", "date", "Ngày đầu kỳ", G, ""),
    ("ngay_chot_cong", "date", "Ngày chốt công (cuối tháng)", G, ""),
    ("ngay_tra_luong", "date", "Ngày doanh nghiệp trả lương, cũng là ngày khấu trừ khoản đã ứng", G, ""),
    ("han_hoan_tien", "date", "Hạn doanh nghiệp hoàn tiền đã khấu trừ cho nền tảng", G, ""),
    ("trang_thai", "text", "da_dong hoặc dang_mo", G, ""),
])

add("doi_tac_thanh_toan", "Ngân hàng / ví đối tác", "C",
    "Các đối tác nhận lệnh giải ngân (tên giả lập, không phải ngân hàng hay ví thật).", [
    ("ma_doi_tac", "text", "Mã đối tác (khóa chính), ví dụ DT01", G, ""),
    ("ten", "text", "Tên đối tác", G, ""),
    ("loai", "text", "ngan_hang hoặc vi_dien_tu", G, ""),
    ("phi_chuyen_tien", "money", "Chi phí nền tảng trả cho đối tác mỗi lượt chuyển tiền", G, ""),
    ("trang_thai", "text", "hoat_dong", G, ""),
])

add("doanh_nghiep", "Doanh nghiệp đối tác", "B (1 dòng của mình), C (tất cả)",
    "8 doanh nghiệp đã ký hợp tác chia sẻ dữ liệu chấm công và bảng lương (tên giả lập).", [
    ("ma_dn", "text", "Mã doanh nghiệp (khóa chính), ví dụ DN05", G, ""),
    ("ten", "text", "Tên doanh nghiệp (giả lập)", G, ""),
    ("nganh", "text", "Ngành: May mặc, Điện tử, Giày da, Chế biến thực phẩm, Lắp ráp cơ khí", G, ""),
    ("tinh_thanh", "text", "Tỉnh/thành đặt nhà máy (giả lập)", G, ""),
    ("ngay_ky_hop_dong", "date", "Ngày ký hợp tác với nền tảng", G, ""),
    ("tong_nhan_su", "int", "Tổng số lao động của doanh nghiệp (cả người chưa đăng ký dùng ứng lương)", G, ""),
    ("so_nv_dang_ky", "int", "Số lao động đang làm đã đăng ký dùng ứng lương", C, "đếm nhan_vien"),
    ("ty_le_dang_ky", "ratio", "Tỷ lệ đăng ký = số đã đăng ký / tổng nhân sự", C, ""),
    ("phi_dich_vu_moi_nv", "money", "Phí dịch vụ doanh nghiệp trả mỗi nhân viên đăng ký mỗi tháng", G, ""),
    ("hinh_thuc_dong_bo", "text", "api (tự động mỗi ngày) hoặc tai_file (quản lý tải bảng chấm công)", G, ""),
    ("dong_bo_cham_cong_lan_cuoi", "datetime", "Lần gần nhất nền tảng nhận dữ liệu chấm công", G, ""),
    ("trang_thai", "text", "hoat_dong hoặc tam_dung_giai_ngan", G, ""),
    ("nguoi_lien_he", "text", "Người quản lý phụ trách (tài khoản đăng nhập giao diện B)", G, "→ tai_khoan_quan_tri"),
    ("email_lien_he", "text", "Email liên hệ (đuôi .example, không phải email thật)", G, ""),
])

add("nhan_vien", "Công nhân", "A (đăng nhập bằng số điện thoại), B, C",
    "3.000 công nhân đang làm đã đăng ký + một số người đã nghỉ việc (còn xuất hiện trong lịch sử khoản ứng).", [
    ("ma_nv", "text", "Mã công nhân (khóa chính), ví dụ CN0003", G, ""),
    ("ho_ten", "text", "Họ tên (giả lập)", G, ""),
    ("so_dien_thoai", "text", "Số điện thoại 10 số dùng để đăng nhập giao diện A (số giả lập)", G, ""),
    ("ma_dn", "text", "Doanh nghiệp đang/đã làm việc", G, "→ doanh_nghiep.ma_dn"),
    ("bo_phan", "text", "Bộ phận / tổ sản xuất", G, ""),
    ("luong_thang", "money", "Lương tháng theo bảng lương (đ)", G, ""),
    ("ngay_vao_lam", "date", "Ngày vào làm tại doanh nghiệp", G, ""),
    ("tham_nien_thang", "int", "Thâm niên (tháng) tính đến ngày dữ liệu, hoặc đến ngày nghỉ việc", C, ""),
    ("ngay_dang_ky", "date", "Ngày đăng ký dùng ứng lương (đã xác thực eKYC)", G, ""),
    ("ma_doi_tac_nhan_tien", "text", "Ngân hàng/ví công nhân liên kết để nhận tiền", G, "→ doi_tac_thanh_toan.ma_doi_tac"),
    ("tai_khoan_nhan_tien", "text", "Số tài khoản/ví đã che, chỉ hiện 4 số cuối", G, ""),
    ("trang_thai", "text", "dang_lam hoặc da_nghi_viec", G, ""),
    ("ngay_nghi_viec", "date", "Ngày nghỉ việc (chỉ khi da_nghi_viec)", G, ""),
])

add("cham_cong", "Chấm công kỳ hiện tại", "A (lương đã kiếm), B (Chấm công và lương)",
    "Chấm công tháng 11/2026 của công nhân đang làm, tính đến ngày dữ liệu.", [
    ("ma_nv", "text", "Công nhân", G, "→ nhan_vien.ma_nv"),
    ("ky_luong", "text", "Kỳ lương", G, "→ ky_luong.ma_ky"),
    ("ngay_cong_chuan", "int", "Ngày công chuẩn của tháng (26)", G, ""),
    ("ngay_cong_den_hien_tai", "int", "Số ngày công = ngày đi làm + ngày nghỉ phép có lương", C, ""),
    ("ngay_nghi_co_phep", "int", "Số ngày nghỉ phép (ký hiệu P)", C, ""),
    ("ngay_nghi_khong_luong", "int", "Số ngày nghỉ không lương (ký hiệu K)", C, ""),
    ("gio_tang_ca", "int", "Số giờ tăng ca trong tháng", G, ""),
    ("so_lan_di_muon", "int", "Số lần đi muộn", G, ""),
    ("mau_cham_cong", "text", "30 ký tự cho ngày 1 đến 30: X đi làm, P nghỉ phép, K nghỉ không lương, N nghỉ chủ nhật, - chưa tới ngày", G, ""),
    ("luong_ngay", "money", "Lương ngày = lương tháng / 26", C, ""),
    ("luong_da_kiem", "money", "Lương đã kiếm = lương ngày x số ngày công", C, ""),
    ("cap_nhat_luc", "datetime", "Lần doanh nghiệp đồng bộ/tải dữ liệu chấm công gần nhất", G, ""),
])

add("khoan_ung", "Yêu cầu / khoản ứng lương", "A (lịch sử), B (khoản ứng gần đây), C (rủi ro, thu hồi)",
    "Mỗi dòng là một yêu cầu ứng (kể cả bị từ chối). Mỗi công nhân tối đa 1 yêu cầu mỗi kỳ.", [
    ("ma_yeu_cau", "text", "Mã yêu cầu dạng YC-000001 (khóa chính)", G, ""),
    ("ma_nv", "text", "Công nhân gửi yêu cầu", G, "→ nhan_vien.ma_nv"),
    ("ma_dn", "text", "Doanh nghiệp của công nhân (lặp lại để lọc nhanh)", G, "→ doanh_nghiep.ma_dn"),
    ("ky_luong", "text", "Kỳ lương sẽ khấu trừ khoản ứng", G, "→ ky_luong.ma_ky"),
    ("thoi_diem_yeu_cau", "datetime", "Lúc công nhân bấm yêu cầu", G, ""),
    ("ngay_cong_luc_ung", "int", "Số ngày công tính đến lúc yêu cầu (theo chấm công)", G, ""),
    ("tham_nien_luc_ung_thang", "int", "Thâm niên (tháng) tại ngày yêu cầu", C, ""),
    ("luong_da_kiem_luc_ung", "money", "Lương đã kiếm = lương tháng / 26 x ngày công", C, ""),
    ("han_muc_luc_ung", "money", "Hạn mức = MIN(50% lương đã kiếm, trần 3.000.000đ), làm tròn xuống 1.000đ; 0 nếu chưa đủ thâm niên", C, ""),
    ("so_tien_yeu_cau", "money", "Số tiền công nhân xin ứng", G, ""),
    ("trang_thai_xet_duyet", "text", "duyet_du / duyet_mot_phan / tu_choi", C, ""),
    ("ly_do_tu_choi", "text", "chua_du_tham_nien nếu bị từ chối", C, ""),
    ("so_tien_duyet", "money", "Số tiền được duyệt và giải ngân = MIN(yêu cầu, hạn mức); 0 nếu từ chối", C, ""),
    ("phi", "money", "Phí = MAX(15.000đ, 2% x số tiền duyệt)", C, ""),
    ("so_tien_khau_tru", "money", "Số tiền sẽ khấu trừ vào lương = số tiền duyệt + phí", C, ""),
    ("so_ngay_ung", "int", "Số ngày ứng đến kỳ lương = 30 - ROUND(ngày công x 30/26) + 5", C, ""),
    ("lai_suat_quy_doi_nam", "ratio", "Chi phí quy đổi theo năm = phí / số tiền x 365 / số ngày ứng", C, ""),
    ("he_so_rui_ro_tham_nien", "float", "Hệ số rủi ro tra theo thâm niên (2,0 / 1,3 / 0,8 / 0,5)", C, "→ he_so_tham_nien"),
    ("ton_that_ky_vong_lac_quan", "money", "Tổn thất kỳ vọng do bỏ việc (lạc quan) = số tiền x MIN(1, xác suất x hệ số) x (1 - tỷ lệ thu hồi)", C, ""),
    ("ton_that_ky_vong_co_so", "money", "Như trên, kịch bản cơ sở", C, ""),
    ("ton_that_ky_vong_bi_quan", "money", "Như trên, kịch bản bi quan", C, ""),
    ("ma_giao_dich", "text", "Mã giao dịch giải ngân dạng UL-XXXXXX; trống nếu bị từ chối", G, ""),
    ("thoi_diem_giai_ngan", "datetime", "Lúc tiền được chuyển (vài giây sau khi yêu cầu)", G, ""),
    ("ma_doi_tac", "text", "Ngân hàng/ví nhận lệnh giải ngân", G, "→ doi_tac_thanh_toan.ma_doi_tac"),
    ("ma_tham_chieu_doi_tac", "text", "Mã tham chiếu phía ngân hàng/ví, dùng để đối soát", G, ""),
    ("thiet_bi_id", "text", "Mã thiết bị gửi yêu cầu (phục vụ phát hiện gian lận)", G, ""),
    ("trang_thai_thu_hoi", "text", "cho_khau_tru (chưa tới kỳ lương) / da_khau_tru / dang_thu_hoi (quá hạn tới 30 ngày) / no_xau (quá hạn trên 30 ngày); trống nếu bị từ chối", C, ""),
    ("ngay_khau_tru_du_kien", "date", "Ngày trả lương của kỳ = ngày dự kiến khấu trừ", C, ""),
    ("ngay_khau_tru_thuc_te", "date", "Ngày doanh nghiệp thực sự khấu trừ vào lương", G, ""),
    ("ngay_nen_tang_nhan_tien", "date", "Ngày nền tảng nhận lại tiền từ doanh nghiệp", G, ""),
    ("so_tien_da_thu", "money", "Số tiền nền tảng đã thu hồi", G, ""),
    ("so_du_no", "money", "Còn phải thu = số tiền khấu trừ - đã thu (gồm cả khoản chưa tới hạn)", C, ""),
    ("so_ngay_qua_han", "int", "Số ngày quá hạn tính đến ngày dữ liệu (chỉ khi còn nợ sau hạn hoàn tiền)", C, ""),
    ("ly_do_thu_thieu", "text", "nghi_viec_dot_xuat hoặc doanh_nghiep_chua_hoan nếu thu thiếu", G, ""),
])

add("doi_soat_ky_luong", "Đối soát kỳ lương theo doanh nghiệp", "B (Đối soát kỳ lương), C (Thu hồi)",
    "Mỗi dòng là một doanh nghiệp trong một kỳ: cần khấu trừ bao nhiêu, đã hoàn bao nhiêu, hoàn đúng hạn không.", [
    ("ma_dn", "text", "Doanh nghiệp", G, "→ doanh_nghiep.ma_dn"),
    ("ky_luong", "text", "Kỳ lương", G, "→ ky_luong.ma_ky"),
    ("ngay_tra_luong", "date", "Ngày trả lương / khấu trừ", C, ""),
    ("han_hoan_tien", "date", "Hạn hoàn tiền cho nền tảng", C, ""),
    ("so_khoan_can_khau_tru", "int", "Số khoản ứng cần khấu trừ", C, ""),
    ("so_nv_bi_khau_tru", "int", "Số công nhân bị khấu trừ", C, ""),
    ("tong_can_khau_tru", "money", "Tổng tiền cần khấu trừ (ứng + phí)", C, ""),
    ("tong_da_hoan", "money", "Tổng đã hoàn cho nền tảng tính đến ngày dữ liệu", C, ""),
    ("tong_con_no", "money", "Còn thiếu = cần khấu trừ - đã hoàn", C, ""),
    ("ngay_hoan_thuc_te", "date", "Ngày doanh nghiệp hoàn đợt chính", G, ""),
    ("so_ngay_tre", "int", "Số ngày hoàn trễ so với hạn (0 nếu đúng hạn)", C, ""),
    ("trang_thai", "text", "cho_ky_luong / hoan_du_dung_han / hoan_cham / hoan_thieu", C, ""),
    ("ghi_chu", "text", "Ghi chú tóm tắt", C, ""),
])

add("doi_soat_doi_tac_ngay", "Đối soát giải ngân với ngân hàng/ví theo ngày", "C (Đối soát ngân hàng/ví)",
    "Mỗi dòng là một đối tác trong một ngày: hệ thống ghi bao nhiêu lệnh, đối tác ghi bao nhiêu.", [
    ("ngay", "date", "Ngày giải ngân", G, ""),
    ("ma_doi_tac", "text", "Đối tác", G, "→ doi_tac_thanh_toan.ma_doi_tac"),
    ("so_lenh_he_thong", "int", "Số lệnh giải ngân theo hệ thống", C, "đếm khoan_ung"),
    ("tong_tien_he_thong", "money", "Tổng tiền theo hệ thống", C, "cộng khoan_ung"),
    ("so_lenh_doi_tac", "int", "Số lệnh theo sao kê của đối tác", G, ""),
    ("tong_tien_doi_tac", "money", "Tổng tiền theo sao kê của đối tác", G, ""),
    ("chenh_lech", "money", "Chênh lệch = hệ thống - đối tác", C, ""),
    ("trang_thai", "text", "khop / lech_cho_xu_ly / lech_da_xu_ly", C, ""),
    ("ghi_chu", "text", "Ghi chú khi có chênh lệch", G, ""),
])

add("canh_bao", "Cảnh báo", "C (Cảnh báo), B (một phần)",
    "Cảnh báo rủi ro và vận hành, gồm cả cảnh báo đang mở và đã xử lý.", [
    ("ma_canh_bao", "text", "Mã cảnh báo dạng CB-0001 (khóa chính)", G, ""),
    ("thoi_diem", "datetime", "Lúc phát sinh", G, ""),
    ("muc_do", "text", "thong_tin / canh_bao / nghiem_trong", G, ""),
    ("loai", "text", "hoan_tien_cham / lai_suat_vuot_nguong / ung_lien_tiep / no_qua_han / doi_soat_lech", G, ""),
    ("tieu_de", "text", "Tiêu đề ngắn hiển thị trên danh sách", G, ""),
    ("mo_ta", "text", "Mô tả chi tiết", G, ""),
    ("doi_tuong_loai", "text", "cong_ty / nhan_vien / doi_tac / he_thong", G, ""),
    ("doi_tuong_id", "text", "Mã đối tượng liên quan (mã DN, mã NV, mã đối tác hoặc 'he_thong')", G, ""),
    ("trang_thai", "text", "moi / dang_xu_ly / da_xu_ly", G, ""),
    ("nguoi_xu_ly", "text", "Tài khoản vận hành xử lý", G, "→ tai_khoan_quan_tri"),
    ("xu_ly_luc", "datetime", "Lúc xử lý xong (chỉ khi da_xu_ly)", G, ""),
    ("ghi_chu_xu_ly", "text", "Ghi chú xử lý", G, ""),
])

add("nhat_ky_he_thong", "Nhật ký hệ thống", "C (Nhật ký hệ thống)",
    "Nhật ký thao tác của hệ thống, quản lý doanh nghiệp và đội vận hành từ 01/11 đến 27/11/2026.", [
    ("ma_nhat_ky", "text", "Mã nhật ký dạng NK-000001 (khóa chính)", G, ""),
    ("thoi_diem", "datetime", "Lúc xảy ra", G, ""),
    ("ma_tai_khoan", "text", "Tài khoản thực hiện, hoặc HE_THONG", G, "→ tai_khoan_quan_tri"),
    ("vai_tro", "text", "he_thong / quan_ly_cong_ty / van_hanh_nen_tang", G, ""),
    ("hanh_dong", "text", "dang_nhap / tai_bang_cham_cong / dong_bo_cham_cong_api / chay_doi_soat_ngay / xuat_file_doi_soat / xuat_bao_cao / xu_ly_canh_bao", G, ""),
    ("doi_tuong", "text", "Đối tượng bị tác động (mã DN, mã cảnh báo...)", G, ""),
    ("chi_tiet", "text", "Mô tả chi tiết", G, ""),
    ("ket_qua", "text", "thanh_cong hoặc that_bai", G, ""),
])

add("tai_khoan_quan_tri", "Tài khoản quản lý và vận hành", "B, C (đăng nhập)",
    "Tài khoản người dùng web: quản lý của từng doanh nghiệp (giao diện B) và đội vận hành nền tảng (giao diện C).", [
    ("ma_tai_khoan", "text", "Mã tài khoản (khóa chính), ví dụ QL-DN05-01, VH-01", G, ""),
    ("ho_ten", "text", "Họ tên (giả lập)", G, ""),
    ("vai_tro", "text", "quan_ly_cong_ty (giao diện B) hoặc van_hanh_nen_tang (giao diện C)", G, ""),
    ("ma_dn", "text", "Doanh nghiệp phụ trách (trống với tài khoản vận hành)", G, "→ doanh_nghiep.ma_dn"),
    ("email", "text", "Email đăng nhập (đuôi .example, không phải email thật)", G, ""),
    ("trang_thai", "text", "hoat_dong", G, ""),
    ("lan_dang_nhap_cuoi", "datetime", "Lần đăng nhập gần nhất", G, ""),
])

add("cau_hinh", "Cấu hình sản phẩm và giả định", "B (xem chính sách), C (xem và sửa)",
    "Toàn bộ tham số của mô hình, lấy từ sheet Gia_dinh của file Excel mô hình cũ, cộng 4 tham số bổ sung.", [
    ("ma_tham_so", "text", "Tên tham số (khóa chính), trùng tên named range trong Excel cũ", G, ""),
    ("nhom", "text", "chu_ky / han_muc / phi / chi_phi / quy_mo / rui_ro", G, ""),
    ("ten_hien_thi", "text", "Tên hiển thị", G, ""),
    ("gia_tri", "float", "Giá trị (tỷ lệ lưu dạng số thập phân: 0,5 = 50%)", G, ""),
    ("kieu", "text", "ty_le / tien / so_ngay / so_thang / so_luong", G, ""),
    ("mo_ta", "text", "Ý nghĩa của tham số", G, ""),
    ("nguon", "text", "mo_hinh_excel hoặc bo_sung_cho_du_lieu_gia_lap", G, ""),
])

add("he_so_tham_nien", "Hệ số rủi ro theo thâm niên", "C",
    "Bảng tra: thâm niên càng ngắn, khả năng bỏ việc đột ngột càng cao.", [
    ("tu_thang", "int", "Từ bao nhiêu tháng thâm niên trở lên", G, ""),
    ("he_so", "float", "Hệ số nhân với xác suất bỏ việc", G, ""),
])

add("tong_hop", "Số liệu tổng hợp để đối chiếu", "B, C (kiểm tra con số trên dashboard)",
    "Các con số tổng hợp tính sẵn từ dữ liệu. App tính lại từ các bảng trên phải ra đúng các số này. Chỉ có trong JSON; trong Excel là sheet Tong_hop_doi_chieu (công thức).", [
    ("pham_vi", "text", "toan_he_thong / mã DN / kich_ban_lac_quan / kich_ban_co_so / kich_ban_bi_quan", G, ""),
    ("ky_luong", "text", "Kỳ lương của chỉ số", G, ""),
    ("chi_so", "text", "Tên chỉ số", G, ""),
    ("gia_tri", "float", "Giá trị", G, ""),
    ("don_vi", "text", "dong / luot / nguoi / ty_le / so", G, ""),
])
