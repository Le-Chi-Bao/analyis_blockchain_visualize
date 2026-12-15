# Nghiệm thu T13 — Gradio và Docker

Kiểm tra ngày 15/12/2026. Phần mở rộng chỉ đọc snapshot nghiên cứu 2021–2025.

## Kết quả

- Python UI trên Windows: Gradio 6.33.0, Plotly 7.2.0, pandas 3.1.2; môi trường riêng `.venv-ui`.
- `pytest tests/test_dashboard.py -q --basetemp=tmp/dashboard-pytest`: 17 bài đạt.
- Playwright với Edge: đủ tám tab, đổi tổng tháng/năm, hover hiện tooltip, lọc Solana
  khỏi C05 nhưng giữ tỷ trọng C06, tải CSV, tám ảnh báo cáo hiển thị và không có lỗi JavaScript.
- Đã mở xem ảnh desktop cho tổng quan, dự án, DeFi và ảnh tổng quan điện thoại 390 px;
  chữ Việt rõ, mẫu dự án tách riêng, biểu đồ/bảng và điều khiển hiển thị được.
- `pip check` đạt trên Windows và trong image Linux.
- `docker compose up --build -d` đạt; container healthy tại `127.0.0.1:7860`.

Image local: `blockchain-dashboard:local`, Linux amd64.
ID tại nghiệm thu: `sha256:d28b0cd6fb0550a9998cb7608d254605c2562574d4efb5242f7f676b78fa057b`.
Image ID có thể đổi khi build lại. Chạy UID 10001, chỉ có ba module dashboard trong `/app/src`;
không có `/app/data` hoặc `/app/.env`. Build context dùng allowlist mã và requirements.

## Dữ liệu và vòng đời container

Đã đối chiếu 41 hash raw theo source registry, bảy hash bảng phân tích theo preparation manifest,
tám hash PNG theo figure manifest: đều khớp. Không chạy lại thu thập, làm sạch hoặc notebook.

Kiểm tra độc lập bằng `tests/dashboard_container.py`:

- Không mount dữ liệu: exit khác 0, báo thiếu file và `DASHBOARD_DATA_ROOT`.
- Chỉ mount CSV, thiếu reports/figures: app khởi động được.
- Ba bind mount Compose có `RW=false`; thử ghi trong container kiểm tra bị từ chối
  với lỗi `Read-only file system`.
- Bộ snapshot kiểm tra sao chép nguyên CSV nguồn: ban đầu tám bảng; thêm bảng vốn hóa đã có
  không đổi phiên đang chạy; restart nạp đủ chín bảng. Container kiểm tra đã xóa sau test.
- N02 giữ trống; năm nhuận có 366 ngày; Solana thiếu đầu kỳ; lựa chọn năm rời nhau không nối
  đường qua năm bị bỏ; C06 thiếu mạng thì không xuất tỷ trọng.

## Bằng chứng cục bộ và giới hạn

Ảnh kiểm tra nằm tại `tmp/dashboard-browser/`, kết quả container tại `tmp/dashboard-container.json`,
log build tại `tmp/ui-build-final.log`. Đây là file tạm không đưa vào Git.
Hướng dẫn tái chạy tại [dashboard-guide.md](dashboard-guide.md); script test và mã UI trong repo.

Lần build đầu gặp checksum tải gói không khớp; build lại tải nguyên gói và thành công,
không tắt xác minh checksum. Các lỗi kiểm tra ban đầu về ngày ISO trộn định dạng, phạm vi ngày
của registry, selector trình duyệt và kỳ vọng test đã sửa; các kiểm tra cuối nêu trên đều đạt.

Image không chứa snapshot nên người kéo từ Docker Hub phải mount dữ liệu riêng.
Reports/PNG cần được thay đồng bộ với CSV; không tự kiểm chứng lại toàn bộ raw ở mỗi lần mở UI.
Không nghiệm thu kiến trúc ARM, public hosting, xác thực hoặc nhiều replica. Không push Docker Hub.
