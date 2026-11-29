# Cấu trúc dữ liệu

Bộ dữ liệu giả lập dùng cho cả ba giao diện nằm ở `data/du_lieu_ung_luong.json` (cùng nội dung với `data/du_lieu_ung_luong_linh_hoat.xlsx`). Gồm **14 bảng**. Toàn bộ tên người, doanh nghiệp, số điện thoại, email và tài khoản đều **không có thật**. Dữ liệu được sinh bằng `tools/gen_data.py` với hạt giống ngẫu nhiên 2026, nên chạy lại sẽ ra đúng bộ dữ liệu này (khi dùng Python 3.12).

Ngày dữ liệu là **27/11/2026 lúc 18:30**. Kỳ lương hiện tại là **2026-11** (chốt công 30/11, trả lương 05/12/2026). Có ba kỳ: 2026-09 và 2026-10 đã đóng, 2026-11 đang mở.

## Sơ đồ quan hệ giữa các bảng chính

```mermaid
erDiagram
  doanh_nghiep ||--o{ nhan_vien : "có nhiều"
  nhan_vien ||--o{ khoan_ung : "gửi"
  nhan_vien ||--o| cham_cong : "có"
  ky_luong ||--o{ khoan_ung : "khấu trừ vào"
  doi_tac_thanh_toan ||--o{ khoan_ung : "giải ngân qua"
  doanh_nghiep ||--o{ doi_soat_ky_luong : "đối soát"
  ky_luong ||--o{ doi_soat_ky_luong : "theo kỳ"
  doanh_nghiep {
    string ma_dn PK
    string nganh
    int tong_nhan_su
    string hinh_thuc_dong_bo
  }
  nhan_vien {
    string ma_nv PK
    string ma_dn FK
    string so_dien_thoai
    int luong_thang
    date ngay_vao_lam
  }
  cham_cong {
    string ma_nv FK
    string ky_luong FK
    int ngay_cong_den_hien_tai
    string mau_cham_cong
  }
  khoan_ung {
    string ma_yeu_cau PK
    string ma_nv FK
    string ky_luong FK
    string ma_doi_tac FK
    int so_tien_duyet
    int phi
    string trang_thai_thu_hoi
  }
  ky_luong {
    string ma_ky PK
    date ngay_tra_luong
    date han_hoan_tien
  }
  doi_tac_thanh_toan {
    string ma_doi_tac PK
    string loai
  }
  doi_soat_ky_luong {
    string ma_dn FK
    string ky_luong FK
    int tong_can_khau_tru
    string trang_thai
  }
```

Các bảng còn lại (`doi_soat_doi_tac_ngay`, `canh_bao`, `nhat_ky_he_thong`, `tai_khoan_quan_tri`, `cau_hinh`, `he_so_tham_nien`, `tong_hop`) là bảng phụ, mô tả ở phần dưới. `doi_soat_ky_luong` và `doi_soat_doi_tac_ngay` là bảng tổng hợp của `khoan_ung` theo doanh nghiệp và theo đối tác.

## Danh sách bảng

| Bảng | Nội dung | Số dòng | Dùng cho giao diện |
|---|---|---:|---|
| `ky_luong` | Kỳ lương | 3 | A. B. C |
| `doi_tac_thanh_toan` | Ngân hàng / ví đối tác | 3 | C |
| `doanh_nghiep` | Doanh nghiệp đối tác | 8 | B (1 dòng của mình). C (tất cả) |
| `nhan_vien` | Công nhân | 3.032 | A (đăng nhập bằng số điện thoại). B. C |
| `cham_cong` | Chấm công kỳ hiện tại | 3.000 | A (lương đã kiếm). B (Chấm công và lương) |
| `khoan_ung` | Yêu cầu / khoản ứng lương | 4.243 | A (lịch sử). B (khoản ứng gần đây). C (rủi ro. thu hồi) |
| `doi_soat_ky_luong` | Đối soát kỳ lương theo doanh nghiệp | 21 | B (Đối soát kỳ lương). C (Thu hồi) |
| `doi_soat_doi_tac_ngay` | Đối soát giải ngân với ngân hàng/ví theo ngày | 153 | C (Đối soát ngân hàng/ví) |
| `canh_bao` | Cảnh báo | 11 | C (Cảnh báo). B (một phần) |
| `nhat_ky_he_thong` | Nhật ký hệ thống | 394 | C (Nhật ký hệ thống) |
| `tai_khoan_quan_tri` | Tài khoản quản lý và vận hành | 13 | B. C (đăng nhập) |
| `cau_hinh` | Cấu hình sản phẩm và giả định | 29 | B (xem chính sách). C (xem và sửa) |
| `he_so_tham_nien` | Hệ số rủi ro theo thâm niên | 4 | C |
| `tong_hop` | Số liệu tổng hợp để đối chiếu | 102 | B. C (kiểm tra con số trên dashboard) |

