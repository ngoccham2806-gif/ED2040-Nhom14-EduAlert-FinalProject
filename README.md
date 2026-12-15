# EduAlert – Hệ thống cảnh báo sớm nguy cơ học tập

EduAlert là ứng dụng web được xây dựng bằng Flask, hỗ trợ giảng viên phụ trách từng môn học theo dõi và phát hiện sớm nguy cơ học tập của sinh viên dựa trên tình hình chuyên cần và điểm thi giữa kỳ. Hệ thống cho phép tải dữ liệu Excel, tự động nhận diện cấu trúc dữ liệu, kiểm tra tính hợp lệ, phân loại nguy cơ học tập, xem báo cáo, xuất danh sách và gửi email cảnh báo cho sinh viên.

> EduAlert là công cụ hỗ trợ dự báo và theo dõi. **Nguy cơ cấm thi hoặc nguy cơ học lại không đồng nghĩa với kết luận cấm thi/học lại chính thức**. Quyết định chính thức phải dựa trên quy chế của cơ sở đào tạo, dữ liệu xác minh đầy đủ và thẩm quyền của bộ phận phụ trách.

## 1. Giới thiệu chương trình và bài toán cần giải quyết

Trong quá trình học tập, sinh viên có thể gặp khó khăn về chuyên cần hoặc kết quả học tập. Việc theo dõi thủ công trên nhiều bảng Excel, đánh giá từng sinh viên và liên hệ kịp thời có thể tốn thời gian và dễ bỏ sót những trường hợp cần hỗ trợ.

EduAlert giải quyết bài toán bằng cách:

- Tập trung dữ liệu chuyên cần và điểm thi giữa kỳ theo từng học phần.
- Tự động nhận diện hàng tiêu đề và các cột dữ liệu trong file Excel.
- Áp dụng các ngưỡng phân loại nguy cơ rõ ràng, có thể đối chiếu.
- Hiển thị lý do cảnh báo và gợi ý hỗ trợ cho từng sinh viên.
- Lưu các lần tải dữ liệu và lịch sử gửi email theo tài khoản giảng viên.
- Hỗ trợ gửi email hàng loạt sau khi giảng viên xem trước và xác nhận.

## 2. Mục tiêu và đối tượng sử dụng

### Mục tiêu

- Hỗ trợ giảng viên phát hiện sớm sinh viên cần trao đổi hoặc hỗ trợ.
- Cung cấp cái nhìn tổng hợp về tình hình học tập theo từng học phần.
- Giảm công sức tổng hợp và tìm kiếm dữ liệu trong Excel.
- Lưu lại lịch sử dữ liệu và lịch sử gửi email để thuận tiện kiểm tra.
- Hỗ trợ giảng viên chủ động theo dõi kết quả học tập và đưa ra biện pháp hỗ trợ phù hợp.

### Đối tượng sử dụng

- **Đối tượng sử dụng chính:** Giảng viên phụ trách từng môn học.
- **Đối tượng nhận thông tin:** Sinh viên có nguy cơ học tập cần được giảng viên trao đổi và hỗ trợ.

Ứng dụng hiện phân quyền ở mức tài khoản giảng viên được cấu hình trong môi trường chạy chương trình. Chưa có cơ chế quản trị hệ thống hoàn chỉnh, phân vai trò hành chính hoặc đăng ký tài khoản tự động.

## 3. Các chức năng chính

### Đăng nhập dành cho giảng viên

- Đăng nhập bằng email và mật khẩu được cấu hình qua biến môi trường.
- Hỗ trợ một tài khoản hoặc một danh sách tài khoản giảng viên.
- Đăng xuất có cơ chế kiểm tra CSRF.
- Dữ liệu tải lên và lịch sử email được truy vấn theo tài khoản đang đăng nhập.
- Mỗi phiên có chuỗi CSRF riêng và kiểm tra đăng nhập đối với các trang quản trị.

### Tải dữ liệu sinh viên bằng Excel

- Hỗ trợ tải dữ liệu từ các định dạng file được hệ thống hỗ trợ.
- Tự động nhận diện hàng tiêu đề và các cột dữ liệu dựa trên tên cột và bí danh đã được thiết lập.
- Đọc dữ liệu từ các sheet trong file.
- Kiểm tra các trường thông tin bắt buộc.
- Hiển thị lỗi theo dòng khi dữ liệu không hợp lệ.
- Lưu lần tải hợp lệ vào SQLite.

