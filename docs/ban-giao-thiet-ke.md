# Tài liệu bối cảnh và thiết kế ban đầu

> Đây là phần bối cảnh và thiết kế của đồ án ở thời điểm 27/11/2026, trước khi dựng ứng dụng đầy đủ. Các mục về trạng thái công việc và danh sách việc còn lại đã được lược bỏ vì lỗi thời. Xem `README.md` để biết sản phẩm hiện tại. Các liên kết riêng tư tới bản thiết kế trên nền tảng thiết kế đã được gỡ. Đánh số mục giữ nguyên như bản gốc nên không liên tục. Các file thiết kế giao diện (`*.dc.html`) nhắc ở mục 6 không nằm trong kho này. File Excel mô hình ban đầu (`Demo_Ung_luong_linh_hoat.xlsx`) không nằm trong kho này; bộ dữ liệu hiện tại ở thư mục `data/`.

## 1. Bối cảnh môn học

- Học phần đại học "Công nghệ tài chính", yêu cầu đề tài Loại B: Đề xuất giải pháp Fintech (theo đề xuất khung chương trình).
- Danh sách đề tài gợi ý của khung chương trình (nhóm không chọn trong danh sách này mà đề xuất đề tài khác):
  - B1: Ứng dụng quản lý chi tiêu có AI cho sinh viên (giao diện 5–7 màn hình, mô hình doanh thu; chương C5)
  - B2: Chấm điểm tín dụng hộ kinh doanh bằng dữ liệu thay thế (bảng chấm điểm Excel, 200 hồ sơ giả lập; C5, C6)
  - B3: Phát hiện giao dịch bất thường cho ví điện tử (bộ quy tắc trên 1.000 giao dịch giả lập, tỷ lệ phát hiện và cảnh báo nhầm; C5, C6)
  - B4: Quản lý dòng tiền cho doanh nghiệp nhỏ và vừa (mô phỏng giao diện, kết nối Open API ngân hàng mô tả; C2)
  - B5: Giáo dục tài chính và cảnh báo lừa đảo cho người trẻ (nội dung, kênh triển khai, bộ chỉ số; C1, C6)
  - B6: Token hóa tài sản hoặc hợp đồng thông minh (sơ đồ luồng, logic "nếu - thì"; C3, C4)
- Chưa rõ giảng viên yêu cầu sản phẩm demo tối thiểu nào cho đề tài tự chọn (cần giao diện hay chỉ cần bảng tính). Cần hỏi lại giảng viên.

## 2. Đề tài đã chọn

**Tên chính thức:** "Đề xuất giải pháp Fintech về ứng lương linh hoạt dựa trên dữ liệu chấm công và bảng lương cho công nhân, lao động phổ thông tại Việt Nam".

Các đề tài thay thế đã được đề xuất (để tham khảo): (2) sổ bán hàng tự động từ giao dịch QR cho tiểu thương; (3) bảo hiểm theo mức sử dụng cho shipper, tài xế công nghệ; (4) tiết kiệm tự động bằng làm tròn giao dịch; (5) robo-advisor đơn giản cho người mới đầu tư; (6) chuyển học phí, sinh hoạt phí cho du học sinh; (7) thanh toán và tín dụng theo mùa vụ cho nông dân; (8) chấm điểm "dấu chân carbon" từ chi tiêu.

**Ý tưởng cốt lõi:** công nhân thiếu tiền giữa tháng nên dễ vay nóng. Nền tảng cho rút trước một phần lương đã làm ra (tính từ dữ liệu chấm công), rồi thu hồi bằng cách doanh nghiệp khấu trừ vào kỳ lương. Nguồn trả nợ là lương nên rủi ro thấp hơn cho vay thông thường.

**Bốn bên:** công nhân, doanh nghiệp, nền tảng ứng lương, ngân hàng hoặc ví đối tác.