Giao diện A là công nhân, B là quản lý công ty, C là vận hành nền tảng.

## Quy ước

- Mã: công nhân `CN0001` đến `CN3000` (người đã nghỉ việc từ `CN3001`), doanh nghiệp `DN01` đến `DN08`, yêu cầu ứng `YC-000001`, giao dịch `UL-XXXXXX`.
- Tiền tính bằng đồng (đ). Tỷ lệ lưu dạng số thập phân (0,5 là 50%). Ngày giờ theo giờ Việt Nam, định dạng ISO (`2026-11-27T18:30:00`).
- Giá trị trạng thái viết chữ thường nối bằng gạch dưới, ví dụ `duyet_du`, `cho_khau_tru`.
- Cột loại **gốc** là dữ liệu do hệ thống ghi nhận hoặc sinh ngẫu nhiên; cột loại **tính** được tính ra từ các cột khác (công thức ghi ở cột ý nghĩa).
- `tong_hop` chỉ có trong file JSON. Trong file Excel, sheet `Tong_hop_doi_chieu` làm việc tương tự bằng công thức.

## Chi tiết từng bảng

### `ky_luong`: Kỳ lương

Lịch kỳ lương: 2 kỳ đã đóng (tháng 9. 10/2026) và kỳ đang mở (tháng 11/2026). Dùng cho: A. B. C. Số dòng: 3.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_ky` | chữ | gốc | Mã kỳ lương dạng năm-tháng, ví dụ 2026-11 (khóa chính) |  |
| `ten_ky` | chữ | gốc | Tên hiển thị của kỳ |  |
| `ngay_bat_dau` | ngày | gốc | Ngày đầu kỳ |  |
| `ngay_chot_cong` | ngày | gốc | Ngày chốt công (cuối tháng) |  |
| `ngay_tra_luong` | ngày | gốc | Ngày doanh nghiệp trả lương, cũng là ngày khấu trừ khoản đã ứng |  |
| `han_hoan_tien` | ngày | gốc | Hạn doanh nghiệp hoàn tiền đã khấu trừ cho nền tảng |  |
| `trang_thai` | chữ | gốc | da_dong hoặc dang_mo |  |

### `doi_tac_thanh_toan`: Ngân hàng / ví đối tác

Các đối tác nhận lệnh giải ngân (tên giả lập. không phải ngân hàng hay ví thật). Dùng cho: C. Số dòng: 3.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_doi_tac` | chữ | gốc | Mã đối tác (khóa chính), ví dụ DT01 |  |
| `ten` | chữ | gốc | Tên đối tác |  |
| `loai` | chữ | gốc | ngan_hang hoặc vi_dien_tu |  |
| `phi_chuyen_tien` | tiền (đ) | gốc | Chi phí nền tảng trả cho đối tác mỗi lượt chuyển tiền |  |
| `trang_thai` | chữ | gốc | hoat_dong |  |

### `doanh_nghiep`: Doanh nghiệp đối tác