Các trường dữ liệu chính:

1. Mã sinh viên.
2. Họ và tên.
3. Email sinh viên.
4. Tên học phần.
5. Số lần vắng học.
6. Điểm thi giữa kỳ.

Mỗi mã sinh viên không được trùng trong cùng một sheet. Số lần vắng phải là số nguyên không âm. Điểm giữa kỳ phải nằm trong khoảng từ 0 đến 10.

### Phân tích chuyên cần và điểm thi giữa kỳ

Ứng dụng phân loại nguy cơ dựa trên hai tiêu chí chính:

| Tiêu chí | Điều kiện | Kết quả cảnh báo |
|---|---|---|
| Chuyên cần | Số lần vắng từ 3 buổi trở lên | Nguy cơ cấm thi |
| Chuyên cần | Tỷ lệ vắng đạt từ 20% tổng số buổi học trở lên | Nguy cơ cấm thi |
| Điểm giữa kỳ | Điểm dưới 3,0/10 | Nguy cơ học lại |
| Kết hợp hai tiêu chí | Đồng thời thỏa mãn điều kiện nguy cơ cấm thi và nguy cơ học lại | Nguy cơ kép |

Sau khi kiểm tra hai tiêu chí, chương trình phân loại sinh viên thành các nhóm:

- **An toàn:** Không thuộc các trường hợp có nguy cơ theo quy tắc của hệ thống.
- **Nguy cơ cấm thi:** Đạt ngưỡng cảnh báo về chuyên cần.
- **Nguy cơ học lại:** Có điểm thi giữa kỳ dưới 3,0/10.
- **Nguy cơ kép:** Đồng thời có nguy cơ cấm thi và nguy cơ học lại.

Các mức trên là quy tắc cảnh báo sớm của hệ thống, không phải kết quả xét cấm thi hoặc học lại chính thức của nhà trường.

### Phát hiện sinh viên cần quan tâm

- Trang Phân tích sinh viên hiển thị kết quả phân tích.
- Trang Danh sách cảnh báo chỉ hiển thị sinh viên không thuộc nhóm An toàn.
- Có thể lọc theo mức cảnh báo, học phần, lần tải, mã sinh viên hoặc họ tên.
- Có trang chi tiết cho từng sinh viên.
- Có thể xuất danh sách cảnh báo hiện tại ra file Excel.

### Gửi email cảnh báo theo quy trình xác nhận

- Cấu hình SMTP trong trang Cài đặt tài khoản.
- Sử dụng địa chỉ Gmail có đuôi `@gmail.com` để gửi email.
- Xem trước người nhận, mức cảnh báo và nội dung thư.
- Loại sinh viên thuộc nhóm An toàn khỏi danh sách gửi.
- Loại các địa chỉ email không hợp lệ, bao gồm địa chỉ thuộc miền `.invalid`.
- Giảng viên nhập tên đợt cảnh báo, chủ động chọn từng người nhận và xác nhận thao tác gửi.
- Gửi email qua SMTP bằng STARTTLS.
- Ghi trạng thái gửi thành công hoặc thất bại theo từng sinh viên.

Việc tải hoặc phân tích file Excel **không tự động gửi email**. Chỉ khi giảng viên vào trang xem trước, chọn người nhận và xác nhận gửi thì chương trình mới thực hiện kết nối SMTP và ghi nhận lượt gửi.

Email được tạo phù hợp với mức cảnh báo của sinh viên. Nội dung thư nêu thông tin sinh viên, học phần, tình hình chuyên cần hoặc điểm giữa kỳ, lý do cảnh báo và khuyến nghị trao đổi, cải thiện kết quả học tập. Thư có lời kết trang trọng và không tuyên bố kết luận chính thức về việc cấm thi hoặc học lại.

### Theo dõi lịch sử gửi email

- Lưu lịch sử trong SQLite riêng.
- Ghi trạng thái `sending`, `sent` hoặc `failed`.
- Ghi số lần gửi, người gửi, người nhận, học phần, đợt cảnh báo và lý do thất bại.
- Chống gửi trùng trong cùng tài khoản giảng viên, học phần, đợt cảnh báo và mã sinh viên.
- Cho phép chủ động gửi lại bằng một ô lựa chọn riêng.
- Trang tổng quan thống kê số lượt gửi thành công và thất bại từ lịch sử.

## 4. Quy trình hoạt động của chương trình

