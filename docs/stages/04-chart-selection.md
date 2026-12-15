# Stage 04 — Chọn loại biểu đồ

## Mục tiêu

Chốt biểu đồ trả lời đúng câu hỏi và phù hợp dữ liệu thực tế.
Đọc [hướng dẫn gốc](../../AGENTS.md) và [trạng thái](../project-status.md).

## Đầu vào

`reports/research-brief.md`, `reports/metric-dictionary.md`, `reports/data-coverage.md`.
Đối chiếu `reports/cleaning-log.md` trước khi chốt bản thiết kế cuối.

## Công việc

| Mã | Nội dung | Thiết kế mặc định |
|---|---|---|
| C01 | Số dự án theo các năm có định nghĩa tương thích | Cột; kỳ thiếu để trống và chú thích |
| C02 | Cơ cấu lĩnh vực dự án | Thanh ngang; ghi mẫu và kỳ |
| C03 | Số giao dịch BTC/ETH theo tháng | Hai ô đường dùng chung thang đo |
| C04 | Giá trị chuyển tài sản gốc BTC/ETH theo tháng, USD | Hai ô đường, ghi cách định giá |
| C05 | TVL bốn nền tảng theo thời gian | Đường, cùng cấu hình TVL |
| C06 | TVL tại 31/12/2025 trong nhóm đã chọn | Thanh ngang; thiếu ngày đó thì ghi thiếu |
| C07 | Ứng dụng Smart Contract | Ma trận nhóm ứng dụng–chức năng–ví dụ có nguồn |
| C08 | Tỷ lệ áp dụng theo ngành | Thanh nếu cùng phương pháp; bảng bằng chứng nếu khác |

- Mỗi thiết kế ghi câu hỏi, bảng đầu vào, trường, phép tổng hợp, đơn vị,
  kỳ, phạm vi mẫu và ghi chú giới hạn; gán mã hình dùng xuyên suốt.
- C01 không nối số mới ghi nhận với tổng đang hoạt động hoặc tổng danh mục.
- C02 dùng cơ cấu theo số dự án, không tráo bằng tỷ trọng ví hoạt động.
  Mẫu nhiều nhãn dùng số lượng hoặc chú thích tổng tỷ lệ có thể vượt 100%.
- Khi chỉ có một kỳ dự án thì vẽ ảnh chụp kỳ đó, không dựng xu hướng.
- Chỉ dùng cột tỷ lệ khảo sát khi cùng định nghĩa, kỳ, địa bàn và phương pháp đủ so sánh;
  trường hợp khác dùng bảng có năm, mẫu, định nghĩa và nguồn. Thiếu thì ghi thiếu.
- Không dùng biểu đồ tròn cho ba ngành có chồng lấn, trục kép hoặc biểu đồ 3D.
- Dùng thang tuyến tính mặc định. Nếu cần log, ghi rõ và xử lý số 0/thiếu minh bạch.
- Nếu không có dữ liệu phù hợp, quy định thay thế bằng bảng tình trạng bằng chứng,
  không tạo hình rỗng hay số liệu giả.

## Đầu ra

`reports/chart-spec.md`: thiết kế C01–C08 và điều kiện dữ liệu cho mỗi hình/bảng.

## Điều kiện hoàn thành

Mỗi nội dung đề tài có thiết kế hoặc cách trình bày thiếu dữ liệu; từng thiết kế có
đầu vào xác định và ghi rõ chỉ tiêu/phạm vi. Bản cuối phản ánh độ phủ sau làm sạch.

## Bàn giao

Cập nhật dòng 04. Agent 06 dùng phép tổng hợp để tạo bảng;
agent 07 dùng mã, đơn vị và chú thích để vẽ và viết nhận xét.