8 doanh nghiệp đã ký hợp tác chia sẻ dữ liệu chấm công và bảng lương (tên giả lập). Dùng cho: B (1 dòng của mình). C (tất cả). Số dòng: 8.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_dn` | chữ | gốc | Mã doanh nghiệp (khóa chính), ví dụ DN05 |  |
| `ten` | chữ | gốc | Tên doanh nghiệp (giả lập) |  |
| `nganh` | chữ | gốc | Ngành: May mặc, Điện tử, Giày da, Chế biến thực phẩm, Lắp ráp cơ khí |  |
| `tinh_thanh` | chữ | gốc | Tỉnh/thành đặt nhà máy (giả lập) |  |
| `ngay_ky_hop_dong` | ngày | gốc | Ngày ký hợp tác với nền tảng |  |
| `tong_nhan_su` | số nguyên | gốc | Tổng số lao động của doanh nghiệp (cả người chưa đăng ký dùng ứng lương) |  |
| `so_nv_dang_ky` | số nguyên | tính | Số lao động đang làm đã đăng ký dùng ứng lương | đếm nhan_vien |
| `ty_le_dang_ky` | tỷ lệ (0-1) | tính | Tỷ lệ đăng ký = số đã đăng ký / tổng nhân sự |  |
| `phi_dich_vu_moi_nv` | tiền (đ) | gốc | Phí dịch vụ doanh nghiệp trả mỗi nhân viên đăng ký mỗi tháng |  |
| `hinh_thuc_dong_bo` | chữ | gốc | api (tự động mỗi ngày) hoặc tai_file (quản lý tải bảng chấm công) |  |
| `dong_bo_cham_cong_lan_cuoi` | ngày giờ | gốc | Lần gần nhất nền tảng nhận dữ liệu chấm công |  |
| `trang_thai` | chữ | gốc | hoat_dong hoặc tam_dung_giai_ngan |  |
| `nguoi_lien_he` | chữ | gốc | Người quản lý phụ trách (tài khoản đăng nhập giao diện B) | → tai_khoan_quan_tri |
| `email_lien_he` | chữ | gốc | Email liên hệ (đuôi .example, không phải email thật) |  |

### `nhan_vien`: Công nhân

3.000 công nhân đang làm đã đăng ký + một số người đã nghỉ việc (còn xuất hiện trong lịch sử khoản ứng). Dùng cho: A (đăng nhập bằng số điện thoại). B. C. Số dòng: 3.032.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_nv` | chữ | gốc | Mã công nhân (khóa chính), ví dụ CN0003 |  |
| `ho_ten` | chữ | gốc | Họ tên (giả lập) |  |
| `so_dien_thoai` | chữ | gốc | Số điện thoại 10 số dùng để đăng nhập giao diện A (số giả lập) |  |
| `ma_dn` | chữ | gốc | Doanh nghiệp đang/đã làm việc | → doanh_nghiep.ma_dn |
| `bo_phan` | chữ | gốc | Bộ phận / tổ sản xuất |  |
| `luong_thang` | tiền (đ) | gốc | Lương tháng theo bảng lương (đ) |  |
| `ngay_vao_lam` | ngày | gốc | Ngày vào làm tại doanh nghiệp |  |
| `tham_nien_thang` | số nguyên | tính | Thâm niên (tháng) tính đến ngày dữ liệu, hoặc đến ngày nghỉ việc |  |
| `ngay_dang_ky` | ngày | gốc | Ngày đăng ký dùng ứng lương (đã xác thực eKYC) |  |
| `ma_doi_tac_nhan_tien` | chữ | gốc | Ngân hàng/ví công nhân liên kết để nhận tiền | → doi_tac_thanh_toan.ma_doi_tac |
| `tai_khoan_nhan_tien` | chữ | gốc | Số tài khoản/ví đã che, chỉ hiện 4 số cuối |  |
| `trang_thai` | chữ | gốc | dang_lam hoặc da_nghi_viec |  |
| `ngay_nghi_viec` | ngày | gốc | Ngày nghỉ việc (chỉ khi da_nghi_viec) |  |

### `cham_cong`: Chấm công kỳ hiện tại

