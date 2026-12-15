# Độ phủ dữ liệu và giới hạn nguồn

Kỳ nghiên cứu 2021–2025; ngày truy cập 15/12/2026. Chi tiết đường dẫn, timestamp UTC,
URL, hash và quyền sử dụng nằm trong [danh mục nguồn](../data/processed/source-registry.csv).
Chuỗi lịch sử được truy xuất năm 2026, có thể phản ánh hồi tố/chỉnh sửa của nhà cung cấp;
không trình bày là bộ dữ liệu mà người dùng đã biết tại cuối năm 2025.
[Kiểm kê tự động](collection-inventory.md) và `reports/collection-checks.json` giữ kết quả
đọc lại file và mẫu đầu/giữa/cuối. Không suy từ ngày truy cập ra kỳ dữ liệu.

## T03 — BTC/ETH

CSV công khai Coin Metrics đã tải nguyên trạng. TxCnt, PriceUSD và CapMrktCurUSD
của cả BTC và ETH có đủ 1.826/1.826 ngày 01/01/2021–31/12/2025, không trùng ngày trong kỳ.
Giấy phép trong bản tải LICENSE: CC BY-NC 4.0; ghi nguồn Coin Metrics, dùng cho nghiên cứu môn học.

- N01 dùng TxCnt: giao dịch on-chain, BTC loại coinbase theo tài liệu chính thức tải kèm.
  ETH không có cờ thành công trong CSV này; giữ nhãn tổng giao dịch, không gọi là giao dịch
  thành công hoặc số lần tương tác Smart Contract.
- N02 thiếu toàn kỳ ở nguồn công khai đã chọn: không có cột TxTfrValAdjUSD hoặc
  TxTfrValAdjNtv trong cả hai CSV. Đã kiểm tra thêm TxTfrValUSD và TxTfrValNtv qua
  Community API từng tài sản; cả tám phản hồi HTTP 403 nêu metric không có với quyền
  được cung cấp. Phản hồi nguyên bản được lưu trong `data/raw/access_checks/` và registry.
  Đây là giới hạn cấp Community đã xác nhận, không phải timeout chưa giải quyết.
- Đã kiểm tra lịch sử GitHub theo path BTC: không có commit trước 05/01/2026;
  bản cổ nhất tìm được 26/03/2026 cũng không có các cột giá trị chuyển. Không dựng chuỗi
  từ dữ liệu sàn, flow sàn hoặc TVL. Chưa có nguồn thay thế đủ định nghĩa.
- Không tính USD xấp xỉ vì thiếu cả giá trị chuyển đơn vị gốc; giá USD đơn độc không đủ.
  Giữ N02 trống có lý do ở bước làm sạch. Muốn bổ sung cần nguồn khác cùng định nghĩa hoặc
  quyền Coin Metrics phù hợp; không yêu cầu mua gói để hoàn thành phạm vi công khai đã chốt.

Tài liệu metric đã lưu nguyên bản từ kho chính thức `coinmetrics/docs-website`:
TxCnt, TxTfrValAdjUSD, TxTfrValAdjNtv. Chỉ tiêu adjusted áp dụng heuristic khác giữa
UTXO và account; không suy thành giá trị kinh tế ròng hay tổng mọi token.

## T04 — TVL

Đã tải lịch sử theo slug Ethereum, BSC, Solana, Polygon và `/v2/chains` để đối chiếu.
Chain ID EVM tương ứng Ethereum=1, BSC=56, Polygon=137; Solana không có EVM chain ID.
Ethereum/BSC/Polygon có 1.826 ngày, Solana có 1.751 ngày từ 17/03/2021,
thiếu 75 ngày đầu kỳ. Không có trùng ngày; cả bốn có quan sát 31/12/2025.
Mẫu đầu/giữa/cuối và hash đã kiểm tra tự động.

Tài liệu API chính thức ghi endpoint lịch sử mặc định loại liquid staking và double counted TVL.
Không suy thêm borrowed/pool2 được cấu hình thế nào nếu tài liệu endpoint không nêu rõ;
giữ cùng endpoint/cách lấy cho cả bốn mạng. Đơn vị USD. Timestamp trong kỳ là 00:00 UTC:
mốc cuối tháng/năm là **snapshot gắn ngày cuối kỳ của nguồn**, không phải quan sát 23:59:59.
Không cộng TVL ngày. Không tính D02 khi một mạng thiếu tại ngày được chọn.

## T05 — Dự án

Đã lưu và đọc báo cáo DappRadar 2021–2024, index báo cáo chứa các kỳ 2025, trang terms.
Bảng trích 11 quan sát nằm trong `data/raw/project_extract/`, tạo bằng `src/extract_projects.py`.
Các bài được truy cập sau kỳ và ghi cập nhật 08/04/2026; giữ ngày xuất bản gốc riêng.

