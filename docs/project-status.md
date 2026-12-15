# Trạng thái dự án

## Tiếp tục từ đây

- Nhiệm vụ tiếp theo: không có nhiệm vụ được giao còn mở; người dùng tự push image Docker Hub theo hướng dẫn.
- Nhiệm vụ đang làm: không có; T01–T12 và mở rộng T13 hoàn thành.
- Bàn giao mới nhất: [T13](handoffs/T13-20261215-091114.md).
- Vướng mắc hiện tại: không có lỗi chạy còn mở; các khoảng thiếu N02, dự án và khảo sát là giới hạn được ghi trong báo cáo, không phải giá trị 0.
- Bước đầu tiên: mở dashboard tại localhost:7860; đọc [hướng dẫn Gradio/Docker/Hub](../reports/dashboard-guide.md) và [nghiệm thu T13](../reports/dashboard-validation.md). Kết quả nghiên cứu tại [báo cáo](../reports/final-report.md), [notebook](../notebooks/blockchain-analysis.ipynb).

## Hiện trạng

T13 bổ sung dashboard Gradio tiếng Việt tương tác C01–C08, bảng/CSV/báo cáo/nguồn;
image `blockchain-dashboard:local` build và chạy healthy trên Linux amd64, đọc volume chỉ đọc.
17 bài pytest, trình duyệt Edge và kiểm tra vòng đời container đạt. Người dùng tự push Docker Hub.

T01–T12 và cả bảy stage đã hoàn thành theo tiêu chí; phiên tiếp tục hoàn thành 04, 06, 07.
Đã có môi trường Python, 41 bản raw có hash, năm CSV sạch, bảy CSV phân tích, tám PNG C01–C08, notebook thực thi và báo cáo tiếng Việt. T12 tái tạo offline đạt; raw và kết quả phân tích/hình không đổi.
Ngày khởi tạo tài liệu: 15/12/2026. Đây không phải ngày chốt dữ liệu nghiên cứu.

## Theo dõi nhiệm vụ

