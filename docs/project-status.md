# Trạng thái dự án

## Tiếp tục từ đây

- Nhiệm vụ tiếp theo: [T08 — Thiết kế biểu đồ](tasks/T08-chart-design.md).
- Nhiệm vụ đang làm: không có; đã hoàn thành phạm vi ba stage được giao.
- Bàn giao mới nhất: [T07 — Bàn giao ba stage](handoffs/T07-20261215-073355.md).
- Vướng mắc hiện tại: không chặn T08; N02 thiếu ở nguồn Community, Solana thiếu 75 ngày đầu, dự án/khảo sát chưa đủ chuỗi; xem báo cáo độ phủ.
- Bước đầu tiên: đọc T08, [độ phủ](../reports/data-coverage.md), [nhật ký làm sạch](../reports/cleaning-log.md) và log T07; thiết kế theo dữ liệu thực tế.

## Hiện trạng

T01–T07 đã hoàn thành; stage 01, 05, 02, 03 hoàn thành. T08–T12 chưa bắt đầu.
Đã có môi trường Python, 41 bản raw có hash, năm CSV sạch và bảng cờ; kiểm tra tái chạy đạt. Chưa có bảng tổng hợp, notebook hoặc biểu đồ.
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
| [T08](tasks/T08-chart-design.md) | 04 | T07 | Chưa bắt đầu | — | — | — |
| [T09](tasks/T09-data-preparation.md) | 06 | T08 | Chưa bắt đầu | — | — | — |
| [T10](tasks/T10-figures.md) | 07 | T09 | Chưa bắt đầu | — | — | — |
| [T11](tasks/T11-notebook-report.md) | 07 | T10 | Chưa bắt đầu | — | — | — |
| [T12](tasks/T12-final-validation.md) | 07 | T11 | Chưa bắt đầu | — | — | — |

Phụ thuộc xuyên chuỗi được kế thừa; T03 nhận định nghĩa T01 qua T02.
Thực hiện tuần tự mặc định; chỉ chuyển việc độc lập khi có lý do ghi trong log.

## Tổng hợp bảy stage

Stage dẫn xuất từ nhiệm vụ: 01 = T01; 02 = T03–T06; 03 = T07;
04 = T08; 05 = T02; 06 = T09; 07 = T10–T12.

| Stage | Trạng thái | Phụ trách | Đầu ra đã có | Kiểm tra đã thực hiện | Vướng mắc / bước tiếp theo |
|---|---|---|---|---|---|
| 01 — Phân tích vấn đề | Hoàn thành | Codex | [Brief](../reports/research-brief.md), [từ điển](../reports/metric-dictionary.md) | Đủ bảy nội dung; định nghĩa, đơn vị, tổng hợp và giới hạn; liên kết hợp lệ | Định nghĩa đã dùng ở T02–T07; nguồn thực tế xem độ phủ |
| 02 — Thu thập | Hoàn thành | Codex | [Nguồn](../data/processed/source-registry.csv), [độ phủ](../reports/data-coverage.md), [kiểm kê](../reports/collection-inventory.md) | 41 bản raw; schema/kỳ/mẫu và hash đạt; nguồn thiếu đã ghi | Giữ khoảng thiếu và giới hạn khi thiết kế/vẽ |
| 03 — Làm sạch | Hoàn thành | Codex | [Nhật ký](../reports/cleaning-log.md), [validation](../reports/validation-checks.json), [CSV](../data/processed/network-daily.csv) | 5 bảng sạch, nguồn/khóa/thiếu/đối chiếu toàn chuỗi và tái chạy đạt; raw bất biến | T08 nhận giới hạn; không có dữ liệu cấp ID dự án |
| 04 — Chọn biểu đồ | Chưa bắt đầu | — | — | — | Thiết kế từ 01, xác nhận bằng độ phủ thực tế của 02/03 |
| 05 — Công cụ | Hoàn thành | Codex | [Tái tạo](../reports/reproduction.md), [requirements](../requirements.txt) | Python 3.12.5; imports/config/font và pip check đạt | T03 tiếp nhận môi trường |
| 06 — Chuẩn bị dữ liệu | Chưa bắt đầu | — | — | — | Chờ dữ liệu sạch 03 và thiết kế 04 |
| 07 — Trực quan hóa và báo cáo | Chưa bắt đầu | — | — | — | Chờ bảng 06 và thiết kế 04 |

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

