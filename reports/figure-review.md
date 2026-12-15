# Kiểm tra hình C01–C08 — T10

Đã chạy `src/visualize.py` từ dữ liệu cục bộ đã qua T09, xuất tám PNG 220 dpi và
tám CSV đầu vào hình trong `outputs/figure-data/`. SHA256, đường dẫn và số dòng được ghi
trong [figure-manifest](figure-manifest.json). Đã kiểm tra kích thước ảnh, DPI và hash: đạt.

## Kiểm tra trực quan

Đã mở đủ tám hình bằng công cụ xem ảnh; sau sửa đã mở lại C03, C05, C06.

| Mã | Hình chính thức | Kết quả đã quan sát |
|---|---|---|
| C01 | [Bảng dự án](../outputs/figures/C01-project-evidence.png) | Chữ Việt/nguồn đọc được; tách YTD, tổng xấp xỉ và mới duyệt; hai năm thiếu không hiện 0 |
| C02 | [Lĩnh vực](../outputs/figures/C02-approved-dapp-sectors.png) | Ba mẫu tách riêng, cùng thang 0–40%; nhãn nhóm và phần trăm không cắt; mẫu số hiện rõ |
| C03 | [Giao dịch](../outputs/figures/C03-network-transactions.png) | Hai ô chung thang y, BTC cam/ETH xanh, nguồn/đơn vị rõ; bỏ tick 2026 ngoài kỳ |
| C04 | [Bảng giá trị chuyển](../outputs/figures/C04-transfer-evidence.png) | Có nội dung thiếu và lý do; 0 ngày có dữ liệu không bị nhầm thành 0 USD; không vẽ đường rỗng |
| C05 | [TVL tháng](../outputs/figures/C05-tvl-monthly.png) | Bốn màu/kiểu nét, thang tuyến tính; giữ thiếu Solana; chú giải đã đưa ngoài vùng dữ liệu để không đè đỉnh 2021 |
| C06 | [TVL so sánh](../outputs/figures/C06-tvl-comparison.png) | Nhãn tỷ USD và % trong nhóm, thứ hạng rõ; chú thích mốc 00:00 và làm tròn; không cắt nhãn |
| C07 | [Ma trận chức năng](../outputs/figures/C07-smart-contract-evidence.png) | Sáu nhóm có ví dụ/tình trạng, bốn mốc lịch sử; nguồn tra cứu được, không coi thiếu ví dụ là không có ứng dụng |
| C08 | [Bảng doanh nghiệp](../outputs/figures/C08-adoption-evidence.png) | Tách ba ngành thiếu với mẫu đa ngành; bốn tỷ lệ bối cảnh có trạng thái riêng, N toàn mẫu và giới hạn rõ |

## Đối chiếu nội dung và sửa chữa

- C01/C02 đọc từ `project-summary.csv`; 2022 YTD là 5.604 + 1.523, mẫu số 7.127 dẫn xuất;
  2023/2024 và các tỷ lệ giữ đúng quan sát nguồn. Không tính tăng trưởng khác mẫu.
- C03 dùng đủ 120 tổng tháng N01; nhãn tháng 12/2025 khớp bảng tháng. Không dùng N02 trống.
- C05 dùng 240 snapshot tháng, trong đó hai mốc Solana đầu 2021 thiếu; NaN giữ trong dãy vẽ.
  C06 dùng đúng bốn dòng 31/12/2025, chia cùng tổng nhóm; không phải thị phần toàn cầu.
- C07/C08 giữ nguồn từ bảng sạch và đối chiếu với bảng trích đã xác minh T06/T07;
  [bảng Markdown](evidence-tables.md) cung cấp mã nguồn/URL để báo cáo và notebook dẫn trực tiếp.
- Lần vẽ đầu có cảnh báo font semibold được thay bằng bold; đã đặt bold rõ ràng và chạy lại.
  Tick 2026 do autoscale và chú giải TVL gần đường đỉnh đã được sửa; ảnh mới đã mở lại.

Không có lỗi chữ/nhãn/chú giải còn biết sau kiểm tra. Độ lớn/giới hạn dữ liệu giữ theo
[thiết kế](chart-spec.md) và [độ phủ](data-coverage.md). T11 đưa đủ C01–C08 và bảng liên kết vào báo cáo;
không dùng bộ hình để khẳng định bao phủ toàn thị trường hoặc xác định quan hệ nhân quả.
