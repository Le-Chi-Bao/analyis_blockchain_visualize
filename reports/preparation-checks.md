# Kiểm tra chuẩn bị dữ liệu — T09

Đã đối soát độc lập 260 tổng tháng/năm bằng `math.fsum` và 270 snapshot đúng ngày cuối kỳ: **PASS**.
Đã kiểm tra tăng trưởng theo năm liền nhau, kỳ đầy đủ, cùng nhóm phương pháp/nguồn và mẫu số dương.
Tỷ trọng TVL chỉ có khi đủ bốn mạng, tổng dương; tổng tỷ trọng xấp xỉ 100% trong sai số dấu phẩy động.
Giá trị N02 thiếu cả kỳ vẫn là NaN; 0 có quan sát vẫn là 0. Không gộp nhiều nguồn cho cùng một ngày.

## Trường hợp biên đã thử

- one missing day: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- all missing period: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- true zero: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- leap month: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- leap year: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- missing last day: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- nonadjacent years: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- zero growth baseline: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- zero/missing share denominator: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- incomplete four-chain share: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- multichain project deduplication: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).
- reject token-only input: PASS (mẫu trong bộ nhớ, không đưa vào dữ liệu nghiên cứu).

## Đầu ra và nguồn

| Bảng | Dòng |
|---|---|
| `network-monthly.csv` | 240 |
| `network-yearly.csv` | 20 |
| `tvl-monthly.csv` | 240 |
| `tvl-year-end.csv` | 20 |
| `marketcap-year-end.csv` | 10 |
| `project-summary.csv` | 14 |
| `adoption-summary.csv` | 19 |

Input/output SHA256 và số kiểm tra ở `preparation-manifest.json`, `preparation-validation.json`.
C01/C02 giữ riêng các mẫu/kỳ: 2022 chỉ YTD, số duyệt tay + máy được đánh dấu dẫn xuất, không tính tăng trưởng năm.
P04_approved dùng tỷ lệ công bố, không nhân ngược ra số dự án. P01 xấp xỉ giữ số trống, không giả lập ID.
Bảng adoption-summary giữ nguyên bốn trạng thái đa ngành và 15 ô ngành–năm thiếu; không có tỷ lệ gộp toàn cầu.
TVL là snapshot ngày nguồn 00:00 UTC. Hai mốc tháng Solana 01–02/2021 thiếu, không thay bằng tháng gần nhất.
Dữ liệu sạch đầu vào không thay đổi. Chi tiết giới hạn tại [độ phủ](data-coverage.md).