1. Giảng viên đăng nhập bằng tài khoản đã được cấu hình.
2. Tải file Excel chứa dữ liệu sinh viên.
3. Hệ thống tự động nhận diện hàng tiêu đề và các cột dữ liệu.
4. Hệ thống kiểm tra mã sinh viên, email, số lần vắng, điểm giữa kỳ và các trường bắt buộc.
5. Dữ liệu hợp lệ được lưu vào SQLite.
6. Giảng viên chọn học phần hoặc lần tải dữ liệu để xem kết quả phân tích.
7. Giảng viên xem chi tiết sinh viên, lọc danh sách hoặc xuất dữ liệu.
8. Giảng viên cấu hình SMTP, nhập tên đợt cảnh báo và xem trước nội dung thư.
9. Giảng viên chủ động chọn người nhận và xác nhận gửi email.
10. Kết quả từng lượt gửi được ghi trong lịch sử và hiển thị trên hệ thống.

## 5. Công nghệ sử dụng

- **Python:** Ngôn ngữ lập trình chính.
- **Flask 3.x:** Xây dựng ứng dụng web.
- **Pandas và OpenPyXL:** Đọc, kiểm tra và xử lý dữ liệu Excel.
- **SQLite:** Lưu các lần tải dữ liệu và lịch sử email.
- **Jinja2:** Xây dựng và hiển thị giao diện HTML.
- **HTML, CSS và JavaScript:** Xây dựng giao diện và điều khiển tương tác.
- **SMTP với STARTTLS:** Gửi email thông qua Gmail.
- **Gunicorn và WSGI:** Hỗ trợ chạy ứng dụng Flask trên môi trường triển khai Linux.

Các thư viện và phiên bản phụ thuộc được khai báo trong `requirements.txt`.

## 6. Cấu trúc thư mục dự án

```text
ED2040-Nhom14-EduAlert-FinalProject/
.
├── web_app.py             # Ứng dụng Flask, route và xử lý nghiệp vụ
├── data_store.py          # Lưu và truy vấn dữ liệu Excel bằng SQLite
├── email_history.py       # Lưu lịch sử, chống gửi trùng và thống kê email
├── email_service.py       # Tạo nội dung email và gửi qua SMTP STARTTLS
├── requirements.txt       # Danh sách thư viện Python
├── sinh_vien.json         # Dữ liệu cũ, không bắt buộc với Flask hiện tại
├── instance/              # Cơ sở dữ liệu SQLite của website
├── templates/             # Giao diện Jinja2
├── static/
│   ├── css/style.css      # Định dạng giao diện
│   └── js/app.js          # Điều khiển giao diện phía trình duyệt
├── sample_data/           # Dữ liệu Excel mẫu
├── tests/                 # Kiểm thử tự động
└── README.md
```

`sinh_vien.json` thuộc dữ liệu hoặc luồng cũ của dự án; ứng dụng Flask hiện tại lưu dữ liệu Excel vào SQLite thay vì đọc file này. Vì vậy, file không bắt buộc để cài đặt hoặc khởi chạy Flask và không nên đưa lên GitHub nếu chứa tên, email hoặc dữ liệu cá nhân.

Khi sử dụng GitHub, chỉ nên đưa mã nguồn, tài liệu và dữ liệu thử nghiệm không chứa thông tin thật.

### Các route chính của website

- `/login`, `/logout`: Đăng nhập và đăng xuất.
- `/dashboard`: Trang tổng quan.
- `/upload`, `/upload-history`: Tải dữ liệu và xem lịch sử Excel.
- `/analysis`, `/alerts`: Phân tích và danh sách cảnh báo.
- `/export-alerts.xlsx`: Xuất danh sách cảnh báo.
- `/student/<batch_id>/<student_id>`: Chi tiết sinh viên.
- `/email-review`, `/email-send`: Xem trước và gửi email.
- `/email-history`: Lịch sử gửi email.
- `/settings`: Cấu hình SMTP cho phiên làm việc.

## 7. Hướng dẫn cài đặt trên máy tính mới

### Yêu cầu

- Python và `pip`.
- Windows PowerShell hoặc terminal tương thích.
- Trình duyệt web.
- Các thư viện được khai báo trong `requirements.txt`.

Mã nguồn không khai báo rõ một phiên bản Python bắt buộc trong `requirements.txt`. Nên sử dụng môi trường Python ổn định và thử nghiệm ứng dụng trước khi triển khai.

### Tạo môi trường ảo

