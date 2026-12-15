# T04 — Thu thập TVL bốn nền tảng

## Mục tiêu

Lấy TVL Ethereum, BNB Smart Chain, Solana và Polygon PoS trong kỳ 2021–2025.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T02 và T03 nếu có, từ điển,
[stage 02](../stages/02-data-collection.md), [API](../api-access.md).
Phụ thuộc: T02 hoàn thành; không bắt buộc T03 xong.

## Checklist

- [x] Xác minh slug mạng và endpoint trong tài liệu chính thức hiện hành.
- [x] Không khóa dùng host miễn phí; có khóa dùng Pro/header theo hướng dẫn API.
- [x] Giữ cấu hình TVL nhất quán; ghi phạm vi loại trừ và độ phủ.
- [x] Lưu nguyên bản có timestamp; bổ sung `src/collect.py --source tvl`.
- [x] Bổ sung danh mục nguồn/độ phủ, bảo toàn các phần đã có.

## Đầu ra

TVL gốc tại `data/raw/`, phần TVL trong mã thu thập, danh mục nguồn và báo cáo độ phủ.
Nếu T03 chưa tạo file chung thì khởi tạo đúng hợp đồng stage 02; không nhân đôi nguồn.

## Kiểm tra

Đọc file mỗi mạng, kiểm tra schema, ngày, đơn vị và ngày 31/12/2025.
Không dùng TVL hiện tại thay lịch sử; chưa tổng hợp trong phiên này.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T04/stage 02; T05 tiếp theo mặc định.
Khóa bị từ chối phải ghi lỗi đã che bí mật và yêu cầu cụ thể, không báo thành công.

