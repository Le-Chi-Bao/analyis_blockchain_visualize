# Từ điển chỉ tiêu

Phiên bản định nghĩa T01, 15/12/2026; dùng cùng [brief](research-brief.md).
Các lựa chọn ban đầu được chốt ở T01 khi nguồn còn là đề xuất. Trạng thái xác minh và
độ phủ sau T03–T06 nằm tại [báo cáo độ phủ](data-coverage.md); không lấy danh sách đề xuất
làm bằng chứng dữ liệu đủ kỳ. Bổ sung định nghĩa theo dữ liệu thực tế được ghi riêng dưới đây.

## Quy ước chung

- Kỳ ngày UTC là [00:00:00, 00:00:00 ngày kế tiếp); kỳ năm là năm dương lịch.
  Nếu nguồn dùng ngày chốt khác, giữ dấu thời gian và ghi khác biệt, không tự gán UTC.
- Lưu số gốc ở độ chính xác nguồn; chỉ làm tròn khi trình bày. USD danh nghĩa,
  chưa điều chỉnh lạm phát. Chuyển đơn vị hiển thị phải công khai hệ số.
- Dữ liệu ngày: phải có đủ tập ngày trong kỳ và một giá trị hợp lệ/ngày/đối tượng
  để gọi là tổng đầy đủ. Ngày trùng phải giải quyết theo nguồn trước khi cộng.
  `coverage = số ngày có quan sát hợp lệ / số ngày lịch của kỳ`; không mặc định ngày thiếu là 0.
- Với snapshot cuối tháng/năm, chọn quan sát cuối ngày UTC cuối kỳ theo quy ước nguồn
  đã xác minh. Ghi timestamp thực; nếu chỉ có bản ghi ngày, ghi rõ độ phân giải ngày.
  Thiếu mốc cuối kỳ thì để trống, không mang giá trị ngày khác sang.
- Dữ liệu thiếu: số để trống kèm `missing_reason`; dùng trạng thái trong brief.
  Không tính tỷ trọng hoặc tăng trưởng khi thiếu đầu vào. Mẫu số bằng 0 thì không xác định.
- Tăng trưởng nếu cần: `100 × (x_t / x_(t-1) − 1)` (%), chỉ khi hai kỳ đầy đủ,
  cùng định nghĩa và mẫu số dương; không coi biến động danh mục do đổi nguồn là tăng trưởng thực.

## Dự án — Q01, Q02

| ID / chỉ tiêu | Định nghĩa và đối tượng | Đơn vị / tần suất đầu vào | Phép tổng hợp | Nguồn đề xuất | Giới hạn và khi thiếu |
|---|---|---|---|---|---|
| P01 — Số dự án đang theo dõi | Số ID dự án duy nhất hiện diện trong phạm vi danh mục tại timestamp; phải nêu quy tắc giữ dự án ngừng hoạt động | Dự án; snapshot có ngày | `count(distinct project_id)` tại cuối năm nếu có snapshot lịch sử hợp lệ; không cộng qua thời gian | Danh mục protocol DefiLlama, kho phiên bản hoặc snapshot lịch sử của chính danh mục | Danh mục protocol chỉ đại diện phạm vi DeFi của nguồn; ID protocol chưa chắc là doanh nghiệp. Danh mục hiện tại không dựng được P01 các năm trước; thiếu snapshot thì ghi thiếu |
| P02 — Dự án mới được ghi nhận | ID lần đầu xuất hiện trong lịch sử ghi nhận của cùng nguồn; cần ngày thêm đáng tin cậy | Dự án; sự kiện có ngày | Đếm ID có `first_recorded_at` thuộc năm; đa mạng một ID đếm một lần | Lịch sử thay đổi danh mục/kho phiên bản nguồn dự án | Cần kiểm soát đổi ID, import hàng loạt và điểm bắt đầu lưu trữ; ngày snapshot đầu tiên thấy ID chưa chắc ngày thêm. Không có bằng chứng lần đầu thì để trống |
| P03 — Dự án ra mắt | ID có ngày ra mắt sản phẩm/mạng được xác nhận; lưu loại mốc, không trộn ngày thành lập công ty | Dự án; sự kiện có ngày | Đếm ID theo năm ra mắt trong mẫu có bằng chứng; ghi cả số ID biết/không biết ngày | Tài liệu chính thức, thông báo ra mắt hoặc bản lưu có ngày của từng dự án | Không suy từ ngày token niêm yết hoặc ngày nguồn thêm. Chỉ gọi là số ra mắt trong mẫu có bằng chứng; ngày thiếu để trống |
| P04 — Cơ cấu lĩnh vực dự án | Số ID theo nhãn ngành tại cùng snapshot P01 và cùng mẫu; nhãn phải có bảng ánh xạ từ nhãn gốc | Dự án và %; snapshot | `n_c = count(distinct ID có nhãn c)`; `share_c = 100 × n_c / N`, N là tất cả ID hợp lệ trong snapshot, kể cả thiếu nhãn; công bố số thiếu nhãn | Nhãn của danh mục đã chọn và tài liệu phân loại nguồn | Đa nhãn khiến tổng tỷ trọng có thể vượt 100%; không chia cho tổng lượt nhãn. Không có lịch sử nhãn thì không gán nhãn hiện tại cho các năm cũ |

