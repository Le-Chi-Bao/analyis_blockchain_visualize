# T09 — Bảng tổng hợp và công thức

## Mục tiêu

Chuẩn bị đầu vào biểu đồ có kiểm tra độ phủ và đối soát.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T08/T07, dữ liệu sạch, từ điển,
thiết kế và [stage 06](../stages/06-data-preparation.md).
Phụ thuộc: T08 hoàn thành.

## Checklist

- [x] Tạo `src/prepare.py` và bảng tháng/năm theo stage 06.
- [x] Tổng số giao dịch/giá trị chuyển có observed_days, expected_days, is_complete.
- [x] TVL/vốn hóa lấy đúng ngày cuối kỳ; thiếu giữ thiếu.
- [x] Tăng trưởng chỉ qua kỳ liền nhau đầy đủ, cùng định nghĩa, mẫu số dương.
- [x] Cơ cấu dự án/khảo sát giữ đúng mẫu và nguồn, không cộng trùng.

## Đầu ra

`src/prepare.py`, CSV tổng hợp theo stage 06, `reports/preparation-checks.md`.

## Kiểm tra

Đối soát tổng độc lập; kiểm tra ngày thiếu, toàn kỳ thiếu, 0 thật, năm nhuận,
thiếu cuối kỳ, mẫu số 0 và dự án đa mạng. Tách mẫu kiểm tra khỏi dữ liệu nghiên cứu.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T09/stage 06; chuyển T10.
Không vẽ nếu đối soát sai; lỗi chưa giải quyết ghi `Cần sửa` với vị trí cụ thể.
