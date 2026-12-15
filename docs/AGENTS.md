# Bản đồ và quy tắc duy trì tài liệu

File này bổ sung [hướng dẫn gốc](../AGENTS.md) cho các thay đổi trong `docs/`.
Không cần chép lại quy tắc chung vào từng tài liệu stage.

## Bản đồ tài liệu

| File | Vai trò |
|---|---|
| [AGENTS.md gốc](../AGENTS.md) | Mục tiêu, quy tắc bắt buộc, định tuyến và bàn giao |
| [project-status.md](project-status.md) | Trạng thái thực tế, đầu ra và quyết định đã chốt |
| [T01](tasks/T01-research-definition.md) | Nhiệm vụ đầu; danh sách đủ T01–T12 ở bảng trạng thái |
| [T13](tasks/T13-dashboard-docker.md) | Mở rộng Gradio/Docker do người dùng giao sau T12; không thay kết quả nghiên cứu |
| [Bàn giao](handoffs/README.md) | Mẫu log mỗi phiên và tiếp nhận sau gián đoạn |
| [API](api-access.md) | Cấu hình tùy chọn và cách yêu cầu quyền truy cập |
| [01 — Phân tích vấn đề](stages/01-problem-definition.md) | Câu hỏi và định nghĩa chỉ tiêu |
| [02 — Thu thập](stages/02-data-collection.md) | Nguồn, dữ liệu gốc và thông tin truy xuất |
| [03 — Làm sạch](stages/03-data-cleaning.md) | Chuẩn hóa và kiểm tra dữ liệu |
| [04 — Chọn biểu đồ](stages/04-chart-selection.md) | Câu hỏi, loại hình và điều kiện so sánh |
| [05 — Công cụ](stages/05-tooling.md) | Môi trường và quy trình tái tạo |
| [06 — Chuẩn bị dữ liệu](stages/06-data-preparation.md) | Bảng tổng hợp và công thức |
| [07 — Trực quan hóa và báo cáo](stages/07-visualization-report.md) | Hình, nhận xét và báo cáo cuối |

## Mẫu tài liệu stage

Giữ sáu mục: Mục tiêu, Đầu vào, Công việc, Đầu ra, Điều kiện hoàn thành, Bàn giao.
Mỗi stage phải xác định được hành động và tiêu chí hoàn thành mà không cần đọc toàn bộ các stage khác.
Dẫn thẳng tới đầu ra phụ thuộc; tránh yêu cầu đọc tài liệu dài để tìm tên file hoặc định nghĩa thiết yếu.
Hướng dẫn viết bằng tiếng Việt; tên file và thư mục dùng tiếng Anh.

## Vị trí đầu ra dự kiến

| Thư mục | Nội dung |
|---|---|
| `data/raw/` | Dữ liệu tải về, bản chụp báo cáo và bảng nhập tay có bằng chứng |
| `data/processed/` | Dữ liệu sạch, bảng tổng hợp, danh mục nguồn và kết quả kiểm tra |
| `notebooks/` | Notebook phân tích và giải thích kết quả |
| `src/` | Mã thu thập, làm sạch, tổng hợp và vẽ biểu đồ |
| `outputs/figures/` | Hình PNG đưa vào báo cáo |
| `reports/` | Định nghĩa, phương pháp, nhật ký, thiết kế biểu đồ và báo cáo |

Các thư mục trên chỉ được tạo khi stage tương ứng thực sự bắt đầu.
Đường dẫn đầu ra ghi trong hướng dẫn là hợp đồng bàn giao, không phải bằng chứng file đã tồn tại.

## Phân biệt mức độ bằng chứng

- **Đã xác minh:** có nguồn, thời kỳ, cách lấy và kết quả kiểm tra thực tế.
- **Giả định:** lựa chọn phương pháp cần công khai; không trình bày như quan sát thực tế.
- **Thiếu dữ liệu:** không có bằng chứng đủ dùng; để trống giá trị và ghi nguyên nhân.
- Nguồn đề xuất chưa tải thành công phải ghi là đề xuất, không phải dữ liệu đã thu thập.
- Báo cáo xuất bản sau 2025 vẫn dùng được nếu số liệu mô tả kỳ 2021–2025; phân biệt
  năm xuất bản với năm khảo sát và ngày truy cập.

## Cập nhật trạng thái

Dùng `Chưa bắt đầu`, `Đang làm`, `Chờ đầu vào`, `Cần sửa`, `Hoàn thành`.
`project-status.md` là nguồn trạng thái hiện tại duy nhất; log là bằng chứng lịch sử.
Mỗi file nhiệm vụ có mục tiêu, đầu vào, checklist, đầu ra, kiểm tra và điểm dừng.
Trình tự mặc định T01–T12; mọi phụ thuộc phải hoàn thành trước khi nhận nhiệm vụ.
Nếu một việc chờ đầu vào, chọn nhiệm vụ độc lập đủ điều kiện theo mã nhỏ nhất, ghi lý do chuyển.
Nếu không có việc đủ điều kiện, ghi thiếu gì rồi dừng; không bỏ qua phụ thuộc.
Chỉ ghi người/agent phụ trách khi đã nhận phân công thực tế.
Mỗi lần bàn giao ghi đầu ra đã tồn tại, kiểm tra đã chạy, vướng mắc và hành động tiếp theo.
Không thay `—` thành đường dẫn đầu ra chưa được tạo; không dùng ghi chú dự kiến để chứng nhận hoàn thành.
Khi nhiều agent làm song song, chỉ sửa dòng của mình và thêm quyết định liên quan;
đọc lại file trước khi ghi để tránh làm mất cập nhật của agent khác.

Sau mỗi phiên, ghi log mới theo mẫu, cập nhật liên kết tại dòng Txx và mục “Tiếp tục từ đây”.
Không chép log dài vào trạng thái. Quyết định mới thêm mã Dxx, không âm thầm sửa lịch sử.
Đường dẫn dự kiến chỉ nằm trong hướng dẫn; cột đầu ra đã có chỉ ghi file tồn tại.

Tổng hợp stage: 01 = T01; 05 = T02; 02 = T03–T06; 03 = T07;
04 = T08; 06 = T09; 07 = T10–T12. Stage là bảng dẫn xuất, không phải tiến độ độc lập.
Tất cả nhiệm vụ xong thì stage xong; tất cả chưa bắt đầu thì stage chưa bắt đầu.
Các trường hợp khác ưu tiên `Cần sửa`, rồi `Đang làm`, rồi `Chờ đầu vào`;
có phần đã xong và phần chưa bắt đầu thì stage `Đang làm`.
Agent mới xác minh file thực tế trước khi tiếp tục. Đầu ra hỏng phải ghi `Cần sửa`
và chặn phần phụ thuộc bị ảnh hưởng. Bị ngắt chưa có log thì kiểm tra file/thay đổi,
tiếp tục phần thiếu và ghi tình trạng vào log mới, không xóa dữ liệu để làm lại.

## Kiểm tra tài liệu

- Liên kết Markdown nội bộ trỏ đúng file; đường dẫn đầu ra tương lai được ghi bằng mã nội tuyến.
- Phạm vi, định nghĩa và công thức nhất quán với hướng dẫn gốc.
- Không lưu bí mật hoặc số liệu không có nguồn.
- Khi đổi hợp đồng đầu ra, cập nhật stage tạo, stage nhận và bản đồ liên quan cùng lúc.
