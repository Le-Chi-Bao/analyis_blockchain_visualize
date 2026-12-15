# Stage 02 — Thu thập và tạo dữ liệu

## Mục tiêu

Thu thập dữ liệu thực, giữ bản gốc và đủ thông tin truy xuất nguồn.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

- `reports/metric-dictionary.md`, `reports/research-brief.md` từ 01.
- Môi trường và cách chạy tại `reports/reproduction.md` từ 05.
- Có thể kiểm tra nguồn độc lập trước; chưa chốt bộ dữ liệu khi định nghĩa còn thiếu.

## Công việc

| Nguồn đề xuất | Nội dung | Điểm cần kiểm tra |
|---|---|---|
| https://github.com/coinmetrics/data | CSV BTC/ETH; TxCnt, giá trị chuyển, giá/vốn hóa nếu có | Cột, độ phủ 2021–2025, định nghĩa và giấy phép |
| https://api-docs.defillama.com/ | TVL lịch sử bốn mạng đã chọn | Endpoint miễn phí, tên mạng, cấu hình TVL và phạm vi |
| https://dappradar.com/reports | Số dApp ghi nhận, lĩnh vực và hoạt động | Tổng hay mới ghi nhận, kỳ và thay đổi cách phân loại |
| Báo cáo khảo sát gốc | Tỷ lệ doanh nghiệp áp dụng ba ngành | Năm khảo sát, cỡ mẫu, địa bàn, trạng thái áp dụng |
| Tài liệu dự án/doanh nghiệp chính thức | Ví dụ Smart Contract và triển khai | Chứng cứ trong kỳ; phân biệt thử nghiệm, vận hành, dừng |

- Kiểm tra khả năng truy cập và độ phủ trước khi tải hàng loạt; dùng timeout và số lần
  thử lại hữu hạn. Lỗi tải phải hiện rõ, không trả bảng rỗng như thành công.
- Lưu bản tải nguyên trạng trong `data/raw/` với tên nguồn và mốc truy xuất UTC;
  lần tải lại dùng tên mới. Tôn trọng điều kiện sử dụng, không né hạn chế truy cập.
- Ghi danh mục nguồn: `source_id`, URL, đường dẫn gốc, thời điểm truy cập UTC,
  kỳ dữ liệu, chỉ tiêu, đơn vị, phương pháp/định nghĩa, giấy phép hoặc điều kiện dùng,
  trang/mục trích dẫn nếu là báo cáo, trạng thái truy cập.
- Bảng nhập tay phải dẫn trang/mục hoặc bảng gốc và kiểm tra lại từng giá trị.
- Tìm khảo sát 2021–2025 cho tài chính, logistics và quản lý chuỗi cung ứng;
  chỉ giữ tỷ lệ có mẫu và định nghĩa đủ rõ. Ghi khoảng trống nếu không tìm được.
- Ghi phạm vi tìm nguồn, lý do loại bỏ và lỗi truy cập để bên nhận biết điều gì đã thử.
- Không dựng lịch sử dự án từ danh mục hiện tại. Nếu chuỗi cùng định nghĩa không có,
  chỉ bàn giao các kỳ xác minh được và nêu giới hạn so sánh.
- Giá trị USD không có sẵn chỉ được tạo ở bước xử lý khi có giá trị tài sản gốc
  và giá USD cùng ngày; giữ cả hai đầu vào và phương pháp xấp xỉ.

## Đầu ra

- `data/raw/`: tệp dữ liệu, báo cáo/bằng chứng và bảng trích xuất có nguồn.
- `data/processed/source-registry.csv`: danh mục nguồn có các thông tin trên.
- `reports/data-coverage.md`: độ phủ từng chỉ tiêu, nguồn đã thử và khoảng trống.
- `src/collect.py`: mã lấy dữ liệu nếu nguồn có thể tự động hóa.

## Điều kiện hoàn thành

- Tệp gốc mở/đọc được; mọi bộ dữ liệu có mục nguồn tương ứng.
- Đã kiểm tra kỳ, cột và ít nhất giá trị đầu/cuối của từng chuỗi tải được.
- Mỗi chỉ tiêu có dữ liệu hoặc mô tả thiếu với bằng chứng tìm kiếm/truy cập.
- Không coi đã hoàn thành thu thập khi phần có thể lấy còn lỗi chưa xử lý;
  thiếu do nguồn không cung cấp phải được công khai là giới hạn.

## Bàn giao

Cập nhật dòng 02 với đường dẫn thực tế và kết quả kiểm tra. Agent 03 nhận dữ liệu gốc
và danh mục nguồn; agent 04 nhận bảng độ phủ để chốt thiết kế khả thi.
