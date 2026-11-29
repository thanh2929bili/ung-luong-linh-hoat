# Ứng lương linh hoạt: bản demo đồ án Công nghệ tài chính

Bản demo một nền tảng **ứng lương linh hoạt** cho công nhân và lao động phổ thông tại Việt Nam. Công nhân rút trước một phần lương đã làm ra (tính từ dữ liệu chấm công), doanh nghiệp khấu trừ khoản đã ứng vào kỳ lương rồi hoàn cho nền tảng.

Dự án gồm **một ứng dụng web chạy trực tiếp trên trình duyệt, không cần cài đặt**, trong đó có **ba giao diện** dùng chung một bộ dữ liệu mẫu: giao diện công nhân, giao diện quản lý công ty và giao diện vận hành nền tảng.

> **Đây là bản demo dùng dữ liệu mẫu.** Toàn bộ tên người, doanh nghiệp, số điện thoại, email, tài khoản và số tiền đều là **giả lập**, không có thật. Ứng dụng không kết nối ngân hàng hay ví nào, không có máy chủ, không chuyển tiền thật. Các tham số (phí 2%, hạn mức 50%, trần 3.000.000 đ...) là **giả định của đồ án**, chưa được kiểm chứng với thực tế và chưa phải ý kiến tư vấn tài chính hay pháp lý.

## Mục lục

