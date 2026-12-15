# Blockchain và tài sản số — Trực quan hóa dữ liệu

Dự án Python phục vụ báo cáo tiếng Việt về Blockchain và tài sản số toàn cầu trong
2021–2025. Trạng thái thực tế và nhiệm vụ tiếp theo nằm tại
[docs/project-status.md](docs/project-status.md).

Đọc kết quả tại [báo cáo tiếng Việt](reports/final-report.md),
[notebook đã thực thi](notebooks/blockchain-analysis.ipynb) hoặc mở bản HTML
`outputs/blockchain-analysis.html` tại máy. Bộ hình C01–C08 trong `outputs/figures/`.

## Dashboard Gradio

Chạy `docker compose up --build -d` rồi mở <http://localhost:7860>.
Dashboard có bộ lọc năm/mạng, biểu đồ tương tác C02/C03/C05/C06, bảng bằng chứng C01/C04/C07/C08,
báo cáo và tải CSV. Dữ liệu đọc qua volume chỉ đọc, không nằm trong image.
Xem [hướng dẫn Python, Docker và push Docker Hub](reports/dashboard-guide.md).

## Thư mục

- `src/`: thu thập, trích bằng chứng, làm sạch và kiểm tra.
- `data/processed/`: bảng sạch, danh mục nguồn và cờ kiểm tra.
- `reports/`: định nghĩa, phương pháp tái tạo, độ phủ và kết quả kiểm tra.
- `docs/`: hướng dẫn nhiệm vụ và log bàn giao.
- `notebooks/`: notebook phân tích, đọc dữ liệu cục bộ và dùng lại logic `src/`.
- `outputs/`: hình, CSV dữ liệu hình và HTML notebook nhúng ảnh.

Xem [cách chạy](reports/reproduction.md), [độ phủ và giới hạn](reports/data-coverage.md)
trước khi sử dụng số liệu. Dữ liệu thiếu được giữ trống, không thay bằng 0.

## Môi trường

Đã kiểm tra Python 3.12.5 trên Windows. Chạy PowerShell từ gốc dự án:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/check_environment.py
```

Từ CSV sạch đã có, tái tạo phân tích/biểu đồ và chạy notebook kernel mới không cần mạng:

```powershell
.\.venv\Scripts\python.exe src/prepare.py
.\.venv\Scripts\python.exe src/validate_preparation.py
.\.venv\Scripts\python.exe src/visualize.py
.\.venv\Scripts\python.exe src/build_report.py
.\.venv\Scripts\python.exe src/execute_notebook.py
```

[Kiểm tra cuối](reports/final-validation.md) đã đối chiếu lại toàn bộ pipeline từ raw cục bộ.

`.env` là cấu hình tùy chọn do người dùng tự tạo theo `.env.example`; không đưa khóa lên Git.

## Dữ liệu gốc và nguồn

`data/raw/` giữ nguyên các bản tải tại máy làm việc, không đưa vào Git vì gồm toàn văn báo cáo
và trang của bên thứ ba chưa xác nhận quyền tái phân phối. Không xóa dữ liệu cục bộ khi đồng bộ repo.
URL, thời điểm truy cập và SHA256 được lưu trong `data/processed/source-registry.csv`;
script và manifest nguồn nằm trong `src/`.

Các bảng CSV sạch đã được đưa vào repo để đọc và tiếp tục thiết kế biểu đồ. Để đối chiếu
snapshot hiện tại bằng `check_collection.py` hoặc `validate_clean.py`, cần đủ bản gốc khớp
danh mục nguồn tại máy. Clone repo đơn thuần chưa bao gồm các bản gốc này. Tải lại từ mạng
tạo snapshot mới, có thể khác nội dung nguồn cũ; cần danh mục và lựa chọn đầu vào tương ứng,
không mặc định sẽ tái tạo đúng hash lịch sử.

Ghi nguồn Coin Metrics (dữ liệu Community: CC BY-NC 4.0), DefiLlama, DappRadar,
Economist Impact/DP World và các dự án được dẫn tại danh mục nguồn. Không suy giấy phép của
mã nguồn này thành quyền sử dụng toàn bộ tài liệu bên thứ ba; giữ các điều kiện nguồn tương ứng.