| Mã / hướng dẫn | Stage | Phụ thuộc | Trạng thái | Phụ trách | Đầu ra đã có / kiểm tra | Bàn giao gần nhất |
|---|---|---|---|---|---|---|
| [T01](tasks/T01-research-definition.md) | 01 | Không | Hoàn thành | Codex | [Brief](../reports/research-brief.md), [từ điển](../reports/metric-dictionary.md); đủ Q01–Q07, 11 định nghĩa; kiểm tra liên kết đạt | [Log T01](handoffs/T01-20261215-065812.md) |
| [T02](tasks/T02-environment.md) | 05 | T01 | Hoàn thành | Codex | [Tái tạo](../reports/reproduction.md), [requirements](../requirements.txt), [config](../src/config.py); imports/config/font PASS | [Log T02](handoffs/T02-20261215-071607.md) |
| [T03](tasks/T03-network-data.md) | 02 | T02 | Hoàn thành | Codex | [Độ phủ](../reports/data-coverage.md), [kiểm kê](../reports/collection-inventory.md); N01 đủ kỳ, N02 thiếu có bằng chứng | [Log T03](handoffs/T03-20261215-071914.md) |
| [T04](tasks/T04-tvl-data.md) | 02 | T02 | Hoàn thành | Codex | [Kiểm kê](../reports/collection-inventory.md); 4 mạng có 31/12/2025, Solana thiếu 75 ngày đầu | [Log T04](handoffs/T04-20261215-071957.md) |
| [T05](tasks/T05-project-data.md) | 02 | T01, T02 | Hoàn thành | Codex | [Mã trích](../src/extract_projects.py), [nguồn](../data/processed/source-registry.csv); 11 quan sát 2022–2024; thiếu kỳ đã ghi | [Log T05](handoffs/T05-20261215-072147.md) |
| [T06](tasks/T06-enterprise-evidence.md) | 02 | T01, T02 | Hoàn thành | Codex | [Độ phủ](../reports/data-coverage.md), [mã trích](../src/extract_enterprise.py); 4 trạng thái khảo sát bối cảnh, 4 ví dụ, 2 phiếu sàng lọc | [Log T06](handoffs/T06-20261215-072736.md) |
| [T07](tasks/T07-data-cleaning.md) | 03 | T03, T04, T05, T06 | Hoàn thành | Codex | [Nhật ký](../reports/cleaning-log.md), [độ phủ](../reports/data-coverage.md), [validation](../reports/validation-checks.json); 5 CSV sạch, 18260 ô đối chiếu, tái chạy giống hash | [Log T07](handoffs/T07-20261215-073355.md) |
| [T08](tasks/T08-chart-design.md) | 04 | T07 | Hoàn thành | Codex | [Thiết kế](../reports/chart-spec.md); đủ C01–C08 và Q01–Q07 | [Log T08](handoffs/T08-20261215-081004.md) |
| [T09](tasks/T09-data-preparation.md) | 06 | T08 | Hoàn thành | Codex | [Đối soát](../reports/preparation-checks.md), [manifest](../reports/preparation-manifest.json); bảy CSV | [Log T09](handoffs/T09-20261215-081257.md) |
| [T10](tasks/T10-figures.md) | 07 | T09 | Hoàn thành | Codex | [Rà hình](../reports/figure-review.md), [bảng bằng chứng](../reports/evidence-tables.md); tám PNG 220 dpi | [Log T10](handoffs/T10-20261215-081704.md) |
| [T11](tasks/T11-notebook-report.md) | 07 | T10 | Hoàn thành | Codex | [Báo cáo](../reports/final-report.md), [notebook](../notebooks/blockchain-analysis.ipynb); chín ô mã không lỗi, hash báo cáo đã sửa | [Log T11](handoffs/T11-20261215-082558.md) |
| [T12](tasks/T12-final-validation.md) | 07 | T11 | Hoàn thành | Codex | [Kiểm tra cuối](../reports/final-validation.md); pipeline offline và đối chiếu đầu ra đạt | [Log T12](handoffs/T12-20261215-082814.md) |
| [T13](tasks/T13-dashboard-docker.md) | Mở rộng 05/07 | T12 | Hoàn thành | Codex | [Dashboard](../src/dashboard.py), [Docker](../Dockerfile), [hướng dẫn](../reports/dashboard-guide.md), [nghiệm thu](../reports/dashboard-validation.md); 17 test, browser và container đạt | [Log T13](handoffs/T13-20261215-091114.md) |

Phụ thuộc xuyên chuỗi được kế thừa; T03 nhận định nghĩa T01 qua T02.
Thực hiện tuần tự mặc định; chỉ chuyển việc độc lập khi có lý do ghi trong log.

## Tổng hợp bảy stage

Stage dẫn xuất từ nhiệm vụ: 01 = T01; 02 = T03–T06; 03 = T07;
04 = T08; 05 = T02; 06 = T09; 07 = T10–T12.

T13 là phần mở rộng sau nghiên cứu, bổ sung công cụ và trình bày tương tác của 05/07;
không thay định nghĩa hoàn thành hoặc đầu ra chính thức của T01–T12.