Chấm công tháng 11/2026 của công nhân đang làm. tính đến ngày dữ liệu. Dùng cho: A (lương đã kiếm). B (Chấm công và lương). Số dòng: 3.000.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_nv` | chữ | gốc | Công nhân | → nhan_vien.ma_nv |
| `ky_luong` | chữ | gốc | Kỳ lương | → ky_luong.ma_ky |
| `ngay_cong_chuan` | số nguyên | gốc | Ngày công chuẩn của tháng (26) |  |
| `ngay_cong_den_hien_tai` | số nguyên | tính | Số ngày công = ngày đi làm + ngày nghỉ phép có lương |  |
| `ngay_nghi_co_phep` | số nguyên | tính | Số ngày nghỉ phép (ký hiệu P) |  |
| `ngay_nghi_khong_luong` | số nguyên | tính | Số ngày nghỉ không lương (ký hiệu K) |  |
| `gio_tang_ca` | số nguyên | gốc | Số giờ tăng ca trong tháng |  |
| `so_lan_di_muon` | số nguyên | gốc | Số lần đi muộn |  |
| `mau_cham_cong` | chữ | gốc | 30 ký tự cho ngày 1 đến 30: X đi làm, P nghỉ phép, K nghỉ không lương, N nghỉ chủ nhật, - chưa tới ngày |  |
| `luong_ngay` | tiền (đ) | tính | Lương ngày = lương tháng / 26 |  |
| `luong_da_kiem` | tiền (đ) | tính | Lương đã kiếm = lương ngày x số ngày công |  |
| `cap_nhat_luc` | ngày giờ | gốc | Lần doanh nghiệp đồng bộ/tải dữ liệu chấm công gần nhất |  |

### `khoan_ung`: Yêu cầu / khoản ứng lương

Mỗi dòng là một yêu cầu ứng (kể cả bị từ chối). Mỗi công nhân tối đa 1 yêu cầu mỗi kỳ. Dùng cho: A (lịch sử). B (khoản ứng gần đây). C (rủi ro. thu hồi). Số dòng: 4.243.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_yeu_cau` | chữ | gốc | Mã yêu cầu dạng YC-000001 (khóa chính) |  |
| `ma_nv` | chữ | gốc | Công nhân gửi yêu cầu | → nhan_vien.ma_nv |
| `ma_dn` | chữ | gốc | Doanh nghiệp của công nhân (lặp lại để lọc nhanh) | → doanh_nghiep.ma_dn |
| `ky_luong` | chữ | gốc | Kỳ lương sẽ khấu trừ khoản ứng | → ky_luong.ma_ky |
| `thoi_diem_yeu_cau` | ngày giờ | gốc | Lúc công nhân bấm yêu cầu |  |
| `ngay_cong_luc_ung` | số nguyên | gốc | Số ngày công tính đến lúc yêu cầu (theo chấm công) |  |
| `tham_nien_luc_ung_thang` | số nguyên | tính | Thâm niên (tháng) tại ngày yêu cầu |  |
| `luong_da_kiem_luc_ung` | tiền (đ) | tính | Lương đã kiếm = lương tháng / 26 x ngày công |  |
| `han_muc_luc_ung` | tiền (đ) | tính | Hạn mức = MIN(50% lương đã kiếm, trần 3.000.000đ), làm tròn xuống 1.000đ; 0 nếu chưa đủ thâm niên |  |
| `so_tien_yeu_cau` | tiền (đ) | gốc | Số tiền công nhân xin ứng |  |
| `trang_thai_xet_duyet` | chữ | tính | duyet_du / duyet_mot_phan / tu_choi |  |
| `ly_do_tu_choi` | chữ | tính | chua_du_tham_nien nếu bị từ chối |  |
| `so_tien_duyet` | tiền (đ) | tính | Số tiền được duyệt và giải ngân = MIN(yêu cầu, hạn mức); 0 nếu từ chối |  |
| `phi` | tiền (đ) | tính | Phí = MAX(15.000đ, 2% x số tiền duyệt) |  |
| `so_tien_khau_tru` | tiền (đ) | tính | Số tiền sẽ khấu trừ vào lương = số tiền duyệt + phí |  |
| `so_ngay_ung` | số nguyên | tính | Số ngày ứng đến kỳ lương = 30 - ROUND(ngày công x 30/26) + 5 |  |
| `lai_suat_quy_doi_nam` | tỷ lệ (0-1) | tính | Chi phí quy đổi theo năm = phí / số tiền x 365 / số ngày ứng |  |
| `he_so_rui_ro_tham_nien` | số thực | tính | Hệ số rủi ro tra theo thâm niên (2,0 / 1,3 / 0,8 / 0,5) | → he_so_tham_nien |
| `ton_that_ky_vong_lac_quan` | tiền (đ) | tính | Tổn thất kỳ vọng do bỏ việc (lạc quan) = số tiền x MIN(1, xác suất x hệ số) x (1 - tỷ lệ thu hồi) |  |
| `ton_that_ky_vong_co_so` | tiền (đ) | tính | Như trên, kịch bản cơ sở |  |
| `ton_that_ky_vong_bi_quan` | tiền (đ) | tính | Như trên, kịch bản bi quan |  |
| `ma_giao_dich` | chữ | gốc | Mã giao dịch giải ngân dạng UL-XXXXXX; trống nếu bị từ chối |  |
| `thoi_diem_giai_ngan` | ngày giờ | gốc | Lúc tiền được chuyển (vài giây sau khi yêu cầu) |  |
| `ma_doi_tac` | chữ | gốc | Ngân hàng/ví nhận lệnh giải ngân | → doi_tac_thanh_toan.ma_doi_tac |
| `ma_tham_chieu_doi_tac` | chữ | gốc | Mã tham chiếu phía ngân hàng/ví, dùng để đối soát |  |
| `thiet_bi_id` | chữ | gốc | Mã thiết bị gửi yêu cầu (phục vụ phát hiện gian lận) |  |
| `trang_thai_thu_hoi` | chữ | tính | cho_khau_tru (chưa tới kỳ lương) / da_khau_tru / dang_thu_hoi (quá hạn tới 30 ngày) / no_xau (quá hạn trên 30 ngày); trống nếu bị từ chối |  |
| `ngay_khau_tru_du_kien` | ngày | tính | Ngày trả lương của kỳ = ngày dự kiến khấu trừ |  |
| `ngay_khau_tru_thuc_te` | ngày | gốc | Ngày doanh nghiệp thực sự khấu trừ vào lương |  |
| `ngay_nen_tang_nhan_tien` | ngày | gốc | Ngày nền tảng nhận lại tiền từ doanh nghiệp |  |
| `so_tien_da_thu` | tiền (đ) | gốc | Số tiền nền tảng đã thu hồi |  |
| `so_du_no` | tiền (đ) | tính | Còn phải thu = số tiền khấu trừ - đã thu (gồm cả khoản chưa tới hạn) |  |
| `so_ngay_qua_han` | số nguyên | tính | Số ngày quá hạn tính đến ngày dữ liệu (chỉ khi còn nợ sau hạn hoàn tiền) |  |
| `ly_do_thu_thieu` | chữ | gốc | nghi_viec_dot_xuat hoặc doanh_nghiep_chua_hoan nếu thu thiếu |  |

