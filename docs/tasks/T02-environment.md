# T02 — Python và cấu hình môi trường

## Mục tiêu

Chuẩn bị môi trường tái tạo và nạp cấu hình tùy chọn; chưa tải dữ liệu.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), brief/từ điển và bàn giao T01,
[stage 05](../stages/05-tooling.md), [API](../api-access.md).
Phụ thuộc: T01 hoàn thành.

## Checklist

- [x] Kiểm tra Python, tạo `.venv`, cài thư viện stage 05 và `python-dotenv`.
- [x] Ghi phiên bản đã chạy thành công vào `requirements.txt`; giữ quy tắc ignore hiện có.
- [x] Tạo `src/config.py`: nạp `.env` tại gốc với `override=False`; giá trị rỗng là chưa có.
- [x] Không tạo/ghi đè `.env` thật, không in khóa hoặc tự gọi endpoint trả phí.
- [x] Viết lệnh PowerShell dùng interpreter `.venv`; phân biệt mã hiện có và mã chưa tạo.

## Đầu ra

`requirements.txt`, `src/config.py`, `reports/reproduction.md`, môi trường cục bộ;
chỉ cập nhật cấu hình mẫu/ignore khi cần, không đưa bí mật vào repo.

## Kiểm tra

Import thư viện, thử font tiếng Việt. Dùng giá trị giả trong môi trường kiểm tra tách biệt
để kiểm tra ưu tiên biến môi trường, thiếu `.env`, giá trị rỗng; không chạm `.env` thật.

## Điểm dừng và bàn giao

Đạt tiêu chí stage 05 thì ghi [log](../handoffs/README.md), cập nhật T02/stage 05, chỉ định T03.
Không tạo script rỗng hoặc báo đã chạy pipeline chưa tồn tại.