Mở PowerShell tại thư mục dự án:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Nếu PowerShell không cho kích hoạt môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Nếu chính sách PowerShell chặn lệnh kích hoạt, có thể không kích hoạt môi trường và chạy trực tiếp bằng đường dẫn `.\.venv\Scripts\python.exe`.

### Cấu hình biến môi trường

Tài khoản giảng viên được cấu hình trước khi khởi động ứng dụng.

#### Một tài khoản giảng viên

```powershell
$env:EDUALERT_SECRET_KEY = "thay-bang-chuoi-ngau-nhien-dai-va-rieng"
$env:EDUALERT_TEACHER_EMAIL = "giangvien@gmail.com"
$env:EDUALERT_TEACHER_PASSWORD = "thay-bang-mat-khau-manh"
$env:EDUALERT_TEACHER_NAME = "Tên giảng viên"
```

#### Nhiều tài khoản giảng viên

```powershell
$env:EDUALERT_SECRET_KEY = "thay-bang-chuoi-ngau-nhien-dai-va-rieng"
$env:EDUALERT_TEACHER_ACCOUNTS = '{"gv1@gmail.com":{"password":"mat-khau-1","name":"Giảng viên A"},"gv2@gmail.com":{"password":"mat-khau-2","name":"Giảng viên B"}}'
```

Định dạng JSON cũng hỗ trợ ánh xạ email sang chuỗi mật khẩu:

```json
{
  "gv1@gmail.com": "mat-khau-1",
  "gv2@gmail.com": "mat-khau-2"
}
```

| Biến môi trường | Mục đích | Mặc định hoặc ghi chú |
|---|---|---|
| `EDUALERT_SECRET_KEY` | Khóa ký phiên Flask | Tạo ngẫu nhiên khi ứng dụng khởi động nếu không đặt |
| `EDUALERT_TEACHER_EMAIL` | Email tài khoản giảng viên đơn | Chuỗi rỗng nếu không đặt |
| `EDUALERT_TEACHER_PASSWORD` | Mật khẩu tài khoản đơn | Chuỗi rỗng nếu không đặt |
| `EDUALERT_TEACHER_NAME` | Tên hiển thị tài khoản đơn | Tên mặc định trong mã nguồn |
| `EDUALERT_TEACHER_ACCOUNTS` | Danh sách tài khoản dưới dạng JSON | Chuỗi rỗng nếu không đặt |
| `EDUALERT_SESSION_COOKIE_SECURE` | Bật cookie phiên an toàn trên HTTPS | `true` khi giá trị bằng `true` |
| `EDUALERT_DATA_DB` | Đường dẫn SQLite dữ liệu tải | `instance/edualert_data.sqlite3` |
| `EDUALERT_EMAIL_HISTORY_DB` | Đường dẫn SQLite lịch sử email | `instance/email_history.sqlite3` |
| `EDUALERT_HOST` | Host của server Flask khi chạy trực tiếp | `127.0.0.1` |
| `EDUALERT_PORT` | Cổng của server Flask khi chạy trực tiếp | `5000` |
| `EDUALERT_DEBUG` | Bật chế độ debug Flask | Chỉ bật khi giá trị bằng `true` |

Giá trị ví dụ trên chỉ là ký hiệu minh họa. Không đưa tài khoản, mật khẩu hoặc dữ liệu sinh viên thật vào README hoặc mã nguồn.

### Khởi chạy ứng dụng

Chạy ứng dụng trong môi trường local:

```powershell
.\.venv\Scripts\python.exe .\web_app.py
```

Sau đó truy cập:

```text
http://127.0.0.1:5000
```

Có thể đổi host và cổng:

```powershell
$env:EDUALERT_HOST = "127.0.0.1"
$env:EDUALERT_PORT = "5000"
$env:EDUALERT_DEBUG = "false"
.\.venv\Scripts\python.exe .\web_app.py
```

Chế độ debug chỉ nên dùng trong môi trường phát triển nội bộ, không bật trên máy chủ công khai.

## 8. Hướng dẫn sử dụng chương trình

