# Stage 03 — Làm sạch dữ liệu

## Mục tiêu

Tạo dữ liệu sạch có thể truy về bản gốc mà không thay đổi ý nghĩa chỉ tiêu.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

`data/raw/`, `data/processed/source-registry.csv`, `reports/data-coverage.md`
từ 02 và `reports/metric-dictionary.md` từ 01. Chỉ dùng các file đã tồn tại.

## Công việc

- Dùng pandas đọc đúng kiểu; chuẩn hóa ngày UTC và lọc 2021–2025.
- Chuẩn hóa tên mạng; không nhập nhầm BNB token với BNB Smart Chain hoặc Polygon PoS
  với các mạng khác mang thương hiệu Polygon.
- Chuyển kiểu số có kiểm tra; ghi số giá trị không chuyển được, không âm thầm bỏ qua.
- Tách giá trị thiếu với số 0; không nội suy hay điền 0 cho ngày thiếu.
- Khóa chuỗi ngày: ngày–mạng–chỉ tiêu–nguồn. Bản ghi trùng hệt có thể loại một bản;
  bản ghi trùng khóa nhưng khác giá trị phải đối chiếu hoặc đánh dấu xung đột.
- Chuẩn hóa USD và đơn vị gốc trước khi rút gọn sang triệu/tỷ để hiển thị.
- Nếu cần giá trị chuyển USD xấp xỉ, nhân giá trị tài sản gốc với giá USD cùng ngày;
  thiếu một đầu vào thì giữ thiếu, ghi cột phương pháp và nguồn của cả hai.
- Danh mục dự án giữ mã nguồn và bảng liên kết đa mạng riêng; không cộng lặp bản triển khai.
- Giữ nhãn lĩnh vực gốc và nhãn chuẩn hóa; đánh dấu phân loại nhiều nhãn.
- Khảo sát giữ nguyên mẫu, kỳ, địa bàn và định nghĩa áp dụng; không gộp khác phương pháp.
- Kiểm tra số âm không hợp lệ, khoảng ngày và biến động đột ngột; giữ biến động thật,
  chỉ sửa/lọc khi có chứng cứ và ghi lý do.

## Đầu ra

- `data/processed/network-daily.csv`: ngày, mạng, chỉ tiêu, giá trị, đơn vị, source_id,
  phương pháp trực tiếp/xấp xỉ; mỗi hàng một chỉ tiêu.
- `data/processed/tvl-daily.csv`: ngày, mạng, TVL USD, source_id, cấu hình TVL.
- `data/processed/projects.csv`: dự án và phân loại; chỉ tạo khi có dữ liệu cấp dự án.
- `data/processed/project-observations.csv`: thống kê dự án từ báo cáo theo kỳ,
  phạm vi và định nghĩa; không giả lập hàng dự án từ số tổng.
- `data/processed/adoption-evidence.csv`, `smart-contract-cases.csv`: bằng chứng
  khảo sát và ví dụ, kèm nguồn; thiếu dữ liệu thì giữ tiêu đề cột và mô tả lý do trong nhật ký.
- `src/clean.py`, `reports/cleaning-log.md`: mã và nhật ký biến đổi, số hàng trước/sau,
  số thiếu, trùng, xung đột và lý do loại dữ liệu.

## Điều kiện hoàn thành

- Không còn trùng khóa chưa giải thích; mọi source_id đều tồn tại trong danh mục nguồn.
- Kiểm tra mẫu đầu/giữa/cuối mỗi chuỗi đối chiếu được dữ liệu gốc.
- Các ngày thiếu và xung đột vẫn được nhận biết; không làm thay đổi bản gốc.
- Có bằng chứng ghi lại cho mọi sửa đổi giá trị hoặc loại điểm bất thường.

## Bàn giao

Cập nhật dòng 03 và độ phủ thực tế. Agent 06 nhận các bảng sạch cùng nhật ký;
agent 04 nhận các giới hạn có thể làm thay đổi thiết kế biểu đồ.
