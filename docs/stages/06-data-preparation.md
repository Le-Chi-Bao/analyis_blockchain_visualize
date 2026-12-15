# Stage 06 — Chuẩn bị dữ liệu trực quan hóa

## Mục tiêu

Tạo các bảng phân tích đúng phép tổng hợp, giữ thông tin độ phủ và nguồn.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

Các bảng sạch trong `data/processed/` từ 03; `reports/metric-dictionary.md`,
`reports/chart-spec.md`, `reports/cleaning-log.md` và danh mục nguồn.
Không cần đọc toàn bộ hướng dẫn thu thập nếu các đầu vào đã đầy đủ.

## Công việc

- Nhóm số giao dịch và giá trị chuyển theo tháng/năm: tính tổng cùng chỉ tiêu,
  mạng và phương pháp. Không cộng nhiều nguồn thay thế của cùng một quan sát.
- Tạo `observed_days`, `expected_days`, `is_complete`; kỳ thiếu vẫn có tổng quan sát
  nhưng không trình bày như tổng kỳ đầy đủ. Kỳ thiếu toàn bộ có tổng thiếu, không bằng 0.
- Tính lịch ngày thực tế gồm năm nhuận 2024; xác định độ phủ riêng theo từng chỉ tiêu.
- TVL và vốn hóa lấy đúng ngày cuối kỳ; không có ngày đó thì ghi thiếu,
  không cộng các giá trị ngày hoặc tự lấy ngày gần nhất.
- Tăng trưởng năm = `(giá trị năm sau / giá trị năm trước - 1) × 100%`;
  chỉ tính khi kỳ liền nhau đầy đủ, cùng định nghĩa và mẫu số dương.
- Giá trị chuyển USD xấp xỉ phải được tính từng ngày trước khi cộng kỳ;
  không nhân tổng năm với giá cuối năm.
- Đếm dự án phân biệt đơn vị dự án và triển khai đa mạng; thống kê từ báo cáo
  giữ nguyên định nghĩa, không cộng tổng danh mục với số mới ghi nhận.
- Tỷ trọng mẫu = số dự án trong nhóm / số dự án hợp lệ trong cùng mẫu × 100%;
  mẫu số 0 hoặc chưa rõ thì giữ thiếu. Giữ chú thích nếu các nhóm chồng lấn.
- Giữ tỷ lệ áp dụng theo báo cáo; chỉ tự tính khi biết tử số và mẫu số phù hợp.
  Thiếu tỷ lệ, mẫu hoặc định nghĩa thì không tự suy ra.
- Duy trì source_id hoặc danh sách source_id cho kết quả tổng hợp;
  không tự gộp các khảo sát khác phương pháp thành một tỷ lệ toàn cầu.

## Đầu ra

- `src/prepare.py`.
- `data/processed/network-monthly.csv`, `network-yearly.csv`.
- `data/processed/tvl-monthly.csv`, `tvl-year-end.csv`.
- `data/processed/project-summary.csv`, `adoption-summary.csv`:
  bảng dùng cho hình hoặc bảng bằng chứng theo thiết kế, không giả dữ liệu thiếu.
- `reports/preparation-checks.md`: đối soát và giới hạn của từng bảng.

## Điều kiện hoàn thành

- Đối chiếu tổng tháng/năm với dữ liệu ngày ở từng mạng/chỉ tiêu bằng tính toán độc lập.
- Kiểm tra kỳ thiếu toàn bộ, thiếu một ngày, số 0 thật, năm nhuận, mẫu số 0,
  thiếu ngày cuối kỳ và dự án đa mạng. Dùng mẫu kiểm tra tách biệt, không trộn dữ liệu nghiên cứu.
- Không tính tăng trưởng qua khoảng năm đứt đoạn hoặc kỳ thiếu.
- Mọi bảng có nguồn, đơn vị, kỳ và phương pháp; đáp ứng đầu vào C01–C08 hoặc ghi lý do thiếu.

## Bàn giao

Cập nhật dòng 06. Agent 07 nhận bảng tổng hợp, thiết kế biểu đồ và báo cáo kiểm tra;
ghi rõ các tổng chưa đủ kỳ và các so sánh không được phép diễn giải.
