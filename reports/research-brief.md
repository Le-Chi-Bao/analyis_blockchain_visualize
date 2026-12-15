# Brief nghiên cứu Blockchain và tài sản số

Ngày chốt định nghĩa: 15/12/2026. Đầu ra T01, theo D01–D05 tại
[trạng thái dự án](../docs/project-status.md) và [stage 01](../docs/stages/01-problem-definition.md).
Đây là thiết kế nghiên cứu chốt tại T01; dữ liệu và độ phủ xác minh sau đó được ghi riêng
trong [báo cáo độ phủ](data-coverage.md).
Định nghĩa đo lường chi tiết nằm trong [từ điển chỉ tiêu](metric-dictionary.md).

## Mục tiêu và phạm vi

Mô tả sự phát triển của Blockchain và tài sản số trên phạm vi toàn cầu trong
01/01/2021–31/12/2025 bằng Python, với dữ liệu có nguồn, notebook tái chạy,
biểu đồ và báo cáo tiếng Việt. Ngày truy cập năm 2026 không mở rộng kỳ nghiên cứu.
“Toàn cầu” là phạm vi tìm bằng chứng, không khẳng định mẫu đã bao phủ mọi dự án,
doanh nghiệp hay mạng trên thế giới. Không nhằm chứng minh quan hệ nhân quả hoặc dự báo đầu tư.

- Hoạt động mạng: Bitcoin và Ethereum; dùng nhãn BTC/ETH trong bảng nếu cần.
- DeFi: Ethereum, BNB Smart Chain, Solana, Polygon PoS.
- Dự án: đơn vị theo mã nhận diện của danh mục nguồn đã chọn, không phải token.
- Doanh nghiệp: đơn vị trả lời và ngành theo từng khảo sát; phải ghi rõ nếu người trả lời
  là cá nhân đại diện doanh nghiệp và không chứng minh được một người/một doanh nghiệp.
- Thời gian chuẩn UTC, tiền tệ USD. Các nguồn năm tài chính hoặc múi giờ khác phải ghi rõ;
  không tự coi là cùng năm dương lịch UTC khi chưa chuyển đổi được.

## Bảy câu hỏi nghiên cứu

| Mã | Nội dung và câu hỏi | Chỉ tiêu / bằng chứng | Cách trình bày dự kiến và phương án thiếu dữ liệu |
|---|---|---|---|
| Q01 | Số dự án trong phạm vi nguồn theo dõi thay đổi ra sao qua 2021–2025? | P01 số đang theo dõi, P02 số mới ghi nhận, P03 số ra mắt có bằng chứng | Chuỗi năm khi có lịch sử phù hợp; nếu chỉ có danh mục hiện tại, chỉ mô tả snapshot có ngày, không dựng lịch sử |
| Q02 | Các dự án có bằng chứng trong kỳ thuộc lĩnh vực nào? | P04 số và tỷ trọng dự án theo nhãn ngành | Biểu đồ thanh theo snapshot hợp lệ; đa nhãn có thể vượt 100%; không suy thành tỷ lệ doanh nghiệp áp dụng |
| Q03 | Số giao dịch BTC/ETH biến động như thế nào? | N01 giao dịch on-chain theo định nghĩa từng mạng; TxCnt ETH chưa tách thành công | Chuỗi thời gian và tổng năm, tách mạng; khoảng thiếu để trống; giữ khác biệt định nghĩa trong chú thích |
| Q04 | Giá trị tài sản gốc được chuyển trên BTC/ETH thay đổi ra sao? | N02 giá trị chuyển USD theo phương pháp nguồn | Chuỗi và tổng năm riêng từng mạng nếu đủ ngày; không dùng TVL hoặc khối lượng trên sàn thay thế |
| Q05 | Quy mô DeFi của bốn mạng được chọn thay đổi ra sao? | D01 TVL cuối tháng/năm; D02 tỷ trọng trong nhóm bốn mạng | Đường thời gian, bảng mốc cuối năm; thiếu mốc thì ghi thiếu, không tự chọn ngày gần nhất |
| Q06 | Smart Contract phục vụ những chức năng nào trong kỳ? | S01 ma trận nhóm chức năng–trường hợp, kèm nguồn và thời điểm hoạt động | Bảng ví dụ có bằng chứng; không đếm ví dụ thành mức phổ biến hoặc coi mọi giao dịch là tương tác hợp đồng |
| Q07 | Bằng chứng nào cho thấy doanh nghiệp tài chính, logistics và chuỗi cung ứng áp dụng Blockchain? | E01 tỷ lệ theo trạng thái triển khai; E02 cỡ mẫu, câu hỏi và phương pháp | Các ô/bảng theo khảo sát, năm và ngành; thiếu tỷ lệ thì ghi thiếu và tách ví dụ định tính, không ước lượng tỷ lệ |

