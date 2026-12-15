# T13 — Dashboard Gradio và Docker

## Mục tiêu

Giao diện tiếng Việt tương tác cho C01–C08 và dữ liệu phân tích bổ sung; image chỉ chứa mã/thư viện, đọc snapshot qua volume chỉ đọc. Người dùng tự push Docker Hub.

## Đầu vào

- T12 đã hoàn thành; xem [bàn giao](../handoffs/T12-20261215-082814.md).
- [Thiết kế biểu đồ](../../reports/chart-spec.md), CSV trong `data/processed/`, hình trong `outputs/figures/`, báo cáo trong `reports/`.
- [Stage 05](../stages/05-tooling.md), [stage 07](../stages/07-visualization-report.md).

## Checklist và đầu ra dự kiến

- [x] Module Gradio/Plotly trong `src/`, bộ phụ thuộc UI riêng.
- [x] C01–C08, bộ lọc, bảng/download CSV, báo cáo và tra cứu nguồn.
- [x] Kiểm tra đầu vào, khoảng thiếu và phạm vi so sánh.
- [x] Dockerfile, Compose, volume chỉ đọc, healthcheck; build và chạy image thực tế.
- [x] Kiểm tra UI, số liệu, hash đầu ra; hướng dẫn local/Docker/Hub.
- [x] Log bàn giao và cập nhật trạng thái thực tế.

Kết quả thực tế: [nghiệm thu dashboard](../../reports/dashboard-validation.md),
[hướng dẫn chạy](../../reports/dashboard-guide.md),
[bàn giao T13](../handoffs/T13-20261215-091114.md).

## Kiểm tra và điểm dừng

Kiểm tra logic bằng pytest, HTTP/UI bằng trình duyệt, image bằng Docker Engine. Không đánh dấu hoàn thành image nếu chưa build/chạy được. Không push Docker Hub; không thu thập lại dữ liệu hoặc sửa kết quả T01–T12.