| Chỉ tiêu | Kỳ và bằng chứng đã có | Giới hạn |
|---|---|---|
| P01 tổng đang theo dõi | Bài 2022 ghi gần 13.000 dApp | Là số xấp xỉ ở thời điểm báo cáo 21/12/2022; giữ giá trị số trống và văn bản gốc, không coi là snapshot 31/12 |
| P02 mới được nguồn duyệt | 2022 tách 5.604 duyệt tay, 1.523 máy; 2023 là 2.985; 2024 là 5.138 | 2022 YTD đến bài 21/12, chưa có ngày chốt dữ liệu; không gọi đủ năm, không nối như cùng mẫu cố định |
| P03 ra mắt | Chưa có danh mục dự án/ID/ngày ra mắt đủ dùng | Không lấy ngày duyệt hay niêm yết token thay ngày ra mắt; không coi launch phiên bản Uniswap là một dự án mới |
| P04 cơ cấu tổng snapshot | Chưa có mẫu ID/snapshot lịch sử | Không chuyển tỷ trọng UAW hoặc cơ cấu dApp mới thành cơ cấu tổng |
| P04_approved bổ sung | 2022 DeFi 30,5%, Games 18,9%; 2023 NFT collections 25%, Games 21%; 2024 Games 31,1%, DeFi 18,7% | Mẫu là dApp được duyệt trong kỳ, không phải toàn danh mục; mẫu số 2023=2.985, 2024=5.138; 2022 ghi mẫu số bằng mô tả, chưa tính tổng số duyệt ở stage này |

P01/P02/P03/P04 không đủ chuỗi cả năm 2021–2025. Đã tìm trong báo cáo 2021 và index
2025, cùng tìm kiếm `site.dappradar.com 2025 industry report new dapps`; chưa xác định được
số dự án năm 2025 cùng định nghĩa. Đây là phạm vi tìm kiếm thực tế, không khẳng định không
tồn tại mọi nguồn khác. P04_approved chỉ có vài nhóm được công bố trong văn bản; không điền
nhóm còn lại bằng phần dư và không nhân tỷ trọng làm số dự án chính xác khi tỷ lệ đã làm tròn.
Không có dữ liệu cấp ID nên không tạo `projects.csv` hoặc bảng đa mạng giả.

Phạm vi nguồn và nhãn thay đổi (bài 2023 có NFT collections trong mẫu approved dapps);
không gọi các tổng này là tổng dự án Blockchain toàn cầu. Trang terms đã lưu; không suy
giấy phép tái phân phối mở. Chỉ giữ bản nghiên cứu cục bộ và ghi attribution DappRadar.

## T06 — Khảo sát và Smart Contract

Đã tải PDF gốc *Trade in Transition 2024* của Economist Impact/DP World (41 trang),
đối chiếu trang 4 (mẫu 3.500 lãnh đạo đa ngành, sáu khu vực), trang 28 Figure 10 và trang 30.
Đã render và đọc trực quan trang 28 vì thứ tự text trích xuất không tương ứng với chú giải màu.
Tỷ lệ hàng Blockchain theo thứ tự chú giải: dùng trước 2023=28,3%; bắt đầu dùng 2023=30,6%;
dự định 2024=27,5%; không dùng/không định dùng=13,5%. Không tự suy ra số đếm từ phần trăm.
Giữ riêng năm xuất bản 2024 và năm trạng thái sử dụng 2023/dự định 2024.

Đây là mẫu **trade operations đa ngành**, chưa có mẫu số từng câu hỏi, ngành hoặc ngày thực địa
trong phần phương pháp đã kiểm tra. Giữ làm bối cảnh với trạng thái `context_only_not_sector_rate`,
không dùng xếp hạng ba ngành. `adoption-evidence.csv` giữ metadata và cờ này; các ô tỷ lệ
đúng ba ngành vẫn thiếu. Không xem N=3.500 là mẫu số logistics.

| Phạm vi tìm kiếm / nguồn | Kết quả sàng lọc |
|---|---|
| Tài chính: Deloitte 2021 Global Blockchain Survey, thông cáo do Deloitte phát hành trên PRNewswire; tìm báo cáo PDF chính thức | Bài nêu khảo sát 24/03–10/04/2021, 1.280 lãnh đạo/người thực hành, 10 địa bàn. Các tỷ lệ trong bài là niềm tin/cơ hội/khó khăn; nhóm FSI pioneers đã được chọn theo triển khai. Không trích thành tỷ lệ doanh nghiệp FSI đang dùng. PDF chính thức không tải được; thông cáo đọc được qua web tool nên lưu phiếu ghi tay URL/mục, không giả là đã tải PDF |
| Logistics: bài khảo sát gốc ifo 02/08/2024, Đức | Nêu logistics thuộc nhóm có mức ít nhất một phần mười; không có tỷ lệ chính xác/cỡ mẫu ngành/câu hỏi ở bài. Không nhập 10% thành quan sát chính xác. Client requests gặp 406 rồi trang JavaScript challenge; bài thật được đọc bằng web tool, phiếu sàng lọc ghi phương thức này, bản challenge giữ riêng |
| Chuỗi cung ứng: Economist Impact 2024; tìm WEF/supply-chain survey và Ti State of Logistics 2024 | Economist có câu hỏi/mẫu nhưng là đa ngành, giữ bối cảnh; Ti xuất hiện trong tìm kiếm là tỷ lệ đầu tư công nghệ, chưa có mẫu số/định nghĩa triển khai đủ dùng nên không trích tỷ lệ; bài xu hướng không thay khảo sát |