Đơn vị phân tích dự án phải được chốt bằng tiêu chí chọn danh mục ở T05. Nếu nguồn chỉ
có protocol, giữ nhãn “dự án/protocol trong danh mục nguồn”, không gọi là mọi dự án Blockchain.

## Hoạt động mạng — Q03, Q04

| ID / chỉ tiêu | Định nghĩa và đối tượng | Đơn vị / tần suất đầu vào | Phép tổng hợp | Nguồn đề xuất | Giới hạn và khi thiếu |
|---|---|---|---|---|---|
| N01 — Số giao dịch | BTC: giao dịch xác nhận on-chain, làm rõ loại trừ coinbase. ETH: giao dịch cấp cao nhất đã đưa vào block; ưu tiên tập thành công nếu nguồn có trạng thái, giữ riêng tổng gồm lỗi nếu không tách được | Giao dịch/ngày; riêng BTC, ETH | Cộng ngày đủ phủ thành tổng tháng/năm; không cộng internal calls thành giao dịch cấp cao nhất | Coin Metrics Community (trường đếm giao dịch cần kiểm tra); dữ liệu blockchain/explorer chính thức tương ứng | ETH gồm lỗi phải được đặt tên khác tập thành công, không trình bày như cùng định nghĩa. Không bao gồm L2 và không đại diện toàn thị trường. Thiếu ngày thì chỉ báo tổng phần quan sát và độ phủ |
| N02 — Giá trị chuyển tài sản gốc | Giá trị BTC hoặc ETH chuyển on-chain quy USD; ưu tiên chuỗi đã điều chỉnh theo phương pháp nguồn, ghi rõ đã/không loại self-transfer, BTC change và ETH internal transfers | USD/ngày; từng mạng, từng phiên bản phương pháp | Cộng giá trị ngày để có lưu lượng tháng/năm đầy đủ; nếu chỉ có đơn vị gốc, `USD_d = native_d × price_USD_d` theo giá tham chiếu ngày cùng nguồn đã chốt | Coin Metrics Community (chuỗi transfer value USD và tài liệu phương pháp cần kiểm tra); nguồn on-chain công khai tương đương | Đây là giá trị chuyển gộp/điều chỉnh theo nguồn, không phải doanh thu, giá trị kinh tế ròng hay volume sàn; không bao gồm mọi token. Không trộn chuỗi gộp với chuỗi điều chỉnh; thiếu giá hoặc giá trị ngày thì USD ngày đó thiếu |

Nếu nguồn N01 không tách ETH thành công, T03 phải lưu rõ tên metric và định nghĩa thực tế;
không đổi tên tổng giao dịch thành “thành công”. Với N02, T03 ghi metric gốc, phạm vi tài sản,
cách điều chỉnh và cách định giá; không tự suy diễn cùng nhãn USD là cùng phương pháp.
Không lấy tổng hai mạng để suy rộng quy mô toàn cầu.

## Quy mô DeFi — Q05

