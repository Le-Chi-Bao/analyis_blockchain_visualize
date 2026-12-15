# T05 — Dự án và lĩnh vực ứng dụng

## Mục tiêu

Thu thập thống kê có nguồn để phân tích quy mô/cơ cấu dự án và xu hướng nếu phù hợp.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), brief/từ điển, bàn giao T01/T02, nguồn đã có,
[stage 02](../stages/02-data-collection.md). Phụ thuộc: T01, T02 hoàn thành.

## Checklist

- [x] Tìm báo cáo DappRadar/danh mục công khai và điều kiện sử dụng.
- [x] Tách tổng theo dõi, mới ghi nhận, năm ra mắt và số đang hoạt động.
- [x] Trích kỳ, định nghĩa, lĩnh vực và trang/mục bằng chứng.
- [x] Chỉ nối các năm có phạm vi/định nghĩa tương thích; ghi thay đổi phân loại.
- [x] Giữ mã dự án đa mạng nếu có dữ liệu cấp dòng; không giả lập dự án từ số tổng.
- [x] Bổ sung danh mục nguồn/độ phủ; chỉ tạo mã thu thập nếu thực sự tự động hóa được.

## Đầu ra

Báo cáo/bảng trích nguyên trạng trong `data/raw/`, phần dự án trong danh mục nguồn
và báo cáo độ phủ; mã lấy dữ liệu nếu có.

## Kiểm tra

Đối chiếu từng giá trị trích với nguồn; ghi mẫu số tỷ trọng và kỳ thiếu.
Không dùng danh mục hiện tại suy ngược năm cũ hoặc đếm token thành dự án.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T05/stage 02; T06 tiếp theo mặc định.
Nếu không có chuỗi đầy đủ, bàn giao các kỳ xác minh được và giới hạn, không tạo số giả.

