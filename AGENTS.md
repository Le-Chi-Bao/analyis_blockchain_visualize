# Hướng dẫn agent — Blockchain và tài sản số

## Mục tiêu dự án

Phân tích sự phát triển của Blockchain và tài sản số trên toàn cầu trong
giai đoạn 01/01/2021–31/12/2025 bằng Python, phục vụ báo cáo môn Trực quan hóa dữ liệu.
Sản phẩm nghiên cứu gồm dữ liệu có nguồn, notebook, biểu đồ và báo cáo tiếng Việt.

## Đọc gì khi nhận việc

1. Đọc file này và dòng của nhiệm vụ trong [trạng thái dự án](docs/project-status.md).
2. Đọc mục “Tiếp tục từ đây”, file Txx được giao và log bàn giao được dẫn.
3. Đọc stage mà Txx dẫn cùng đầu vào cần thiết; không cần đọc toàn bộ lịch sử.
4. Khi sửa tài liệu trong `docs/`, đọc thêm [quy tắc tài liệu](docs/AGENTS.md).

Không cần đọc toàn bộ bảy tài liệu stage để thực hiện một nhiệm vụ.
Đường dẫn trong tài liệu tính từ gốc repo trừ khi là liên kết Markdown tương đối.
Mặc định mỗi phiên thực hiện một nhiệm vụ T01–T12 rồi kiểm tra và bàn giao.
Danh sách nhiệm vụ nhỏ nằm trong bảng trạng thái; bảng stage dưới đây là hướng dẫn nghiệp vụ.

## Lệnh khởi động cho chat mới

> Đọc AGENTS.md và docs/project-status.md. Tiếp tục một nhiệm vụ đủ điều kiện theo mục
> “Tiếp tục từ đây”, kiểm tra kết quả rồi cập nhật trạng thái và nhật ký bàn giao.

## Định tuyến nhiệm vụ

| Nhiệm vụ | Hướng dẫn | Phụ thuộc |
|---|---|---|
| Chốt câu hỏi và định nghĩa chỉ tiêu | [01 — Phân tích vấn đề](docs/stages/01-problem-definition.md) | Không |
| Lấy dữ liệu và ghi nguồn | [02 — Thu thập](docs/stages/02-data-collection.md) | Định nghĩa từ 01; môi trường từ 05 |
| Kiểm tra và làm sạch | [03 — Làm sạch](docs/stages/03-data-cleaning.md) | Dữ liệu gốc và danh mục nguồn từ 02 |
| Thiết kế biểu đồ | [04 — Chọn biểu đồ](docs/stages/04-chart-selection.md) | Câu hỏi từ 01; độ phủ dữ liệu từ 02/03 |
| Chuẩn bị môi trường và cách chạy | [05 — Công cụ](docs/stages/05-tooling.md) | Phạm vi đã chốt tại đây |
| Tổng hợp dữ liệu phân tích | [06 — Chuẩn bị dữ liệu](docs/stages/06-data-preparation.md) | Dữ liệu sạch từ 03; thiết kế từ 04 |
| Vẽ biểu đồ và viết báo cáo | [07 — Trực quan hóa và báo cáo](docs/stages/07-visualization-report.md) | Bảng từ 06; thiết kế từ 04 |

Giữ số thứ tự theo quy trình môn học. Stage 05 được thực hiện sớm để hỗ trợ 02;
stage 04 có thể bắt đầu từ 01 và phải đối chiếu dữ liệu thực tế trước khi chốt.

## Quy tắc bắt buộc

- Không tạo số liệu giả hoặc dùng giá trị giả thay cho phần thiếu.
- Mọi số liệu phân tích phải truy được về nguồn, kỳ dữ liệu và phương pháp tính.
- Lưu nguyên dữ liệu tải về trong `data/raw/`; không sửa hoặc ghi đè bản gốc.
- Ngày chuẩn hóa theo UTC; đơn vị tiền tệ phân tích là USD.
- Số dự án chỉ đại diện phạm vi nguồn; phân biệt tổng đang theo dõi với số mới ghi nhận.
- Không dùng danh mục hiện tại để suy ngược số dự án từng năm; không đếm token thành dự án.
- TVL là giá trị tài sản khóa tại thời điểm, khác giá trị chuyển tài sản trong kỳ.
- Tỷ trọng dự án theo ngành không phải tỷ lệ doanh nghiệp áp dụng Blockchain.
- Tài chính, logistics và chuỗi cung ứng có thể chồng lấn; không mặc định cộng thành 100%.
- Khảo sát khác mẫu, năm hoặc định nghĩa không được xếp hạng như thể cùng phương pháp.
- BTC/ETH đại diện phần hoạt động mạng; Ethereum, BNB Smart Chain, Solana và Polygon PoS
  đại diện phần so sánh DeFi. Không suy rộng các nhóm này thành toàn bộ thị trường.
- Bảo toàn thay đổi của người dùng và agent khác. Không xóa, đổi tên hay viết lại đầu ra
  của stage khác khi chưa thuộc phạm vi nhiệm vụ; báo xung đột khi không thể tránh.
- Không đưa khóa API, thông tin đăng nhập hoặc dữ liệu bí mật vào repo hay nhật ký.

## Cách làm việc và bàn giao

- Kiểm tra đầu vào và trạng thái phụ thuộc trước khi bắt đầu; không coi đường dẫn dự kiến là file đã có.
- Cập nhật đúng dòng Txx sang `Đang làm` và mục tiếp tục; không thay trạng thái của agent khác.
- Có thể làm phần độc lập khi thiếu đầu vào; ghi rõ phần còn chờ, không tự đánh dấu hoàn thành.
- Giữ mã xử lý trong `src/`, notebook trong `notebooks/`, hình trong `outputs/figures/`.
- Chỉ đánh dấu nhiệm vụ `Hoàn thành` khi đạt checklist và tiêu chí stage liên quan.
- Bàn giao bằng đường dẫn đầu ra, cách chạy/kiểm tra, kết quả và giới hạn còn lại.
- Cập nhật [trạng thái dự án](docs/project-status.md) và các quyết định mới ảnh hưởng đến bên nhận.
- Ghi file mới theo [mẫu bàn giao](docs/handoffs/README.md); cập nhật liên kết log,
  bước tiếp theo và stage tổng hợp theo [quy tắc tài liệu](docs/AGENTS.md).
- Nếu bị ngắt, kiểm tra đầu ra thực tế; không mặc định `Đang làm` là hoàn thành hoặc làm lại từ đầu.
- Khi cần API, làm theo [hướng dẫn truy cập](docs/api-access.md); không đọc/in toàn bộ `.env`.
- Mặc định một agent ghi repo tại một thời điểm. T03–T06 có file chung; chỉ làm song song
  sau khi phân chia rõ file ghi, không ghi đè phần của nhau.
- Không tự chuyển thực thi nhiệm vụ kế tiếp sau bàn giao, trừ khi người dùng giao phạm vi rộng hơn.

## Phạm vi hiện tại

Trạng thái thực tế luôn lấy từ `docs/project-status.md`, không từ lịch sử chat hoặc mô tả cố định.
Nguồn và đầu ra trong hướng dẫn là kế hoạch; chỉ ghi đã xác minh khi có bằng chứng thực tế.