**Luồng hoạt động:**
1. Doanh nghiệp ký hợp tác, chia sẻ dữ liệu chấm công và bảng lương.
2. Công nhân đăng ký, xác thực danh tính (eKYC), liên kết ví hoặc tài khoản.
3. Hệ thống tính lương đã kiếm = lương ngày x số ngày công đến hiện tại.
4. Hạn mức = tỷ lệ cố định (50%) lương đã kiếm, có trần tuyệt đối.
5. Công nhân yêu cầu, hệ thống kiểm tra và giải ngân gần như tức thì.
6. Đến kỳ lương, doanh nghiệp khấu trừ khoản đã ứng và hoàn cho nền tảng, phần còn lại chuyển cho công nhân.

**Rủi ro chính:** không phải cố tình quỵt nợ mà là công nhân bỏ việc đột ngột trước kỳ lương, doanh nghiệp chậm hoặc không hoàn tiền, gian lận dữ liệu chấm công. Cách giảm: hạn mức theo lương đã kiếm, thỏa thuận khấu trừ với doanh nghiệp, đối chiếu chấm công định kỳ.

**Mô hình doanh thu:** phí mỗi lượt ứng (công nhân hoặc doanh nghiệp trả), phí dịch vụ doanh nghiệp trả mỗi công nhân (coi là phúc lợi giữ chân lao động), bán chéo tiết kiệm hoặc bảo hiểm.

## 4. File Excel `Demo_Ung_luong_linh_hoat.xlsx`

### 4.1 Cấu trúc sheet

- **Huong_dan**: mục đích, cấu trúc, chú thích màu (chữ xanh là ô nhập, chữ đen là công thức, nền vàng là giả định then chốt), cách dùng, lưu ý.
- **Gia_dinh**: toàn bộ tham số (ô nhập duy nhất). Dùng named range, ví dụ `Ty_le_han_muc`, `Tran_ung`.
- **Du_lieu**: 300 công nhân giả lập, hàng 6 đến 305, cột A–V.
- **Mo_phong**: thống kê xử lý yêu cầu, lãi suất quy đổi, tổn thất theo 3 kịch bản, giải ngân theo ngành.
- **Doanh_thu**: doanh thu, chi phí, lợi nhuận theo kịch bản ở quy mô mô hình, điểm hòa vốn, bảng độ nhạy theo mức phí.
- **Bieu_do**: 3 biểu đồ (doanh thu, chi phí, lợi nhuận theo kịch bản; kết quả xử lý yêu cầu; giải ngân theo ngành).

### 4.2 Tham số (sheet Gia_dinh)

| Tham số | Tên named range | Giá trị |
|---|---|---|
| Ngày công chuẩn mỗi tháng | `Ngay_cong_chuan` | 26 |
| Chu kỳ lương (ngày) | `Chu_ky_luong` | 30 |
| Ngày từ chốt công đến trả lương | `Ngay_cho_tra_luong` | 5 |
| Tỷ lệ hạn mức trên lương đã kiếm | `Ty_le_han_muc` | 50% |
| Trần tuyệt đối mỗi lần ứng | `Tran_ung` | 3.000.000đ |
| Thâm niên tối thiểu | `Tham_nien_toi_thieu` | 3 tháng |
| Phí tối thiểu mỗi lần | `Phi_toi_thieu` | 15.000đ |
| Tỷ lệ phí | `Ty_le_phi` | 2% |
| Ngưỡng lãi suất tham chiếu | `Nguong_lai_suat` | 20%/năm |
| Chi phí chuyển tiền mỗi lượt | `Chi_phi_chuyen_tien` | 3.000đ |
| Chi phí eKYC mỗi công nhân (một lần) | `Chi_phi_ekyc` | 10.000đ |
| Số tháng phân bổ eKYC | `So_thang_phan_bo` | 12 |
| Lãi suất vốn huy động | `Lai_suat_von` | 10%/năm |
| Chi phí cố định mỗi tháng | `Chi_phi_co_dinh` | 30.000.000đ |
| Phí dịch vụ doanh nghiệp trả mỗi công nhân mỗi tháng | `Phi_dich_vu_DN` | 8.000đ |
| Quy mô công nhân đăng ký | `Quy_mo_CN` | 3.000 |