1. Mở trang đăng nhập và đăng nhập bằng tài khoản giảng viên đã cấu hình.
2. Chọn **Tải dữ liệu Excel**.
3. Chọn file dữ liệu sinh viên và sheet cần đọc.
4. Hệ thống tự động nhận diện hàng tiêu đề và các trường dữ liệu.
5. Hệ thống kiểm tra tính hợp lệ của dữ liệu. Chỉ dữ liệu đáp ứng điều kiện mới được lưu.
6. Mở **Tổng quan**, **Phân tích sinh viên** hoặc **Danh sách cảnh báo** để xem kết quả.
7. Chọn học phần hoặc lần tải dữ liệu để xem dữ liệu tương ứng.
8. Tìm kiếm theo mã sinh viên hoặc họ tên và lọc theo mức cảnh báo.
9. Mở trang chi tiết sinh viên để xem lý do và gợi ý hỗ trợ.
10. Chọn **Xuất Excel** để tải danh sách cảnh báo phù hợp với bộ lọc hiện tại.
11. Chọn **Xem trước và gửi email** để lập danh sách người nhận.
12. Kiểm tra kết quả tại **Lịch sử gửi email**.

## 9. Hướng dẫn cấu hình chức năng gửi email

### Cấu hình SMTP trong trang web

Chức năng SMTP được cấu hình tại trang **Cài đặt tài khoản**.

Các thông tin cần nhập:

- Email người gửi: địa chỉ Gmail cá nhân có đuôi `@gmail.com`.
- Máy chủ SMTP.
- Cổng SMTP.
- Google App Password gồm 16 ký tự sau khi bỏ khoảng trắng.

Mã nguồn sử dụng kết nối SMTP, sau đó thực hiện `STARTTLS` bằng `ssl.create_default_context()` và đăng nhập bằng địa chỉ người gửi cùng App Password.

Cấu hình mặc định:

- Máy chủ: `smtp.gmail.com`.
- Cổng: `587`.

Google App Password là mật khẩu ứng dụng do tài khoản Google cấp, không phải mật khẩu đăng nhập thông thường. Việc tài khoản có thể tạo và sử dụng App Password phụ thuộc vào xác minh hai bước và chính sách tài khoản Google.

Gmail hoặc chính sách tổ chức cũng có thể chặn SMTP, giới hạn gửi hoặc yêu cầu điều chỉnh tài khoản. Không lưu App Password trong README, mã nguồn, SQLite hay cookie.

Cấu hình được lưu trong bộ nhớ của tiến trình và gắn với phiên người dùng. Cấu hình có thể mất khi tiến trình khởi động lại hoặc hết phiên. Giá trị này không được ghi vào SQLite hay cookie.

### Quy trình gửi email

1. Cấu hình SMTP tại trang Cài đặt tài khoản.
2. Chọn học phần hoặc lần tải dữ liệu và nhập tên đợt cảnh báo.
3. Xem trước danh sách người nhận, mức cảnh báo và nội dung thư.
4. Bỏ chọn người không cần gửi; địa chỉ miền `.invalid` đã bị vô hiệu hóa.
5. Với người đã gửi trong cùng đợt, đánh dấu ô gửi lại nếu muốn chủ động tạo lượt gửi mới.
6. Xác nhận hộp thoại gửi để bắt đầu kết nối SMTP.
7. Kiểm tra trạng thái thành công, thất bại và lý do tại lịch sử email.

Chương trình không gửi email ngay sau khi tải Excel. Việc gửi chỉ xảy ra sau bước xem trước, chọn người nhận và xác nhận gửi.

Cơ chế khóa gửi trùng dựa trên tài khoản giảng viên, mã sinh viên, học phần và đợt cảnh báo. Khi đang có một lượt gửi ở trạng thái `sending`, lượt trùng mới sẽ bị bỏ qua cho đến khi lượt đó hoàn tất.

## 10. Lưu ý về bảo mật và dữ liệu cá nhân

- Không lưu mật khẩu giảng viên trong file cấu hình Python.
- Sử dụng giá trị `EDUALERT_SECRET_KEY` dài, ngẫu nhiên và riêng cho môi trường triển khai.
- Không đưa Excel chứa dữ liệu thật, database SQLite, `.env`, mật khẩu, App Password hoặc API key vào Git.
- Giới hạn truy cập website bằng HTTPS trong môi trường triển khai thực tế.
- Chỉ bật Secure cookie trên kết nối HTTPS.
- Dữ liệu Excel và lịch sử được phân tách theo email tài khoản giảng viên.
- Ứng dụng lưu dữ liệu sinh viên trong SQLite dưới dạng bản ghi JSON trong bảng lần tải.
- App Password SMTP không lưu vào SQLite hay cookie, nhưng được lưu tạm trong bộ nhớ của tiến trình.
- Tài khoản giảng viên được lưu trong biến môi trường; cần kiểm soát quyền đọc cấu hình của máy chủ.
- Sử dụng dữ liệu và gửi email đúng mục đích quản lý giáo dục, tuân thủ quy định bảo vệ dữ liệu cá nhân của tổ chức.
- Hạn chế chia sẻ báo cáo, file Excel xuất ra và danh sách email; xóa dữ liệu khi không còn cần thiết theo chính sách lưu trữ.
- Xem kết quả EduAlert là gợi ý hỗ trợ sớm, không công khai kết luận cấm thi hoặc học lại nếu chưa có thẩm quyền xác nhận.

