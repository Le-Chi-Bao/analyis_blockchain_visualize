# Thiết kế C01–C08 — T08

Thiết kế chốt theo [brief](research-brief.md), [từ điển](metric-dictionary.md),
[độ phủ](data-coverage.md) và [nhật ký làm sạch](cleaning-log.md).
Kỳ 2021–2025, thời gian UTC; snapshot truy xuất năm 2026, có thể chứa hồi tố nguồn.
T08 chỉ chốt thiết kế, chưa tính bảng dẫn xuất hoặc kết luận từ số chưa đối soát.

## Hợp đồng hình và bảng

| Mã / câu hỏi | Đầu vào sạch thực tế và trường | Bảng T09 / phép tổng hợp | Hình hoặc bảng chính thức | Đơn vị, kỳ và giới hạn bắt buộc |
|---|---|---|---|---|
| C01 / Q01: Có bằng chứng gì về quy mô dự án? | `project-observations.csv`: year, metric, value, qualifier, period_end, source_id | `project-summary.csv`; giữ từng quan sát, có thể cộng hai nhóm duyệt tay/máy 2022 trong cùng báo cáo thành P02_total_ytd, đánh dấu dẫn xuất | Bảng bằng chứng, không vẽ xu hướng tổng dự án từ các số khác nghĩa | Số dApp nguồn duyệt; 2022 YTD đến bài 21/12, 2023/2024 số năm; 2021/2025 thiếu. P01 chỉ văn bản gần 13.000, P03 chưa có; không phải tổng dự án toàn cầu hoặc dự án đang hoạt động |
| C02 / Q02: Cơ cấu dApp mới duyệt ra sao? | `project-observations.csv`: P04_approved, category_original/normalized, value, denominator, source_id | `project-summary.csv`; giữ tỷ lệ công bố, mẫu số 2023/2024 như nguồn, 2022 suy mẫu số từ hai nhóm duyệt cùng báo cáo nếu hợp lệ | Ba ô thanh ngang tách 2022 YTD, 2023, 2024; cùng trục 0–40%, chỉ nhóm được công bố | % trong mẫu dApp mới duyệt của từng kỳ; khác P04 cơ cấu tổng snapshot. Không điền nhóm khác bằng phần dư, không suy số đếm từ tỷ lệ làm tròn, không mặc định đa nhãn cộng 100% |
| C03 / Q03: Số giao dịch biến động thế nào? | `network-daily.csv`: date, network, metric=N01, value, unit, method, source_id | `network-monthly.csv`: tổng tháng; `network-yearly.csv`: đối soát/tăng trưởng, có observed_days/expected_days/is_complete | Hai ô đường Bitcoin/Ethereum, dùng chung thang y và mốc thời gian; chỉ nối các tổng đầy đủ | Triệu giao dịch/tháng, 01/2021–12/2025; BTC loại coinbase, ETH chưa tách giao dịch lỗi; không đại diện toàn thị trường/L2 |
| C04 / Q04: Có xác định được giá trị chuyển USD không? | `network-daily.csv`: N02, missing_reason, access_evidence_source_ids | `network-monthly.csv`/`network-yearly.csv`: N02 giữ tổng trống khi cả kỳ thiếu; bảng tình trạng đếm ngày có giá trị, không điền 0 | Bảng bằng chứng Bitcoin/Ethereum, cả kỳ; không vẽ đường rỗng | USD; Community CSV/API không có trường/quyền metric đã kiểm tra. PriceUSD, TVL, flow/volume sàn không thay thế giá trị chuyển |
| C05 / Q05: TVL bốn mạng thay đổi thế nào? | `tvl-daily.csv`: date, observed_at, network, tvl_usd, tvl_config, source_id | `tvl-monthly.csv`: đúng snapshot gắn ngày cuối tháng, không cộng ngày/không lấy gần nhất | Bốn đường trên cùng trục tuyến tính, giữ NaN tháng thiếu để đường đứt | Tỷ USD, cuối tháng 2021–2025; Solana thiếu mốc 01–02/2021, dữ liệu bắt đầu 17/03. Mốc nguồn 00:00 UTC, không phải 23:59:59; loại liquid staking/double counted theo endpoint |
| C06 / Q05: TVL ngày 31/12/2025 trong nhóm ra sao? | `tvl-daily.csv`: date, network, tvl_usd, source_id, tvl_config | `tvl-year-end.csv`: đúng ngày cuối năm; tỷ trọng chỉ khi đủ bốn mạng cùng mốc và tổng dương | Thanh ngang xếp theo TVL 31/12/2025; nhãn số USD và tỷ trọng trong nhóm | Tỷ USD, % trong bốn mạng đã chọn; không phải thị phần DeFi toàn cầu. Tăng trưởng TVL nếu báo cáo dùng mốc liền năm, không dùng tổng ngày |
| C07 / Q06: Smart Contract có chức năng nào? | `smart-contract-cases.csv`: function_group, project, network, evidence_date, mechanism, deployment_status, source_id/companion | Dùng bảng sạch nguyên trạng, ánh xạ nhãn chức năng tiếng Việt; thêm hàng tình trạng cho NFT và truy xuất chuỗi cung ứng thiếu ví dụ đủ bằng chứng | Ma trận sáu nhóm chức năng – ví dụ – mạng/mốc – giới hạn/nguồn | Định tính, sự kiện triển khai trong 2021–2025; không khẳng định đang vận hành vào 2026, không dùng số ví dụ đo phổ biến. Mạng GHO chưa xác minh theo entry dẫn |
| C08 / Q07: Ba ngành có tỷ lệ áp dụng đủ so sánh không? | `adoption-evidence.csv`: sector, data_year, percentage, sample_n, question/sector_sample_n, state_original, comparison_status, source_id | `adoption-summary.csv`: giữ từng khảo sát/trạng thái và 15 ô thiếu; không gộp mẫu hoặc suy số đếm | Bảng bằng chứng: ba ngành chưa đủ tỷ lệ, tách bốn trạng thái Economist đa ngành làm bối cảnh | %, năm trạng thái 2023/dự định 2024, xuất bản 2024, N toàn khảo sát 3.500; N câu hỏi/ngành chưa rõ. Không lấy mẫu đa ngành làm logistics; không xếp hạng ngành hoặc dùng pie chart |