Giả định rủi ro theo kịch bản:

| Tham số | Lạc quan | Cơ sở | Bi quan |
|---|---|---|---|
| Xác suất bỏ việc đột ngột trước kỳ lương (`Xs_LQ/CS/BQ`) | 0,8% | 1,5% | 3,5% |
| Tỷ lệ thu hồi sau khi bỏ việc (`Thu_hoi_LQ/CS/BQ`) | 60% | 50% | 30% |
| Tỷ lệ khoản ứng mất do doanh nghiệp không hoàn (`DN_LQ/CS/BQ`) | 0% | 0,2% | 1,0% |

Hệ số rủi ro theo thâm niên (`TN_Nguong`, `TN_He_so`, tra theo MATCH loại 1): từ 0 tháng hệ số 2,0; từ 6 tháng hệ số 1,3; từ 12 tháng hệ số 0,8; từ 24 tháng hệ số 0,5.

### 4.3 Công thức sheet Du_lieu (hàng r)

Cột nhập (chữ xanh, dữ liệu giả lập): A Mã CN, B Doanh nghiệp, C Ngành, D Lương tháng, E Thâm niên (tháng), F Ngày công đến lúc ứng, G Có yêu cầu ứng (1/0), H Số tiền yêu cầu.

Cột công thức:
- I Lương ngày = `D/Ngay_cong_chuan`
- J Lương đã kiếm = `I*F`
- K Đủ điều kiện = `IF(E>=Tham_nien_toi_thieu,1,0)`
- L Hạn mức = `K*MIN(J*Ty_le_han_muc,Tran_ung)`
- M Số tiền duyệt = `IF(G=1,MIN(H,L),0)`
- N Trạng thái = "Không ứng" / "Từ chối: chưa đủ thâm niên" / "Duyệt một phần" (M<H) / "Duyệt đủ"
- O Phí = `IF(M>0,MAX(Phi_toi_thieu,Ty_le_phi*M),0)`
- P Số ngày ứng đến kỳ lương = `Chu_ky_luong - ROUND(F*Chu_ky_luong/Ngay_cong_chuan,0) + Ngay_cho_tra_luong`
- Q Lãi suất quy đổi/năm = `O/M*365/P`
- R Chi phí vốn = `M*Lai_suat_von*P/365`
- S Hệ số rủi ro thâm niên = `INDEX(TN_He_so,MATCH(E,TN_Nguong,1))`
- T, U, V Tổn thất kỳ vọng (lạc quan, cơ sở, bi quan) = `M*MIN(1,Xs_x*S)*(1-Thu_hoi_x)`

Tổn thất do doanh nghiệp không hoàn = tổng giải ngân x `DN_x`. Tổng tổn thất = hai khoản trên.

### 4.4 Cách tạo dữ liệu giả lập (để dựng lại)

- Bộ sinh ngẫu nhiên: `random.Random(2026)`, 300 công nhân.
- 8 doanh nghiệp (ngành, lương trung bình): DN01 may mặc 8,6 triệu; DN02 may mặc 8,4; DN03 điện tử 9,6; DN04 điện tử 9,8; DN05 giày da 8,8; DN06 giày da 8,7; DN07 chế biến thực phẩm 8,2; DN08 lắp ráp cơ khí 10,2. Trọng số chọn doanh nghiệp: 18, 10, 16, 8, 14, 8, 12, 14.
- Lương: phân phối chuẩn quanh lương trung bình của doanh nghiệp, độ lệch chuẩn 1,1 triệu, giới hạn 6,5 đến 14 triệu, làm tròn 100.000đ.
- Thâm niên: phân phối mũ trung bình 20 tháng cộng 1, giới hạn 1 đến 84.
- Ngày công đến lúc ứng: ngẫu nhiên nguyên 6 đến 22.
- Có yêu cầu ứng: 65%. Số tiền yêu cầu chọn từ 500.000, 1.000.000, 1.500.000, 2.000.000, 2.500.000, 3.000.000, 4.000.000 với trọng số 12, 30, 22, 18, 8, 7, 3.