### `doi_soat_ky_luong`: Đối soát kỳ lương theo doanh nghiệp

Mỗi dòng là một doanh nghiệp trong một kỳ: cần khấu trừ bao nhiêu. đã hoàn bao nhiêu. hoàn đúng hạn không. Dùng cho: B (Đối soát kỳ lương). C (Thu hồi). Số dòng: 21.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_dn` | chữ | gốc | Doanh nghiệp | → doanh_nghiep.ma_dn |
| `ky_luong` | chữ | gốc | Kỳ lương | → ky_luong.ma_ky |
| `ngay_tra_luong` | ngày | tính | Ngày trả lương / khấu trừ |  |
| `han_hoan_tien` | ngày | tính | Hạn hoàn tiền cho nền tảng |  |
| `so_khoan_can_khau_tru` | số nguyên | tính | Số khoản ứng cần khấu trừ |  |
| `so_nv_bi_khau_tru` | số nguyên | tính | Số công nhân bị khấu trừ |  |
| `tong_can_khau_tru` | tiền (đ) | tính | Tổng tiền cần khấu trừ (ứng + phí) |  |
| `tong_da_hoan` | tiền (đ) | tính | Tổng đã hoàn cho nền tảng tính đến ngày dữ liệu |  |
| `tong_con_no` | tiền (đ) | tính | Còn thiếu = cần khấu trừ - đã hoàn |  |
| `ngay_hoan_thuc_te` | ngày | gốc | Ngày doanh nghiệp hoàn đợt chính |  |
| `so_ngay_tre` | số nguyên | tính | Số ngày hoàn trễ so với hạn (0 nếu đúng hạn) |  |
| `trang_thai` | chữ | tính | cho_ky_luong / hoan_du_dung_han / hoan_cham / hoan_thieu |  |
| `ghi_chu` | chữ | tính | Ghi chú tóm tắt |  |

### `doi_soat_doi_tac_ngay`: Đối soát giải ngân với ngân hàng/ví theo ngày

Mỗi dòng là một đối tác trong một ngày: hệ thống ghi bao nhiêu lệnh. đối tác ghi bao nhiêu. Dùng cho: C (Đối soát ngân hàng/ví). Số dòng: 153.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ngay` | ngày | gốc | Ngày giải ngân |  |
| `ma_doi_tac` | chữ | gốc | Đối tác | → doi_tac_thanh_toan.ma_doi_tac |
| `so_lenh_he_thong` | số nguyên | tính | Số lệnh giải ngân theo hệ thống | đếm khoan_ung |
| `tong_tien_he_thong` | tiền (đ) | tính | Tổng tiền theo hệ thống | cộng khoan_ung |
| `so_lenh_doi_tac` | số nguyên | gốc | Số lệnh theo sao kê của đối tác |  |
| `tong_tien_doi_tac` | tiền (đ) | gốc | Tổng tiền theo sao kê của đối tác |  |
| `chenh_lech` | tiền (đ) | tính | Chênh lệch = hệ thống - đối tác |  |
| `trang_thai` | chữ | tính | khop / lech_cho_xu_ly / lech_da_xu_ly |  |
| `ghi_chu` | chữ | gốc | Ghi chú khi có chênh lệch |  |

