# T12 — Kiểm tra tái tạo và bàn giao cuối

## Mục tiêu

Xác nhận bài làm tái tạo được và mọi kết luận phù hợp bằng chứng.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T11 và kiểm tra còn mở được dẫn,
reproduction, notebook/báo cáo, nguồn và bảng tổng hợp,
[stage 07](../stages/07-visualization-report.md).
Phụ thuộc: T11 hoàn thành.

## Checklist

- [x] Chạy clean → prepare → visualize và notebook kernel mới từ dữ liệu gốc đã lưu.
- [x] Không tải lại hoặc ghi đè bản gốc; giữ bản đối chiếu đầu ra trước chạy.
- [x] So sánh kết quả tính lại với bảng/hình/báo cáo, kiểm tra nguồn và liên kết.
- [x] Kiểm tra đủ nội dung, giới hạn và vấn đề API còn ảnh hưởng.
- [x] Xem hình thay đổi; không cần lặp kiểm tra hình không đổi đã có bằng chứng.
- [x] Ghi `reports/final-validation.md`: lệnh, kết quả, sửa chữa và hạn chế.

## Đầu ra

Báo cáo kiểm tra cuối và đầu ra đã xác minh. Chỉ sửa lỗi thuộc phạm vi;
đánh dấu nhiệm vụ liên quan `Cần sửa` nếu đầu ra trước có vấn đề.

## Kiểm tra

Không còn lỗi chạy/sai lệch chưa giải thích; số liệu truy được nguồn.
Thiếu dữ liệu đã xác minh là giới hạn; lỗi quyền hoặc kiểm tra chưa chạy không chứng nhận hoàn thành.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T12 và stage 07 theo kết quả thật.
Chỉ khi tất cả nhiệm vụ đạt tiêu chí mới ghi không còn nhiệm vụ; nếu chưa đạt,
mục tiếp tục dẫn nhiệm vụ cần sửa và hành động chính xác.