### 4.5 Công thức mô hình doanh thu (sheet Doanh_thu)

- Hệ số quy mô = `Quy_mo_CN / số công nhân mẫu (300)`.
- Doanh thu = phí thu từ công nhân (phí mẫu x hệ số) + phí dịch vụ doanh nghiệp (`Quy_mo_CN x Phi_dich_vu_DN`).
- Chi phí biến đổi = chi phí chuyển tiền (số lượt duyệt x 3.000 x hệ số) + eKYC phân bổ (`Quy_mo_CN x Chi_phi_ekyc / So_thang_phan_bo`) + chi phí vốn + tổn thất tín dụng (từ Mo_phong x hệ số).
- Chi phí cố định = `Chi_phi_co_dinh`. Lợi nhuận = doanh thu trừ tổng chi phí.
- Đóng góp mỗi công nhân = (doanh thu trừ chi phí biến đổi) / `Quy_mo_CN`. Số công nhân hòa vốn = `Chi_phi_co_dinh` / đóng góp mỗi công nhân (làm tròn lên).
- Bảng độ nhạy: tỷ lệ phí 1%, 1,5%, 2%, 2,5%, 3%; giả định nhu cầu không đổi khi đổi phí.

### 4.6 Kết quả với bộ giả định ban đầu (mô hình 300 công nhân)

- Mẫu 300 công nhân: 200 yêu cầu ứng; 138 duyệt đủ, 39 duyệt một phần, 23 bị từ chối do chưa đủ thâm niên; 100 không ứng. Tổng giải ngân khoảng 248,8 triệu đồng.
- Lãi suất quy đổi bình quân của phí khoảng **40,9%/năm**, vượt ngưỡng tham chiếu 20%.
- Lợi nhuận mỗi tháng ở quy mô 3.000 công nhân: **+16,6 triệu** (lạc quan), **+1,1 triệu** (cơ sở), **−60,5 triệu** (bi quan).
- Điểm hòa vốn kịch bản cơ sở: khoảng **2.892** công nhân.
- Độ nhạy theo phí (kịch bản cơ sở): phí 1,5% lỗ khoảng 10,7 triệu/tháng; phí 3% có lãi nhưng lãi suất quy đổi lên khoảng 60%/năm. Đây là điểm đánh đổi đáng đưa vào phần thảo luận.
- Các tham số chỉ để minh họa và là giả định của nhóm; nên thay bằng nguồn thực tế khi có.
- Bộ dữ liệu hiện tại trong `data/` được sinh lại ở quy mô 3.000 công nhân nên số liệu khác nhẹ (ví dụ chi phí quy đổi bình quân khoảng 44,6%/năm, lợi nhuận kịch bản cơ sở khoảng +1,2 triệu/tháng).

## 5. Sơ đồ luồng (mô tả để dựng lại hoặc xuất ảnh)

**Sơ đồ 1: Luồng 4 bên.** Bố cục: Công nhân ở trên bên trái, Doanh nghiệp ở trên bên phải, Nền tảng ứng lương ở giữa, Ngân hàng/ví ở dưới giữa. Mũi tên:
- Công nhân → Nền tảng: "Yêu cầu ứng".
- Doanh nghiệp → Nền tảng: "Dữ liệu công, lương".
- Nền tảng → Ngân hàng/ví: "Lệnh giải ngân".
- Ngân hàng/ví → Công nhân: "Tiền ứng".
- Doanh nghiệp → Nền tảng (nét đứt): "Hoàn tiền khấu trừ" (thu hồi vào kỳ lương).
Chú thích: nét liền là luồng ứng lương, nét đứt là thu hồi vào kỳ lương. Nền tảng tô màu xanh ngọc, các bên còn lại màu xám.