| ID / chỉ tiêu | Định nghĩa và đối tượng | Đơn vị / tần suất đầu vào | Phép tổng hợp | Nguồn đề xuất | Giới hạn và khi thiếu |
|---|---|---|---|---|---|
| D01 — TVL theo mạng | Giá trị USD tài sản khóa trong các protocol được nguồn ghi nhận trên Ethereum, BNB Smart Chain, Solana, Polygon PoS; lưu ID mạng và quy tắc thành phần | USD tại thời điểm; chuỗi snapshot ngày | Lấy mốc cuối tháng/cuối năm; không cộng TVL ngày; dùng cùng thiết lập bao gồm/loại trừ staking, borrowed, pool2 và double count theo khả năng nguồn | Lịch sử TVL theo chain của DefiLlama và tài liệu phương pháp | TVL chịu tác động giá tài sản, không phải giá trị chuyển trong kỳ hoặc số người dùng. Phải xác minh cấu hình và hồi tố dữ liệu; thiếu ngày mốc thì để trống |
| D02 — Tỷ trọng TVL trong nhóm | TVL một mạng chia tổng TVL bốn mạng đã chọn, cùng timestamp/quy ước | % tại thời điểm; cùng D01 | `100 × TVL_i / sum(TVL_4)`; chỉ tính khi đủ cả bốn giá trị hợp lệ, tổng dương | Dẫn xuất D01, không phải nguồn độc lập | Chỉ là cơ cấu trong nhóm, không phải thị phần DeFi toàn cầu hay mức phổ biến mọi ứng dụng. Tổng bốn tỷ trọng xấp xỉ 100% sau làm tròn; thiếu một mạng thì cả bộ tỷ trọng thiếu |

## Chức năng Smart Contract — Q06

| ID / bằng chứng | Định nghĩa và đối tượng | Đơn vị / tần suất | Phương pháp tổng hợp | Nguồn đề xuất | Giới hạn và khi thiếu |
|---|---|---|---|---|---|
| S01 — Ma trận chức năng và trường hợp | Một trường hợp ứng dụng có nguồn mô tả cơ chế hợp đồng và bằng chứng hoạt động trong 2021–2025; lưu nhóm chức năng, dự án, mạng, thời điểm và trích dẫn | Định tính, một bản ghi/trường hợp/nhóm chức năng; theo thời điểm bằng chứng | Mã hóa đa nhãn theo khung của brief; mô tả vai trò, đầu vào/đầu ra và điểm phụ thuộc ngoài chuỗi | Tài liệu kỹ thuật dự án, hợp đồng xác minh trên explorer, báo cáo triển khai có ngày | Không tính tỷ lệ phổ biến từ mẫu ví dụ; một địa chỉ không tương đương một dự án. Tài liệu hiện tại không chứng minh hoạt động trước 2026. Thiếu bằng chứng trong kỳ thì ghi chưa xác minh, không đưa vào ví dụ đã xác nhận |

## Doanh nghiệp áp dụng — Q07

| ID / chỉ tiêu | Định nghĩa và đối tượng | Đơn vị / tần suất đầu vào | Phép tổng hợp | Nguồn đề xuất | Giới hạn và khi thiếu |
|---|---|---|---|---|---|
| E01 — Tỷ lệ theo trạng thái áp dụng | Tỷ lệ đơn vị khảo sát thuộc tài chính, logistics hoặc chuỗi cung ứng được báo cáo ở một trạng thái: đang vận hành, thử nghiệm, đang phát triển, dự định; giữ nguyên câu hỏi và thuật ngữ gốc | % theo ngành × khảo sát × kỳ khảo sát × trạng thái; không bắt buộc hằng năm | Nếu có số đếm: `100 × n_trạng_thái / N_hợp_lệ_câu_hỏi_ngành`; nếu tỷ lệ có trọng số, giữ tỷ lệ và phương pháp công bố, không suy ngược n bằng tỷ lệ × N | Báo cáo khảo sát gốc của tổ chức nghiên cứu, hiệp hội ngành, Deloitte hoặc PwC; kiểm tra từng báo cáo | “Đã áp dụng” chỉ gắn vận hành khi câu hỏi chứng minh; không tự cộng trạng thái, không coi dự định là áp dụng. Thiếu mẫu số ngành hoặc câu hỏi thì ghi giới hạn/không đủ so sánh; thiếu tỷ lệ thì để trống |
| E02 — Hồ sơ mẫu khảo sát | Cỡ mẫu toàn bộ và theo ngành, đơn vị trả lời, quốc gia, ngày thực địa, năm xuất bản, câu hỏi, trọng số, cách chọn mẫu và trạng thái gốc | Đơn vị trả lời và metadata; mỗi khảo sát/kỳ | Giữ riêng n toàn mẫu và n hợp lệ từng câu hỏi/ngành; không cộng khảo sát để suy ra tỷ lệ chung | Phụ lục phương pháp và bảng gốc đi cùng E01 | Không coi cỡ mẫu toàn khảo sát là mẫu số ngành; mẫu không xác suất không tự suy ra sai số đại diện toàn cầu. Metadata chưa công bố để trống và nêu tác động |