| Stage | Trạng thái | Phụ trách | Đầu ra đã có | Kiểm tra đã thực hiện | Vướng mắc / bước tiếp theo |
|---|---|---|---|---|---|
| 01 — Phân tích vấn đề | Hoàn thành | Codex | [Brief](../reports/research-brief.md), [từ điển](../reports/metric-dictionary.md) | Đủ bảy nội dung; định nghĩa, đơn vị, tổng hợp và giới hạn; liên kết hợp lệ | Định nghĩa đã dùng ở T02–T07; nguồn thực tế xem độ phủ |
| 02 — Thu thập | Hoàn thành | Codex | [Nguồn](../data/processed/source-registry.csv), [độ phủ](../reports/data-coverage.md), [kiểm kê](../reports/collection-inventory.md) | 41 bản raw; schema/kỳ/mẫu và hash đạt; nguồn thiếu đã ghi | Giữ khoảng thiếu và giới hạn khi thiết kế/vẽ |
| 03 — Làm sạch | Hoàn thành | Codex | [Nhật ký](../reports/cleaning-log.md), [validation](../reports/validation-checks.json), [CSV](../data/processed/network-daily.csv) | 5 bảng sạch, nguồn/khóa/thiếu/đối chiếu toàn chuỗi và tái chạy đạt; raw bất biến | T08 nhận giới hạn; không có dữ liệu cấp ID dự án |
| 04 — Chọn biểu đồ | Hoàn thành | Codex | [Thiết kế C01–C08](../reports/chart-spec.md) | Đủ Q01–Q07, đầu vào thật, bảng thiếu/giới hạn rõ | Đã dùng ở T09–T12 |
| 05 — Công cụ | Hoàn thành | Codex | [Tái tạo](../reports/reproduction.md), [requirements](../requirements.txt) | Python 3.12.5; imports/config/font và pip check đạt | T03 tiếp nhận môi trường |
| 06 — Chuẩn bị dữ liệu | Hoàn thành | Codex | [Kiểm tra](../reports/preparation-checks.md), [manifest](../reports/preparation-manifest.json) | Bảy bảng; 260 tổng lưu lượng, 270 snapshot, 12 trường hợp biên đạt | Đã dùng ở hình và báo cáo |
| 07 — Trực quan hóa và báo cáo | Hoàn thành | Codex | [Báo cáo](../reports/final-report.md), [notebook](../notebooks/blockchain-analysis.ipynb), [kiểm tra cuối](../reports/final-validation.md), [hình C01](../outputs/figures/C01-project-evidence.png) | Tám PNG đã mở rà; chín ô mã kernel mới; 71 con số khớp; raw bất biến, tái chạy offline đạt | Không còn T01–T12; giữ giới hạn dữ liệu |

## Quyết định đã chốt