**Sơ đồ 2: Quy trình xét duyệt và nhánh rủi ro.** Luồng chính (xuống): Công nhân gửi yêu cầu ứng → "Đủ thâm niên tối thiểu?" → (Có) Tính hạn mức ứng (50% lương đã kiếm, có trần) → Duyệt và giải ngân (nhận tiền gần như tức thì) → Kỳ lương: khấu trừ, hoàn tiền (doanh nghiệp hoàn nền tảng). Nhánh "Không" từ bước kiểm tra thâm niên → Từ chối yêu cầu. Nhánh rủi ro (màu cam): từ bước kỳ lương, nếu "Thu thiếu" → Rủi ro không thu hồi (bỏ việc đột ngột, doanh nghiệp chậm) → Xử lý tổn thất (thu hồi từ lương cuối).

## 6. Bản thiết kế giao diện (canvas)


Tiêu đề trên cùng: "A. Nhân viên (mobile): 7 màn hình".

| Khung | File | Vị trí (x, y), kích thước | Ghi chú |
|---|---|---|---|
| 1. Tổng quan | `Main.dc.html` | (0, 0), 390x844 | Lương đã kiếm, hạn mức, nút "Ứng lương ngay" |
| 2. Chọn số tiền | `Chon-so-tien.dc.html` | (470, 0), 390x844 | Thanh trượt, chip số tiền, phí, chi phí quy đổi |
| 3. Xác nhận | `Xac-nhan.dc.html` | (940, 0), 390x844 | Tóm tắt, ô đồng ý khấu trừ |
| 4. Hoàn tất | `Hoan-tat.dc.html` | (1410, 0), 390x844 | Đã chuyển tiền, mã giao dịch |
| 5. Lịch sử | `Lich-su.dc.html` | (1880, 0), 390x844 | Danh sách khoản ứng và trạng thái |
| 6. Đăng nhập | `Dang-nhap.dc.html` | (0, 964), 390x844 | Số điện thoại, mã PIN |
| 7. Cá nhân | `Ca-nhan.dc.html` | (470, 964), 390x844 | Thông tin, đăng xuất |
| B. Quản lý công ty (web) | `Quan-ly-cong-ty.dc.html` | (0, 1928), 1440x900, expand fill | Dashboard cho doanh nghiệp đối tác |
| C. Vận hành nền tảng (web) | `Van-hanh-nen-tang.dc.html` | (1520, 1928), 1440x1000, expand fill | Dashboard nội bộ, thanh bên màu tối |

Phong cách chung: font Inter; nền #F4F7F5; thẻ #FFFFFF; chữ #14201F; chữ phụ #4A5A57; viền #D5DEDB; màu nhấn #0B6E5F; nền nhấn nhạt #DDF0EA; cảnh báo nền #FFF1CC chữ #5C3B00. Giao diện C có thanh bên nền #14201F.

Dữ liệu ví dụ dùng xuyên suốt ở giao diện A: công nhân CN003, doanh nghiệp DN05, lương tháng 8.600.000đ, 20/26 ngày công, lương đã kiếm khoảng 6.615.000đ, hạn mức 3.000.000đ, ứng 1.500.000đ, phí 30.000đ, khấu trừ 1.530.000đ sau 12 ngày; lịch sử có thêm khoản tháng trước 1.000.000đ phí 20.000đ đã khấu trừ. Chỗ chưa có dữ liệu để dạng placeholder: `[Tên công nhân]`, `[Số điện thoại]`, `[MÃ GIAO DỊCH]`.

