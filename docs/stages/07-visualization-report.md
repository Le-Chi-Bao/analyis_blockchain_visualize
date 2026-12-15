# Stage 07 — Tạo biểu đồ và báo cáo

## Mục tiêu

Tạo notebook, hình và báo cáo tiếng Việt có bằng chứng, tái tạo được từ dữ liệu đã lưu.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

- `reports/chart-spec.md`, `reports/research-brief.md`, `reports/metric-dictionary.md`.
- Các bảng tổng hợp từ 06, `reports/preparation-checks.md`,
  `data/processed/source-registry.csv` và `smart-contract-cases.csv`.
- `reports/reproduction.md` cho cách chạy môi trường.

## Công việc

- Tạo `src/visualize.py` vẽ theo C01–C08; nội dung định tính hoặc thiếu dữ liệu
  dùng bảng bằng chứng theo thiết kế, không ép thành hình định lượng.
- Cố định màu nền tảng: BTC cam, Ethereum xanh lam, BNB Smart Chain vàng sẫm,
  Solana xanh ngọc, Polygon PoS tím; kết hợp nhãn/kiểu nét để dễ phân biệt.
- Dùng nền trắng, font hỗ trợ tiếng Việt, đơn vị triệu/tỷ khi cần; xuất PNG 200 dpi trở lên.
- Hình có câu hỏi/tiêu đề rõ, kỳ, trục, đơn vị, chú giải, nguồn và chú thích cần thiết.
  Hiển thị khoảng trống; không nối đường qua dữ liệu thiếu làm sai ý nghĩa.
- Lưu tên hình bắt đầu bằng mã C01–C08; cùng mã chỉ một bản chính thức.
- Tạo notebook theo mạch quy mô dự án → hoạt động giao dịch → nền tảng DeFi
  → Smart Contract → ứng dụng doanh nghiệp. Đọc dữ liệu cục bộ và dùng lại mã `src/`.
- Viết `reports/final-report.md` theo bảy bước môn học; chèn hình bằng liên kết tương đối,
  mô tả phương pháp và trình bày đầy đủ kết quả, nguồn, giới hạn.
- Mỗi nhận xét định lượng gồm xu hướng, con số và kỳ cụ thể, ý nghĩa và giới hạn.
  Không kết luận nguyên nhân từ tương quan; giải thích biến động phải có bằng chứng riêng.
- Ví dụ Smart Contract nêu chức năng, nền tảng nếu xác minh được, nguồn,
  trạng thái triển khai trong kỳ; không mô tả dự án đã dừng như đang vận hành.
- Tỷ lệ ứng dụng khác phương pháp trình bày bằng bảng có năm, địa bàn, mẫu và định nghĩa.
  Ngành thiếu bằng chứng ghi “chưa đủ dữ liệu để xác định tỷ lệ”.
- Cập nhật hướng dẫn tái tạo với lệnh thực tế; không yêu cầu tải lại mạng khi chạy
  notebook và biểu đồ từ bộ dữ liệu cục bộ đã bàn giao.

## Đầu ra

- `src/visualize.py`, `notebooks/blockchain-analysis.ipynb` đã thực thi.
- `outputs/figures/`: các hình có dữ liệu đủ điều kiện.
- `reports/final-report.md` và hướng dẫn tái tạo đã cập nhật.

## Điều kiện hoàn thành

- Chạy notebook từ kernel mới và chạy script vẽ thành công với dữ liệu cục bộ.
- Đối chiếu số trong hình/nhận xét với bảng nguồn; kiểm tra đủ bảy nội dung đề tài.
- Mở và xem từng hình ở kích thước đọc thông thường: chữ Việt đúng, không cắt nhãn,
  chú giải/nguồn không chồng nhau, màu dễ phân biệt và các khoảng thiếu hiển thị đúng.
- Mọi liên kết hình, tài liệu và nguồn trong báo cáo hoạt động hoặc được ghi rõ hạn chế truy cập.
- Nội dung thiếu được giải thích trung thực; không tuyên bố bao phủ toàn thị trường.
- Chỉ đánh dấu hoàn thành 07 khi đầu ra thực tế và các kiểm tra trên đã có.

## Bàn giao

Phần trình bày tương tác mở rộng tại [T13](../tasks/T13-dashboard-docker.md), dùng lại
C01–C08 và CSV đã đối soát; [hướng dẫn dashboard](../../reports/dashboard-guide.md).
Kết quả notebook/hình/báo cáo chính thức của T10–T12 giữ nguyên.

Cập nhật dòng 07 với notebook, báo cáo, thư mục hình, lệnh kiểm tra và hạn chế còn lại.
Không tự thay trạng thái các stage khác; báo rõ phần nghiên cứu nào còn thiếu bằng chứng.