### `canh_bao`: Cảnh báo

Cảnh báo rủi ro và vận hành. gồm cả cảnh báo đang mở và đã xử lý. Dùng cho: C (Cảnh báo). B (một phần). Số dòng: 11.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_canh_bao` | chữ | gốc | Mã cảnh báo dạng CB-0001 (khóa chính) |  |
| `thoi_diem` | ngày giờ | gốc | Lúc phát sinh |  |
| `muc_do` | chữ | gốc | thong_tin / canh_bao / nghiem_trong |  |
| `loai` | chữ | gốc | hoan_tien_cham / lai_suat_vuot_nguong / ung_lien_tiep / no_qua_han / doi_soat_lech |  |
| `tieu_de` | chữ | gốc | Tiêu đề ngắn hiển thị trên danh sách |  |
| `mo_ta` | chữ | gốc | Mô tả chi tiết |  |
| `doi_tuong_loai` | chữ | gốc | cong_ty / nhan_vien / doi_tac / he_thong |  |
| `doi_tuong_id` | chữ | gốc | Mã đối tượng liên quan (mã DN, mã NV, mã đối tác hoặc 'he_thong') |  |
| `trang_thai` | chữ | gốc | moi / dang_xu_ly / da_xu_ly |  |
| `nguoi_xu_ly` | chữ | gốc | Tài khoản vận hành xử lý | → tai_khoan_quan_tri |
| `xu_ly_luc` | ngày giờ | gốc | Lúc xử lý xong (chỉ khi da_xu_ly) |  |
| `ghi_chu_xu_ly` | chữ | gốc | Ghi chú xử lý |  |

### `nhat_ky_he_thong`: Nhật ký hệ thống

Nhật ký thao tác của hệ thống. quản lý doanh nghiệp và đội vận hành từ 01/11 đến 27/11/2026. Dùng cho: C (Nhật ký hệ thống). Số dòng: 394.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_nhat_ky` | chữ | gốc | Mã nhật ký dạng NK-000001 (khóa chính) |  |
| `thoi_diem` | ngày giờ | gốc | Lúc xảy ra |  |
| `ma_tai_khoan` | chữ | gốc | Tài khoản thực hiện, hoặc HE_THONG | → tai_khoan_quan_tri |
| `vai_tro` | chữ | gốc | he_thong / quan_ly_cong_ty / van_hanh_nen_tang |  |
| `hanh_dong` | chữ | gốc | dang_nhap / tai_bang_cham_cong / dong_bo_cham_cong_api / chay_doi_soat_ngay / xuat_file_doi_soat / xuat_bao_cao / xu_ly_canh_bao |  |
| `doi_tuong` | chữ | gốc | Đối tượng bị tác động (mã DN, mã cảnh báo...) |  |
| `chi_tiet` | chữ | gốc | Mô tả chi tiết |  |
| `ket_qua` | chữ | gốc | thanh_cong hoặc that_bai |  |