**Giao diện B (quản lý công ty):** thanh bên (Tổng quan, Nhân viên, Khoản ứng, Chấm công và lương, Đối soát kỳ lương, Chính sách, Cài đặt); tiêu đề "Tổng quan kỳ lương", "DN05 · [Tên doanh nghiệp]", nút "Tải lên bảng chấm công" và "Xuất file đối soát". 4 chỉ số: nhân viên đã đăng ký 840/1.200 (70%); giải ngân tháng này 696.600.000đ (496 lượt); chờ khấu trừ kỳ lương 412.800.000đ; phí dịch vụ doanh nghiệp trả 6.720.000đ (840 x 8.000đ). Bảng "Khoản ứng gần đây" (mã NV, bộ phận, số tiền, phí, thời điểm, trạng thái; 6 dòng mẫu CN003, CN014, CN027, CN041, CN052, CN008). Khung "Đối soát kỳ lương" (tổng cần khấu trừ 412.800.000đ, 318 nhân viên bị khấu trừ, trạng thái đồng bộ chấm công) và "Chính sách đang áp dụng" (50% lương đã kiếm, trần 3.000.000đ, thâm niên 3 tháng, phí 2% tối thiểu 15.000đ).

**Giao diện C (vận hành nền tảng):** thanh bên (Tổng quan, Doanh nghiệp đối tác, Khoản ứng và rủi ro, Thu hồi và nợ xấu, Đối soát ngân hàng/ví, Cấu hình sản phẩm, Cảnh báo, Nhật ký hệ thống); nút "Xuất báo cáo" và "Tạm dừng giải ngân". 4 chỉ số: nhân viên đăng ký 3.000 (8 doanh nghiệp); giải ngân tháng này 2.488.000.000đ; dư nợ chờ thu hồi 1.475.000.000đ (59% giải ngân); lãi suất quy đổi bình quân 40,9%/năm kèm cờ "Vượt ngưỡng tham chiếu 20%". Bảng doanh nghiệp đối tác (nhân viên, giải ngân, dư nợ chờ thu, hoàn tiền kỳ trước): DN05 840 / 696.600.000đ / 412.800.000đ; DN01 460 / 381.500.000đ / 226.200.000đ; DN03 420 / 348.300.000đ / 206.500.000đ (chậm 2 ngày); DN02 250 / 207.300.000đ / 123.000.000đ; DN04 220 / 182.500.000đ / 108.200.000đ. Số nhân viên 8 doanh nghiệp cộng lại bằng 3.000 (DN06 230, DN07 280, DN08 300 là 3 doanh nghiệp còn lại). Khung lợi nhuận theo kịch bản (+16,6 / +1,1 / −60,5 triệu, hòa vốn khoảng 2.892), danh sách cảnh báo (DN03 hoàn tiền chậm; lãi suất quy đổi vượt ngưỡng; 3 tài khoản ứng liên tiếp trong ngày) và cấu hình sản phẩm kèm nút "Chỉnh sửa cấu hình".

Lưu ý: số liệu từng doanh nghiệp ở B và C được chia theo tỷ lệ số nhân viên (mẫu 300 công nhân nhân 10). Các trạng thái như "Chậm 2 ngày" và nội dung cảnh báo là minh họa, không đến từ mô hình.

## 8. Lưu ý pháp lý và đạo đức (cần tự tra cứu và trích dẫn)

- Phí ứng lương là tạm ứng tiền lương (quan hệ lao động) hay cho vay (hoạt động tín dụng)? Cách xác định ảnh hưởng đến việc có cần giấy phép không.
- Trần lãi suất cho vay trong Bộ luật Dân sự (mức tham chiếu 20%/năm dùng trong mô hình) và liệu phí quy đổi có bị coi là lãi suất hay không. Mô hình cho thấy phí 2% tương đương khoảng 40,9%/năm.
- Quy định về tạm ứng tiền lương và trả lương trong Bộ luật Lao động.
- Bảo vệ dữ liệu cá nhân khi doanh nghiệp chia sẻ dữ liệu chấm công và lương.
- Nguy cơ công nhân ứng liên tục thành thói quen, cần giới hạn số lần ứng.
- Chưa tra cứu văn bản hiện hành; mọi điểm trên phải được xác minh trước khi trích dẫn.
