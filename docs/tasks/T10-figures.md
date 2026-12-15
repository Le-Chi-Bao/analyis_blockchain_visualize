# T10 — Tạo và kiểm tra biểu đồ

## Mục tiêu

Tạo bộ hình/bảng C01–C08 đọc được và khớp số liệu đã kiểm tra.

## Đầu vào cần đọc

[Trạng thái](../project-status.md), bàn giao T09/T08, bảng tổng hợp, thiết kế,
kiểm tra chuẩn bị và phần hình trong [stage 07](../stages/07-visualization-report.md).
Phụ thuộc: T09 hoàn thành.

## Checklist

- [ ] Tạo `src/visualize.py`, hình PNG mã Cxx trong `outputs/figures/`.
- [ ] Màu/font/đơn vị nhất quán; hiện nguồn, kỳ, phạm vi và giới hạn.
- [ ] Thiếu dữ liệu dùng bảng bằng chứng theo thiết kế, không hình rỗng hoặc số giả.
- [ ] Mở từng hình kiểm tra chữ Việt, nhãn, chú giải, khoảng thiếu và độ phân giải.
- [ ] Ghi `reports/figure-review.md`: hình đã có, kiểm tra và bảng cần đưa vào báo cáo.

## Đầu ra

Mã vẽ, hình đủ điều kiện và báo cáo kiểm tra hình; chưa tạo notebook/báo cáo cuối.

## Kiểm tra

Chạy lại script từ dữ liệu cục bộ; đối chiếu số đại diện với bảng;
kiểm tra trực quan mọi hình và nguồn của nội dung định tính.

## Điểm dừng và bàn giao

Ghi [log](../handoffs/README.md), cập nhật T10, stage 07 `Đang làm`, chuyển T11.
Chưa đánh dấu stage 07 hoàn thành.
