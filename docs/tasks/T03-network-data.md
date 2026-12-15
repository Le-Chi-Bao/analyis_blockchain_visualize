# T03 — Thu thập dữ liệu BTC/ETH

## Mục tiêu

Lấy dữ liệu ngày BTC/ETH và ghi độ phủ thực tế trong kỳ 2021–2025.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T02, từ điển, hướng dẫn tái tạo,
[stage 02](../stages/02-data-collection.md), [API](../api-access.md).
Phụ thuộc: T02 hoàn thành, kế thừa định nghĩa T01.

## Checklist

- [x] Kiểm tra CSV Coin Metrics công khai trước, chưa cần khóa.
- [x] Xác minh TxCnt, giá trị chuyển, giá/vốn hóa nếu có; ghi cột và kỳ thiếu.
- [x] Lưu nguyên bản theo nguồn/timestamp UTC trong `data/raw/`, không ghi đè.
- [x] Tạo `src/collect.py --source network`, có timeout/retry hữu hạn và lỗi rõ ràng.
- [x] Khởi tạo/bổ sung danh mục nguồn và báo cáo độ phủ theo stage 02.

## Đầu ra

Tệp mạng gốc, `src/collect.py`, phần mạng trong `data/processed/source-registry.csv`
và `reports/data-coverage.md`. T04–T06 bổ sung các file chung, không thay phần đã có.

## Kiểm tra

Đọc file đã lưu, kiểm tra cột, ngày đầu/cuối và ngày có dữ liệu của từng chỉ tiêu.
Không trả thành công với dữ liệu rỗng. Chưa làm sạch, tổng hợp hoặc vẽ.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T03/stage 02; T04 tiếp theo mặc định.
Thiếu do nguồn không cung cấp cần bằng chứng; lỗi truy cập chưa xử lý là chờ đầu vào,
không phải hoàn thành. Có thể chuyển T04 độc lập đủ phụ thuộc.

