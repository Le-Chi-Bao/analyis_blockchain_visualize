# Stage 05 — Chọn công cụ và chuẩn bị môi trường

## Mục tiêu

Thiết lập cách chạy Python tái tạo được kết quả. Stage này được làm sớm dù mang số 05.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

Phạm vi Python và sản phẩm trong hướng dẫn gốc; kiểm tra môi trường thực tế trước khi cài đặt.

## Công việc

- Dùng môi trường ảo `.venv` của dự án, không thay đổi gói của Python hệ thống.
- Thư viện chính: pandas, NumPy, requests, Matplotlib, Seaborn, Jupyter,
  nbformat và nbconvert; chỉ thêm thư viện khi có nhu cầu thực tế.
- Ghi phiên bản Python đã kiểm tra và cố định phiên bản gói đã chạy thành công
  trong `requirements.txt`; không tự ghi phiên bản chưa xác minh.
- Tổ chức mã theo `src/collect.py`, `clean.py`, `prepare.py`, `visualize.py`.
  Mỗi stage tạo mã của mình, không dựng script rỗng để báo đã hoàn thành pipeline.
- Các script hỗ trợ chạy từ repo bằng `python src/<script>.py`, giải quyết đường dẫn
  theo vị trí repo và có thông báo lỗi rõ khi thiếu đầu vào.
- Notebook `notebooks/blockchain-analysis.ipynb` được tạo ở 07, sử dụng dữ liệu đã lưu
  và logic từ `src/`; tách tải mạng khỏi bước tái tạo biểu đồ từ dữ liệu cục bộ.
- Tạo `.gitignore` cho `.venv/`, cache Python, checkpoint Jupyter, `.env` và bí mật.
  Dữ liệu gốc lớn tuân theo giới hạn repo và điều kiện nguồn, phải có hướng dẫn tải lại.
- Ghi lệnh PowerShell tạo/kích hoạt môi trường, cài gói, chạy từng stage,
  mở notebook và thực thi notebook. Không yêu cầu đổi ExecutionPolicy toàn máy;
  có thể gọi trực tiếp `.venv/Scripts/python.exe`.
- Kiểm tra font hỗ trợ tiếng Việt và lưu hình PNG rõ chữ.
- Không xây API, web app, dashboard hoặc workbook Excel ngoài phạm vi đã chốt.
  Mở rộng được người dùng giao ở [T13](../tasks/T13-dashboard-docker.md): dashboard Gradio,
  bộ phụ thuộc UI riêng và image Docker đọc dữ liệu qua volume; không thay môi trường nghiên cứu.

## Đầu ra

- `requirements.txt`, `.gitignore`.
- `reports/reproduction.md`: hướng dẫn cài đặt, phiên bản đã kiểm tra, thứ tự chạy
  01 → 05 → 02 → 03 → 04 → 06 → 07 và phân biệt bước thủ công/tự động.
- Môi trường cục bộ hoạt động; không commit môi trường ảo.

## Điều kiện hoàn thành

- Interpreter của môi trường ảo nhập được các thư viện đã chọn.
- Ghi phiên bản thực tế; thử tạo hình có tiếng Việt trong thư mục tạm và kiểm tra font.
- Hướng dẫn phân biệt lệnh hiện có với lệnh chỉ chạy được khi stage sau đã tạo mã.
- Không ghi đã chạy pipeline hoặc notebook khi các file đó chưa tồn tại.

## Bàn giao

Cập nhật dòng 05 và chỉ dẫn lệnh interpreter cho các agent khác.
Ghi vấn đề cài gói, font hoặc truy cập mạng còn ảnh hưởng tới triển khai.