| Mã | Quyết định | Ảnh hưởng |
|---|---|---|
| D01 | Phạm vi toàn cầu, kỳ nghiên cứu 2021–2025 | Mọi stage |
| D02 | Python; đầu ra dữ liệu, notebook, hình và báo cáo tiếng Việt | 05–07 |
| D03 | Đếm dự án theo phạm vi nguồn theo dõi; không gọi là tổng toàn cầu | 01–04, 06–07 |
| D04 | Giữ chỉ tiêu tỷ lệ ứng dụng; thiếu bằng chứng thì ghi thiếu, không thay bằng cơ cấu mẫu | 01–04, 06–07 |
| D05 | BTC/ETH cho hoạt động mạng; Ethereum, BNB Smart Chain, Solana, Polygon PoS cho TVL DeFi | 01–07 |
| D06 | Khởi tạo tài liệu trước khi thực hiện các stage nghiên cứu | Mọi stage |
| D07 | Một nhiệm vụ mỗi phiên mặc định; tiếp nhận qua trạng thái và log repo | T01–T12 |
| D08 | Ưu tiên nguồn công khai; chỉ yêu cầu khóa cho nhu cầu đã xác định | T02–T06 |
| D09 | Tổng lưu lượng đầy đủ cần đủ ngày hợp lệ; snapshot đúng mốc cuối kỳ; thiếu để trống kèm lý do, không thế ngày gần nhất | T03–T04, T07–T12 |
| D10 | TVL tính tỷ trọng trong nhóm bốn mạng; cơ cấu dự án theo mẫu ID cùng snapshot, cho phép đa nhãn; khảo sát giữ mẫu số/câu hỏi/trạng thái gốc | T04–T12 |
| D11 | P04_approved là cơ cấu dApp mới được duyệt, khác P04 tổng snapshot; 2022 giữ YTD | T05, T07–T12 |
| D12 | TxCnt ETH là tổng; N02 thiếu ở Community đã xác nhận, không thay chỉ tiêu | T03, T07–T12 |
| D13 | Mốc TVL cuối kỳ là snapshot gắn ngày cuối kỳ nguồn ở 00:00 UTC, giữ timestamp thực | T04, T07–T12 |
| D14 | Khảo sát đa ngành chỉ làm bối cảnh; không suy thành tỷ lệ riêng từng ngành | T06–T12 |
| D15 | Người dùng giao ba stage tiếp theo trong phiên: 05, 02, 03 (T02–T07); dừng trước T08 | Phạm vi phiên 15/12/2026 |
| D16 | Yêu cầu tiếp tục ba stage từ trạng thái hiện tại: 04, 06, 07 (T08–T12); kiểm tra và bàn giao cuối | Phạm vi phiên tiếp tục 15/12/2026 |
| D17 | C01/C04/C07/C08 dùng bảng bằng chứng; C02 tách mẫu; C03 chung thang; C05 giữ khoảng thiếu | T08–T12 |
| D18 | Tổng lưu lượng chỉ công bố khi đủ ngày, giữ observed_total; TVL đúng mốc; dự án 2022 YTD cộng hai nhóm cùng báo cáo có đánh dấu | T09–T12 |
| D19 | Người dùng mở rộng sau T12: triển khai dashboard Gradio và image Docker | T13; bổ sung 05/07 |
| D20 | Đọc snapshot qua volume chỉ đọc; image chỉ chứa mã/thư viện; restart để nạp bản mới | T13, vận hành |
| D21 | Gradio/Plotly tương tác giữ ngữ nghĩa C01–C08, nguồn, NaN, mẫu riêng và tỷ trọng đủ bốn mạng | T13 |
| D22 | Build/kiểm tra image local Linux amd64; người dùng tự login/tag/push Docker Hub | T13, bàn giao |

## Nhật ký bàn giao

[Thiết lập cơ chế](handoffs/setup.md) là bàn giao tài liệu, không chứng nhận hoàn thành T01–T12.
Mỗi phiên sau cập nhật liên kết log mới tại dòng Txx và mục tiếp tục phía trên.
Quy cách ở [mẫu bàn giao](handoffs/README.md); không ghi dữ liệu dự kiến như đã có.

- [T01 — Chốt câu hỏi và chỉ tiêu](handoffs/T01-20261215-065812.md): hoàn thành hai tài liệu định nghĩa; chưa thu thập dữ liệu.

- [T02](handoffs/T02-20261215-071607.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.
- [T03](handoffs/T03-20261215-071914.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.
- [T04](handoffs/T04-20261215-071957.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.
- [T05](handoffs/T05-20261215-072147.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.
- [T06](handoffs/T06-20261215-072736.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.
- [T07](handoffs/T07-20261215-073355.md): hoàn thành checkpoint trong phạm vi ba stage 05, 02, 03.



- [T08 — Thiết kế C01–C08](handoffs/T08-20261215-081004.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.

- [T09 — Bảy bảng phân tích và đối soát](handoffs/T09-20261215-081257.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.

- [T10 — Tám hình/bảng PNG đã rà trực quan](handoffs/T10-20261215-081704.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.

- [T11 — Notebook đã thực thi và báo cáo tiếng Việt](handoffs/T11-20261215-082304.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.

- [T11 — Đính chính hash báo cáo theo byte thực](handoffs/T11-20261215-082558.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.

- [T12 — Kiểm tra tái tạo cuối — hoàn thành bảy stage](handoffs/T12-20261215-082814.md): hoàn thành; chi tiết kiểm tra và giới hạn trong log.
- [T13 — Dashboard Gradio và Docker](handoffs/T13-20261215-091114.md): hoàn thành phần mở rộng; container healthy, chưa push Docker Hub.