Thiết kế hình trên là định hướng; T08 chỉ chốt biểu đồ sau khi kiểm tra độ phủ dữ liệu T07.

## Lựa chọn phương pháp

1. Giữ nguyên ID nguồn, định nghĩa, phiên bản và kỳ dữ liệu. Dự án đa mạng chỉ đếm một lần
   trong tổng danh mục; nhãn mạng/ngành là quan hệ nhiều–nhiều. Không cộng nhiều danh mục
   nếu chưa có bảng đối chiếu ID và quy tắc khử trùng lặp.
2. Tách ngày nguồn lần đầu ghi nhận, ngày ra mắt và trạng thái còn trong danh mục.
   Ngày thêm vào danh mục không chứng minh ngày dự án bắt đầu hoạt động.
3. Với lưu lượng giao dịch, tổng hợp từ ngày lên tháng/năm; với TVL và số đang theo dõi,
   dùng snapshot tại mốc. Không cộng các snapshot thành lưu lượng.
4. BTC có đầu ra trả lại và chuyển nội bộ; ETH có giao dịch lỗi, chuyển nội bộ và token.
   Phải giữ định nghĩa nguồn; không gộp hai mạng thành “tổng thị trường”.
5. Chỉ so sánh tỷ lệ khảo sát nếu câu hỏi, trạng thái, mẫu và phương pháp tương thích.
   Tách đang vận hành, thử nghiệm, đang phát triển, dự định; ngành logistics có thể
   chồng lấn chuỗi cung ứng. Không mặc định các ngành hoặc trạng thái cộng thành 100%.
6. Nhóm chức năng Smart Contract ban đầu: giao dịch/hoán đổi, cho vay, stablecoin/thanh toán,
   tài sản số/NFT, quản trị DAO, truy xuất/chứng thực chuỗi cung ứng. Đây là khung mã hóa,
   chưa phải kết luận nhóm nào phổ biến; một trường hợp có thể mang nhiều nhãn.

## Bằng chứng và xử lý khoảng trống

T03–T06 sẽ đánh giá các nguồn đề xuất trong từ điển. Mọi số phân tích phải truy được tới
file gốc, URL, ngày truy cập, kỳ quan sát, trường gốc và công thức. Lưu bản tải nguyên vẹn
trong `data/raw/`; đường dẫn này chưa có dữ liệu ở T01. Báo cáo xuất bản sau 2025 được
dùng nếu xác định rõ bằng chứng mô tả kỳ 2021–2025; không lấy trạng thái hiện tại làm trạng thái lịch sử.

Phân biệt `observed` (có quan sát), `missing` (thiếu quan sát), `not_comparable`
(không đủ điều kiện so sánh), `not_applicable` (không áp dụng). Giá trị số của ba trạng thái
sau để trống, kèm lý do. Số 0 chỉ hợp lệ khi nguồn xác nhận 0; không nội suy, kéo giá trị
snapshot sang năm khác hoặc thay thiếu bằng dữ liệu mô phỏng. Tổng kỳ thiếu ngày không
được gắn nhãn tổng kỳ đầy đủ; giữ riêng tổng phần quan sát và tỷ lệ phủ.

## Bàn giao và điều kiện đạt

T01 đạt khi đủ Q01–Q07 và mỗi chỉ tiêu có định nghĩa, đơn vị, đối tượng, tần suất,
phép tổng hợp, nguồn đề xuất, giới hạn và phương án thiếu. Không đòi hỏi nguồn đã tải ở T01.
T02 tiếp nhận hai tài liệu này để chuẩn bị môi trường; không cần khóa API để chốt định nghĩa.
T03–T06 phải báo lại nếu nguồn không đáp ứng định nghĩa, thay vì âm thầm đổi thước đo.
T07 kiểm tra chất lượng; T08 đối chiếu câu hỏi và độ phủ; T09 triển khai công thức;
T10–T12 đưa giới hạn vào hình và báo cáo. Phiên T01 dừng trước cài đặt hoặc thu thập.