### `tai_khoan_quan_tri`: Tài khoản quản lý và vận hành

Tài khoản người dùng web: quản lý của từng doanh nghiệp (giao diện B) và đội vận hành nền tảng (giao diện C). Dùng cho: B. C (đăng nhập). Số dòng: 13.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_tai_khoan` | chữ | gốc | Mã tài khoản (khóa chính), ví dụ QL-DN05-01, VH-01 |  |
| `ho_ten` | chữ | gốc | Họ tên (giả lập) |  |
| `vai_tro` | chữ | gốc | quan_ly_cong_ty (giao diện B) hoặc van_hanh_nen_tang (giao diện C) |  |
| `ma_dn` | chữ | gốc | Doanh nghiệp phụ trách (trống với tài khoản vận hành) | → doanh_nghiep.ma_dn |
| `email` | chữ | gốc | Email đăng nhập (đuôi .example, không phải email thật) |  |
| `trang_thai` | chữ | gốc | hoat_dong |  |
| `lan_dang_nhap_cuoi` | ngày giờ | gốc | Lần đăng nhập gần nhất |  |

### `cau_hinh`: Cấu hình sản phẩm và giả định

Toàn bộ tham số của mô hình. lấy từ sheet Gia_dinh của file Excel mô hình cũ. cộng 4 tham số bổ sung. Dùng cho: B (xem chính sách). C (xem và sửa). Số dòng: 29.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `ma_tham_so` | chữ | gốc | Tên tham số (khóa chính), trùng tên named range trong Excel cũ |  |
| `nhom` | chữ | gốc | chu_ky / han_muc / phi / chi_phi / quy_mo / rui_ro |  |
| `ten_hien_thi` | chữ | gốc | Tên hiển thị |  |
| `gia_tri` | số thực | gốc | Giá trị (tỷ lệ lưu dạng số thập phân: 0,5 = 50%) |  |
| `kieu` | chữ | gốc | ty_le / tien / so_ngay / so_thang / so_luong |  |
| `mo_ta` | chữ | gốc | Ý nghĩa của tham số |  |
| `nguon` | chữ | gốc | mo_hinh_excel hoặc bo_sung_cho_du_lieu_gia_lap |  |

### `he_so_tham_nien`: Hệ số rủi ro theo thâm niên

Bảng tra: thâm niên càng ngắn. khả năng bỏ việc đột ngột càng cao. Dùng cho: C. Số dòng: 4.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `tu_thang` | số nguyên | gốc | Từ bao nhiêu tháng thâm niên trở lên |  |
| `he_so` | số thực | gốc | Hệ số nhân với xác suất bỏ việc |  |

### `tong_hop`: Số liệu tổng hợp để đối chiếu

Các con số tổng hợp tính sẵn từ dữ liệu. App tính lại từ các bảng trên phải ra đúng các số này. Chỉ có trong JSON; trong Excel là sheet Tong_hop_doi_chieu (công thức). Dùng cho: B. C (kiểm tra con số trên dashboard). Số dòng: 102.

| Cột | Kiểu | Loại | Ý nghĩa | Khóa ngoại / ghi chú |
|---|---|---|---|---|
| `pham_vi` | chữ | gốc | toan_he_thong / mã DN / kich_ban_lac_quan / kich_ban_co_so / kich_ban_bi_quan |  |
| `ky_luong` | chữ | gốc | Kỳ lương của chỉ số |  |
| `chi_so` | chữ | gốc | Tên chỉ số |  |
| `gia_tri` | số thực | gốc | Giá trị |  |
| `don_vi` | chữ | gốc | dong / luot / nguoi / ty_le / so |  |