Thư mục `instance/` và các file SQLite cần được sao lưu và bảo vệ. Chương trình không mã hóa nội dung SQLite mặc định.

## 11. Hướng phát triển trong tương lai

Các hướng phát triển sau là đề xuất cho giai đoạn tiếp theo, không phải chức năng đã có trong phiên bản hiện tại:

- Quản lý tài khoản bằng cơ sở dữ liệu thay vì biến môi trường.
- Phân quyền giảng viên, trợ giảng và quản trị viên.
- Hỗ trợ đăng nhập đơn vị hoặc xác thực tập trung.
- Mã hóa hoặc quản lý bí mật SMTP bằng hệ thống secret manager.
- Thay SQLite bằng cơ sở dữ liệu dành cho nhiều máy chủ khi triển khai quy mô lớn.
- Đưa hàng đợi gửi email bất đồng bộ và giới hạn tốc độ gửi.
- Tích hợp API email của cơ sở khi không cho phép SMTP.
- Thêm audit log chi tiết cho thao tác đăng nhập và quản lý dữ liệu.
- Bổ sung biện pháp sao lưu, khôi phục và chính sách lưu giữ dữ liệu.
- Mở rộng các ngưỡng cảnh báo thành quy tắc cấu hình theo từng học phần hoặc quy chế.
- Bổ sung mô hình dự báo khi có đủ dữ liệu lịch sử và quy trình đánh giá mô hình.
- Phát triển dashboard phân tích xu hướng theo học kỳ.
- Hoàn thiện kiểm thử tự động cho giao diện và quy trình triển khai.

## 12. Triển khai ứng dụng trên PythonAnywhere

Phiên bản EduAlert hiện tại sử dụng Flask và được triển khai trên nền tảng **PythonAnywhere**.

Các thành phần chính trong quá trình triển khai:

- Mã nguồn ứng dụng Flask được lưu trên PythonAnywhere.
- Môi trường ảo Python được tạo riêng để cài đặt các thư viện cần thiết.
- Ứng dụng được kết nối với máy chủ web thông qua cấu hình WSGI.
- Các thư viện được cài đặt từ `requirements.txt`.
- Dữ liệu và lịch sử gửi email được lưu bằng SQLite.
- Cấu hình tài khoản giảng viên và các thông tin cần thiết được thiết lập trong môi trường chạy ứng dụng.

Trong tệp cấu hình WSGI, ứng dụng Flask được khai báo thông qua đối tượng `application`. Ví dụ:

```python
from web_app import app as application
```

Thư mục làm việc cần được trỏ đến thư mục chứa mã nguồn dự án trước khi import ứng dụng.

Khi cập nhật phiên bản mới, cần đồng bộ mã nguồn lên PythonAnywhere, bảo đảm các thư viện cần thiết đã được cài đặt và thực hiện Reload ứng dụng để áp dụng thay đổi.

Dữ liệu SQLite cần được lưu ở vị trí phù hợp, có quyền ghi và được bảo vệ để tránh mất dữ liệu khi cập nhật mã nguồn.

**Lưu ý:** Khả năng kết nối SMTP và gửi email thực tế còn phụ thuộc vào chính sách mạng, cấu hình tài khoản Google và giới hạn dịch vụ tại thời điểm triển khai. Cần kiểm tra khả năng gửi email trên môi trường thực tế trước khi sử dụng chính thức.

---

**Tên dự án:** EduAlert – Hệ thống cảnh báo sớm nguy cơ học tập  
**Nền tảng:** Flask – PythonAnywhere  
**Ngôn ngữ lập trình:** Python  
**Cơ sở dữ liệu:** SQLite  
**Chức năng chính:** Phân tích nguy cơ học tập, quản lý dữ liệu sinh viên và gửi email cảnh báo.