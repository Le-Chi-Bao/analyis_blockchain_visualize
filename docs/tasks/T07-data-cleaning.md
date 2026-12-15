# T07 — Làm sạch và kiểm tra độ phủ

## Mục tiêu

Tạo dữ liệu sạch có thể truy về nguồn, giữ nguyên bản gốc.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T03–T06, dữ liệu gốc, danh mục nguồn,
từ điển, độ phủ và [stage 03](../stages/03-data-cleaning.md).
Phụ thuộc: T03–T06 hoàn thành; chỉ đọc log cũ hơn khi có vấn đề chưa rõ.

## Checklist

- [x] Tạo `src/clean.py`; chuẩn hóa ngày UTC, kiểu số, tên mạng và đơn vị.
- [x] Phân biệt thiếu/0; xử lý trùng khóa, xung đột và bất thường có chứng cứ.
- [x] Giữ nhãn gốc/chuẩn hóa; không nhân dự án đa mạng thành nhiều dự án tổng.
- [x] Giữ nguồn và phương pháp khảo sát; USD xấp xỉ có cả hai nguồn đầu vào.
- [x] Ghi nhật ký trước/sau và cập nhật độ phủ thực tế.

## Đầu ra

`src/clean.py`, `reports/cleaning-log.md`, cập nhật `reports/data-coverage.md`;
CSV sạch đúng hợp đồng stage 03. Chỉ tạo danh mục cấp dự án khi có dữ liệu cấp dự án.

## Kiểm tra

Đối chiếu đầu/giữa/cuối mỗi chuỗi; source_id tồn tại; trùng khóa được giải thích.
Bảng thiếu giữ định dạng hợp lệ và lý do, không tạo số giả.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T07/stage 03; chuyển T08.
Chưa tạo bảng tổng hợp hoặc vẽ hình.