Chỉ ánh xạ trạng thái gốc sang bốn trạng thái khi nghĩa đủ rõ; nhóm gộp như “pilot or production”
phải giữ thành nhóm gộp, không tách số. Mẫu logistics và chuỗi cung ứng có thể trùng nhau.
Tỷ lệ khác năm, địa lý, mẫu hoặc câu hỏi được trình bày thành bằng chứng riêng, không xếp hạng
ngành như một thí nghiệm chung. Case study có thể bổ sung S01 hoặc mô tả định tính,
không thay thế E01 và không tạo mẫu số khảo sát.

## Hợp đồng truy xuất và kiểm tra cho bên nhận

Các trường logic tối thiểu sau được T02–T06 triển khai theo định dạng phù hợp, chưa phải
cam kết file dữ liệu đã có: `metric_id`, `entity_id`, `period_start`, `period_end` hoặc
`observed_at`, `value`, `unit`, `source_id`, `source_metric`, `retrieved_at`,
`raw_path`, `method`, `status`, `missing_reason`. `source_id` phải dẫn đến URL nguồn,
phiên bản, cách lấy và vị trí bằng chứng (trang/bảng/trường). Với S01/E02 dùng trường
văn bản phù hợp thay vì ép mọi bằng chứng thành `value` số.

T03–T06 xác minh nguồn và ghi độ phủ thực tế; T07 kiểm tra ID trùng, ngày/đơn vị, thiếu,
giá trị âm bất hợp lý và thay đổi định nghĩa. T09 giữ bảng dẫn xuất truy về các dòng đầu vào,
công thức và coverage. P04 kiểm tra số đếm mỗi ngành ≤ N; D02 kiểm tra đủ bốn mạng;
E01 kiểm tra 0–100%, đúng mẫu số và không tự cộng nhóm chồng lấn.
Mọi thay đổi làm khác nghĩa chỉ tiêu phải ghi quyết định mới và cập nhật định nghĩa trước phân tích.

## Đối chiếu thực tế T03–T06

- D11: bổ sung **P04_approved** cho tỷ trọng dApp mới được duyệt trong kỳ DappRadar,
  đơn vị %, đối tượng là toàn bộ dApp được duyệt theo phân loại nguồn; đầu vào theo năm/YTD.
  Giữ tỷ lệ nguồn công bố và mẫu số kỳ tương ứng nếu biết, không suy ngược số đếm từ tỷ lệ
  làm tròn; không cộng nhãn khi chưa chứng minh loại trừ nhau. Khác P04 cơ cấu tổng snapshot,
  không thay thế P04. Dữ liệu 2022 YTD không gọi là cả năm; 2023–2024 không mặc định cùng panel.
- D12: N01 thực tế dùng TxCnt (BTC loại coinbase; ETH là tổng được ghi on-chain, chưa tách
  thành công). N02 thiếu ở Community CSV/API đã kiểm tra; giữ thiếu và lý do. Định nghĩa
  N02 vẫn giữ nguyên cho lần bổ sung nguồn phù hợp, không đổi thành flow sàn hoặc TVL.
- D13: snapshot TVL gắn ngày nguồn ở 00:00 UTC. Quy tắc cuối kỳ là quan sát **gắn ngày cuối
  tháng/năm** theo dữ liệu ngày của nguồn, lưu timestamp thực; không diễn giải là 23:59:59.
  Không dùng ngày gần nhất khi ngày cuối kỳ thiếu. Tài liệu endpoint xác nhận loại liquid staking
  và double counted TVL; không suy thêm cấu hình thành phần không được nêu.
- D14: bằng chứng đa ngành Economist chỉ làm bối cảnh; giữ mẫu toàn khảo sát riêng với mẫu
  câu hỏi/ngành (chưa biết thì trống). Không dùng làm E01 của riêng tài chính, logistics hoặc
  chuỗi cung ứng. Metadata sàng lọc từ web được đánh dấu ghi tay, không coi challenge page là bài thật.