## Quy tắc tổng hợp và nguồn

- Lưu lượng N01/N02: tổng phần có quan sát bằng `sum(min_count=1)`. `value` của tổng kỳ
  chỉ có khi đủ ngày; giữ riêng `observed_total` để không mất dữ liệu phần quan sát.
  Số 0 có bằng chứng vẫn là 0. Năm nhuận 2024 có 366 ngày. Giá/vốn hóa không cộng như lưu lượng.
- Vốn hóa: bổ sung `marketcap-year-end.csv` đúng 31/12, giữ nguồn và timestamp để phục vụ
  đối soát, không đưa thêm hình ngoài C01–C08. Giá USD chỉ là đầu vào bổ trợ, không thay N02.
- Mỗi kết quả có nguồn hoặc danh sách source_id, đơn vị, kỳ, phương pháp, trạng thái/độ phủ.
  Tăng trưởng chỉ qua hai năm liền nhau, đủ điều kiện và mẫu số dương; không tạo tăng trưởng
  dApp từ các kỳ khác mẫu/YTD. Dự án đa mạng nếu tương lai có ID phải khử trùng theo ID nguồn.
- Không bỏ khoảng thiếu trước khi vẽ đường; NaN phải giữ vị trí thời gian. Bảng thiếu ghi
  “chưa đủ dữ liệu”, không dùng dấu 0 thay. C01/C04/C07/C08 là PNG bảng chứng cứ có nội dung,
  đồng thời xuất bảng Markdown để giữ liên kết nguồn đọc được trong báo cáo/notebook.

## Hình thức và nghiệm thu

Xuất một PNG chính thức/mã Cxx, tối thiểu 200 dpi; nền trắng, DejaVu Sans, BTC cam,
Ethereum xanh lam, BNB vàng sẫm, Solana xanh ngọc, Polygon tím; kết hợp kiểu nét/nhãn.
Nguồn, kỳ, phạm vi và giới hạn xuất hiện ngay dưới mỗi hình/bảng. Mã nguồn dài được dẫn qua
danh mục nguồn và bảng bằng chứng đi kèm, không ép vào nhãn nhỏ không đọc được.

Mở từng hình ở kích thước đọc thông thường, kiểm tra chữ Việt, nhãn/nguồn không chồng,
đơn vị đúng, C03 chung thang y, C05 không nối khoảng thiếu. C02 chỉ mô tả từng mẫu trong kỳ,
không suy tỷ lệ doanh nghiệp. Không dùng trục kép, 3D hoặc so sánh tỷ lệ khác phương pháp.
Đủ Q01–Q07 qua C01–C08; mọi thiết kế trỏ đầu vào có thật hoặc bảng thiếu có bằng chứng.