1. [Nội dung kho](#nội-dung-kho)
2. [Ba giao diện](#ba-giao-diện)
3. [Cách chạy trên máy](#cách-chạy-trên-máy)
4. [Tài khoản demo](#tài-khoản-demo)
5. [Thử nhanh để thấy ba giao diện nối với nhau](#thử-nhanh-để-thấy-ba-giao-diện-nối-với-nhau)
6. [Bộ dữ liệu mẫu](#bộ-dữ-liệu-mẫu)
7. [Trạng thái demo được lưu ở đâu](#trạng-thái-demo-được-lưu-ở-đâu)
8. [Kiểm thử và hạn chế đã biết](#kiểm-thử-và-hạn-chế-đã-biết)
9. [Xem trực tuyến bằng GitHub Pages](#xem-trực-tuyến-bằng-github-pages)

## Nội dung kho

```
ung-luong-linh-hoat/
├── README.md                  File này
├── .gitignore
├── requirements.txt           Thư viện Python (chỉ cần khi sinh lại dữ liệu)
├── app/
│   └── index.html             Ứng dụng: 3 giao diện và dữ liệu nhúng sẵn (khoảng 6 MB)
├── data/
│   ├── du_lieu_ung_luong.json              Bộ dữ liệu mẫu, 14 bảng
│   └── du_lieu_ung_luong_linh_hoat.xlsx    Cùng dữ liệu dạng Excel, có từ điển cột
├── tools/                     Mã sinh và kiểm tra dữ liệu (Python)
│   ├── schema.py              Định nghĩa các bảng và cột
│   ├── gen_core.py            Tham số, doanh nghiệp, công nhân, chấm công
│   ├── gen_data.py            Sinh toàn bộ dữ liệu, ghi ra data/du_lieu_ung_luong.json
│   ├── verify.py              Kiểm tra tính nhất quán của dữ liệu
│   ├── export_xlsx.py         Xuất dữ liệu sang Excel
│   └── nhung_du_lieu_vao_app.py   Nhúng lại dữ liệu mới vào app/index.html
└── docs/
    ├── cau-truc-du-lieu.md    Sơ đồ quan hệ và mô tả từng bảng, từng cột
    └── ban-giao-thiet-ke.md   Bối cảnh, mô hình và thiết kế ban đầu của đồ án
```

## Ba giao diện

Cả ba nằm trong cùng một trang `app/index.html`. Mở trang là thấy màn hình đăng nhập của công nhân; từ đó có đường dẫn sang hai giao diện còn lại.

### A. Giao diện công nhân (ưu tiên điện thoại)

Đăng nhập bằng số điện thoại và mã PIN, gồm 7 màn hình:

- **Tổng quan:** lương đã kiếm đến hôm nay, hạn mức còn lại, số đã ứng chờ khấu trừ, số ngày đến kỳ lương.
- **Chọn số tiền:** thanh trượt từ 500.000 đ đến hạn mức (bước 100.000 đ), hiện phí, số tiền bị khấu trừ và chi phí quy đổi theo năm, có cảnh báo nếu vượt ngưỡng tham chiếu.
- **Xác nhận:** phải tích đồng ý để doanh nghiệp khấu trừ thì mới bấm xác nhận được.
- **Hoàn tất:** hiện mã giao dịch.
- **Lịch sử:** các khoản ứng và trạng thái; có nút mô phỏng "đến kỳ lương" để xem khoản ứng được khấu trừ.
- **Cá nhân:** thông tin công việc, chính sách đang áp dụng, đăng xuất.
- **Đăng nhập.**

### B. Giao diện quản lý công ty (ưu tiên máy tính)

Dành cho doanh nghiệp đối tác, có thanh bên 7 mục:

- **Tổng quan kỳ lương:** nhân viên đã đăng ký, giải ngân, số chờ khấu trừ, phí dịch vụ; bảng khoản ứng gần đây; đối soát kỳ lương; chính sách.
- **Nhân viên:** danh sách có tìm kiếm và lọc theo bộ phận.
- **Khoản ứng:** mọi khoản ứng, lọc theo kỳ và trạng thái, có hàng tổng.
- **Chấm công và lương:** bảng chấm công, bấm một người để xem lịch tháng 11.
- **Đối soát kỳ lương:** từng kỳ đã hoàn tiền đủ và đúng hạn chưa, các khoản còn thiếu.
- **Chính sách** (chỉ xem) và **Cài đặt** (thông tin công ty, đồng bộ chấm công, tài khoản quản lý).
- **Xuất file đối soát** (Excel) và **Tải lên bảng chấm công** (Excel hoặc CSV, có kiểm tra từng dòng).

### C. Giao diện vận hành nền tảng (ưu tiên máy tính)

Dành cho đội vận hành nội bộ, thanh bên tối 8 mục:

- **Tổng quan:** số nhân viên đăng ký, giải ngân, dư nợ chờ thu hồi, chi phí quy đổi bình quân kèm cờ vượt ngưỡng; bảng doanh nghiệp; lợi nhuận theo ba kịch bản; cảnh báo đang mở.
- **Doanh nghiệp đối tác:** chi tiết từng doanh nghiệp, có thể tạm dừng giải ngân riêng cho doanh nghiệp đó.
- **Khoản ứng và rủi ro:** kết quả xét duyệt, phân bố số tiền và chi phí quy đổi, rủi ro theo thâm niên.
- **Thu hồi và nợ xấu:** các khoản quá hạn, ghi nhận thu hồi một phần hoặc toàn bộ.
- **Đối soát ngân hàng/ví:** so lệnh giải ngân theo hệ thống với sao kê của đối tác, theo ngày.
- **Cấu hình sản phẩm:** xem và sửa các tham số; thay đổi áp dụng cho các khoản ứng mới ở cả giao diện A và B.
- **Cảnh báo:** nhận xử lý, đánh dấu đã xử lý, mở lại.
- **Nhật ký hệ thống.**
- Nút **Xuất báo cáo** (Excel) và **Tạm dừng giải ngân** toàn nền tảng.

## Cách chạy trên máy

Hướng dẫn dưới đây dùng Windows; macOS và Linux làm tương tự (dùng `python3` thay cho `py`).

### Cách 1: mở trực tiếp bằng trình duyệt (đơn giản nhất)

1. Tải kho về (nút **Code** → **Download ZIP** trên GitHub) và giải nén.
2. Mở thư mục `app`, nhấp đúp `index.html` (hoặc kéo thả file vào cửa sổ Chrome, Edge hoặc Firefox).
3. Dùng một [tài khoản demo](#tài-khoản-demo) bên dưới để đăng nhập.

Ứng dụng cần Internet ở hai chỗ nhỏ, và vẫn chạy được nếu thiếu:

- Phông chữ Inter (Google Fonts): thiếu thì tự dùng phông của hệ thống.
- Thư viện đọc và ghi Excel SheetJS (tải từ cdnjs): thiếu thì chỉ các nút xuất và tải lên Excel báo lỗi, mọi phần khác vẫn chạy.

### Cách 2: chạy bằng máy chủ cục bộ (nếu trình duyệt chặn khi mở file trực tiếp)

Cần cài [Python 3](https://www.python.org/downloads/). Mở Command Prompt hoặc PowerShell tại thư mục gốc của kho:

```
cd app
py -m http.server 8000
```

Rồi mở `http://localhost:8000` trên trình duyệt. Dừng bằng cách nhấn `Ctrl + C` trong cửa sổ lệnh.

### Sinh lại dữ liệu (không bắt buộc)

Chỉ cần khi bạn muốn đổi tham số hoặc cách sinh dữ liệu. Cần Python 3.10 trở lên (đã chạy thử với 3.12):

```
py -m pip install -r requirements.txt
py tools\gen_data.py
py tools\verify.py
py tools\export_xlsx.py
py tools\nhung_du_lieu_vao_app.py
```

- `gen_data.py` ghi `data/du_lieu_ung_luong.json`. Hạt giống ngẫu nhiên là 2026 nên chạy lại ra đúng bộ dữ liệu có sẵn (khi dùng Python 3.12; phiên bản khác có thể lệch nhẹ).
- `verify.py` kiểm tra khóa ngoại, công thức và số dư; cuối kết quả phải ghi `LỖI: 0`.
- `export_xlsx.py` ghi lại file Excel. Các công thức trong sheet `Tong_hop_doi_chieu` sẽ tự tính khi bạn mở bằng Excel.
- `nhung_du_lieu_vao_app.py` đưa dữ liệu mới vào `app/index.html` để ứng dụng dùng bộ dữ liệu đó.

## Tài khoản demo

Tất cả đều là tài khoản giả lập. **Mã PIN và mật khẩu nhập bất kỳ** (PIN 4 đến 6 chữ số; mật khẩu từ 4 ký tự); bản demo không kiểm tra.

### Giao diện A: công nhân

| Số điện thoại | Mã NV | Doanh nghiệp | Tình huống |
|---|---|---|---|
| `0900000003` | CN0003 | DN05 | Nhân vật mẫu: lương 8.600.000 đ, 20/26 ngày công, hạn mức 3.000.000 đ, chưa ứng kỳ này |
| `0900000002` | CN0002 | DN03 | Đã ứng, vẫn còn hạn mức |
| `0900000144` | CN0144 | DN03 | Đã ứng hết hạn mức (nút "Ứng lương ngay" bị khóa) |
| `0900000005` | CN0005 | DN03 | Chưa đủ 3 tháng thâm niên (nút bị khóa) |

Ngoài ra, số điện thoại nào từ `0900000001` đến `0900003000` cũng đăng nhập được (các công nhân đang làm).

### Giao diện B: quản lý công ty

Dùng tài khoản dạng `QL-DNxx-01` (xx từ 01 đến 08), riêng DN05 còn có `QL-DN05-02`.

| Tài khoản | Doanh nghiệp | Tình huống |
|---|---|---|
| `QL-DN05-01` | DN05 | Giày da, 840 công nhân đăng ký trên 1.200 nhân sự |
| `QL-DN03-01` | DN03 | Điện tử; kỳ 2026-10 hoàn tiền trễ 2 ngày |
| `QL-DN08-01` | DN08 | Cơ khí; doanh nghiệp mới ký hợp tác ngày 13/10 |

### Giao diện C: vận hành nền tảng

`VH-01`, `VH-02`, `VH-03`, `VH-04`.

Đường vào: ở màn hình đăng nhập công nhân bấm "Bạn là quản lý công ty?"; ở màn hình đăng nhập quản lý bấm "Bạn là đội vận hành nền tảng?". Hoặc thêm vào cuối địa chỉ: `#dang-nhap-ql` (B), `#dang-nhap-vh` (C).

## Thử nhanh để thấy ba giao diện nối với nhau

1. Đăng nhập công nhân `0900000003`, ứng 1.500.000 đ. Màn hình hiện phí 30.000 đ và số bị khấu trừ 1.530.000 đ.
2. Đăng nhập quản lý `QL-DN05-01`: chỉ số "Giải ngân tháng này" đã tăng thêm khoản đó; vào "Khoản ứng" sẽ thấy khoản ở đầu bảng.
3. Đăng nhập vận hành `VH-01`, vào "Cấu hình sản phẩm", đổi "Tỷ lệ phí" xuống 1% rồi lưu. Quay lại công nhân, khoản ứng tiếp theo tính phí 1%.
4. Ở `VH-01`, vào "Doanh nghiệp đối tác", chọn DN05 rồi "Tạm dừng giải ngân". Công nhân DN05 sẽ thấy nút ứng bị khóa; công nhân doanh nghiệp khác vẫn ứng được.
5. Ở "Thu hồi và nợ xấu", ghi nhận thu một khoản quá hạn: số "Còn phải thu" ở trang Đối soát của quản lý tương ứng giảm đi.

## Bộ dữ liệu mẫu

- 8 doanh nghiệp, 3.000 công nhân đang làm (cộng 32 người đã nghỉ việc đột xuất), 4.243 yêu cầu ứng trong ba kỳ lương (tháng 9, 10, 11/2026).
- Ngày dữ liệu là 27/11/2026; kỳ lương hiện tại là 2026-11 (trả lương 05/12/2026).
- Tham số lấy từ mô hình Excel ban đầu của đồ án (xem `docs/ban-giao-thiet-ke.md`): hạn mức 50% lương đã kiếm, trần 3.000.000 đ, thâm niên tối thiểu 3 tháng, phí 2% (tối thiểu 15.000 đ).
- Dữ liệu có một số tình huống gài sẵn để minh họa: công nhân nghỉ việc đột xuất, doanh nghiệp hoàn tiền chậm, cảnh báo lãi suất vượt ngưỡng, ba tài khoản dùng chung một thiết bị.
- Cấu trúc đầy đủ từng bảng và từng cột: [`docs/cau-truc-du-lieu.md`](docs/cau-truc-du-lieu.md).

## Trạng thái demo được lưu ở đâu

Ứng dụng không có máy chủ. Mọi thay đổi bạn làm khi dùng thử (khoản ứng mới, cấu hình, thu hồi, xử lý cảnh báo, tải lên chấm công, tạm dừng giải ngân) được lưu trong `localStorage` của **trình duyệt bạn đang dùng**:

- Chỉ tồn tại trên máy và trình duyệt đó; không đồng bộ giữa người dùng hay thiết bị.
- Nút **Đặt lại dữ liệu demo** ở cuối trang chủ giao diện công nhân xóa các khoản ứng mới, phần mô phỏng đến kỳ lương và các ghi nhận thu hồi. Cấu hình có nút "Khôi phục mặc định", chấm công có nút "Hoàn tác các lần tải lên".
- Muốn xóa sạch mọi thứ: xóa dữ liệu trang web trong cài đặt trình duyệt, hoặc mở bằng cửa sổ ẩn danh.

## Kiểm thử và hạn chế đã biết

**Đã kiểm thử:** một bộ 40 kiểm tra tự động chạy trên Chromium (máy tính và khổ điện thoại 390 px): đăng nhập, luồng ứng lương, cả 24 màn hình và trang của ba giao diện, các thay đổi qua lại giữa giao diện, tải file về và tải lên bằng một thư viện Excel giả lập. Không có lỗi JavaScript. Bộ dữ liệu cũng được kiểm tra khóa ngoại và công thức bằng `tools/verify.py`.

**Chưa kiểm thử, cần lưu ý:**

- Việc đọc và ghi file Excel thật bằng SheetJS chưa được thử đầy đủ; hãy thử thủ công các nút xuất file và tải lên.
- Chưa thử trên Safari và Firefox, chưa rà soát kỹ chế độ nền tối.
- Ứng dụng chưa được người dùng thật kiểm tra về khả năng sử dụng.

**Hạn chế của mô hình và demo:**

- Dữ liệu là mẫu; số liệu tổng hợp khác nhẹ so với mô hình Excel ban đầu (ví dụ chi phí quy đổi bình quân khoảng 44,6%/năm thay vì 40,9%) vì dữ liệu được sinh lại ở quy mô 3.000 công nhân.
- Số ngày ứng tính theo công thức của mô hình (khoảng 12 ngày với 20 ngày công) khác khoảng cách thật từ hôm nay đến kỳ lương (8 ngày). Nếu tính theo 8 ngày thì chi phí quy đổi theo năm sẽ cao hơn nhiều.
- Mỗi công nhân có tối đa một yêu cầu mỗi kỳ trong dữ liệu gốc; giao diện công nhân cho ứng nhiều lần miễn còn hạn mức.
- Đổi tham số chỉ áp dụng cho khoản ứng mới. Phân loại "nợ xấu" và "đang thu hồi" của các khoản cũ được ghi sẵn lúc sinh dữ liệu, không đổi theo cấu hình.
- Lương đã kiếm trong dữ liệu chấm công được tính sẵn theo 26 ngày công; đổi "Ngày công chuẩn" chỉ ảnh hưởng số ngày ứng.
- Sao kê của ngân hàng và ví đối tác là dữ liệu giả lập đi kèm. Không có xác thực thật, eKYC thật hay kết nối thanh toán thật.
- Một số vấn đề pháp lý (phí ứng lương là tạm ứng lương hay cho vay, trần lãi suất, bảo vệ dữ liệu cá nhân) chưa được tra cứu; xem mục 8 của `docs/ban-giao-thiet-ke.md`.

## Xem trực tuyến bằng GitHub Pages

Sau khi đưa kho lên GitHub và bật GitHub Pages (xem hướng dẫn kèm theo), trang demo chạy tại:

```
https://TEN-TAI-KHOAN.github.io/TEN-KHO/app/
```

Thay `TEN-TAI-KHOAN` và `TEN-KHO` bằng tên tài khoản GitHub và tên kho của bạn.

## Giấy phép

Kho này chưa kèm giấy phép. Nếu muốn cho người khác sử dụng lại, hãy thêm file `LICENSE` (xem [choosealicense.com](https://choosealicense.com/)).