Tìm nguồn trong kỳ 2021–2025 bằng các truy vấn về blockchain survey/adoption/logistics/supply chain
và báo cáo gốc trên. Chưa có chuỗi tỷ lệ riêng từng ngành đủ so sánh qua cả năm; giữ thiếu với
nguyên nhân, không kết luận không doanh nghiệp nào áp dụng. Phiếu sàng lọc ghi tay là bằng chứng
đã đọc qua web tool; không phải HTML nguồn được tải bởi requests.

S01: bốn ví dụ có ngày và nguồn chính thức: Uniswap v3 05/05/2021 (hoán đổi, Ethereum),
Aave V3 Ethereum 27/01/2023 (cho vay), GHO 16/07/2023 (stablecoin), Aave Governance V3
25/12/2023 (quản trị). Hai mốc sau từ changelog chính thức có ghi sự kiện lịch sử;
không coi là bốn quan sát độc lập về mức phổ biến. Chưa xác minh ví dụ Smart Contract trong
kỳ cho nhóm NFT và truy xuất chuỗi cung ứng, giữ khoảng trống; bằng chứng Blockchain đơn thuần
không tự chứng minh dùng Smart Contract. `src/extract_enterprise.py` kiểm tra tên/ngày trong
HTML và tạo bảng trích; các con số PDF được đối chiếu trực quan thủ công trước khi cố định mã trích.

## T07 — Độ phủ sau làm sạch

Đầu vào được chốt tại `reports/input-selection.json`; mỗi CSV sạch có nguồn và phương pháp.
[Nhật ký làm sạch](cleaning-log.md) ghi số hàng trước/sau; `reports/cleaning-checks.json`
và `reports/validation-checks.json` giữ kết quả máy kiểm tra.

| Bảng sạch | Số dòng | Giá trị thiếu / giới hạn |
|---|---|---|
| [network-daily.csv](../data/processed/network-daily.csv) | 14.608 | 3.652 ô N02 thiếu (hai mạng × 1.826 ngày); N01/giá/vốn hóa đủ kỳ |
| [tvl-daily.csv](../data/processed/tvl-daily.csv) | 7.304 | 75 ngày Solana trống, các mạng còn lại đủ kỳ; ngày không có snapshot không mang observed_at giả |
| [project-observations.csv](../data/processed/project-observations.csv) | 11 | Một dòng P01 chỉ văn bản xấp xỉ, giá trị số trống; P04_approved giữ mẫu số/nhãn riêng |
| [adoption-evidence.csv](../data/processed/adoption-evidence.csv) | 19 | 4 dòng khảo sát đa ngành chỉ bối cảnh; 15 ô ngành–năm thiếu có lý do, không đủ xếp hạng ngành |
| [smart-contract-cases.csv](../data/processed/smart-contract-cases.csv) | 4 | Ví dụ có nguồn/ngày; entry GHO không nêu mạng nên giữ chưa xác định theo nguồn dẫn |

Đối chiếu toàn bộ 18.260 ô chuỗi ngày với raw (gồm khoảng thiếu TVL), 30 mẫu đầu/giữa/cuối,
mọi hàng bảng bằng chứng trích và khóa nguồn: đạt. SHA256 toàn bộ 41 bản gốc không đổi.
Tái chạy từ cùng input-selection cho sáu CSV (gồm bảng cờ) có hash giống nhau.
Không có số không đổi được kiểu, số âm/vô hạn hoặc xung đột khóa chưa giải quyết trong kỳ.
Sáu điểm biến động lớn được [gắn cờ](../data/processed/anomaly-flags.csv) để rà soát, giữ nguyên;
cờ theo ngưỡng không chứng minh lỗi dữ liệu và không phải lý do loại điểm.

Tại checkpoint T07 chưa tạo bảng tổng hợp, biểu đồ hoặc notebook. Các bước sau dùng những
giới hạn này; đầu ra hiện tại xem [thiết kế](chart-spec.md), [kiểm tra chuẩn bị](preparation-checks.md)
và [báo cáo](final-report.md).
