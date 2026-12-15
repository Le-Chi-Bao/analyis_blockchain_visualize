# Chạy dashboard Gradio và Docker

Dashboard tiếng Việt bao phủ C01–C08 bằng biểu đồ Plotly tương tác và bảng bằng chứng.
Đây là phần trình bày snapshot nghiên cứu 2021–2025; không tự tải dữ liệu mới hoặc chạy pipeline.

## Chạy bằng Python trên Windows

Từ gốc repo, dùng môi trường UI riêng để không thay môi trường notebook:

```powershell
python -m venv .venv-ui
.\.venv-ui\Scripts\python.exe -m pip install -r requirements-ui.txt
.\.venv-ui\Scripts\python.exe src/dashboard.py
```

Mở <http://localhost:7860>. Mặc định dữ liệu đọc từ gốc repo. Có thể đặt
`$env:DASHBOARD_DATA_ROOT = 'D:/blockchain-snapshot'` trước khi chạy; dưới thư mục đó
giữ cấu trúc `data/processed/`, `reports/`, `outputs/figures/`.

## Chạy Docker

Mở Docker Desktop với Linux Engine, sau đó từ gốc repo:

```powershell
docker compose up --build -d
docker compose ps
docker compose logs --tail 30 dashboard
```

Mở <http://localhost:7860>. Compose build image `blockchain-dashboard:local`, chạy bằng
user UID 10001 và mount ba thư mục chỉ đọc. Cổng chỉ mở trên localhost của máy chạy.
Container lắng nghe `0.0.0.0:7860`; healthcheck đọc `/config`.

```powershell
docker compose restart dashboard
docker compose down
```

Khởi động lại sau khi thay bộ snapshot đồng bộ. Dừng container trước khi thay nhiều CSV
để tránh nạp nửa bộ cũ/nửa bộ mới. UI không ghi dữ liệu lên volume; cache tải CSV nằm ở
thư mục tạm trong container. `down` không xóa dữ liệu bind mount.

## Hợp đồng snapshot

Thư mục `data/processed/` bắt buộc có `project-summary.csv`, `network-monthly.csv`,
`network-yearly.csv`, `tvl-monthly.csv`, `tvl-year-end.csv`, `adoption-summary.csv`,
`smart-contract-cases.csv` và `source-registry.csv`. `marketcap-year-end.csv` là bảng bổ sung tùy chọn.
Schema giữ nguyên đầu ra nghiên cứu; định nghĩa cột tối thiểu trong `src/dashboard_data.py`.
File/cột thiếu, ngày ngoài kỳ, số âm/vô hạn, khóa kỳ trùng hoặc mã nguồn không có trong
registry sẽ chặn khởi động với thông báo lỗi. Cập nhật bằng đầu ra pipeline đã đối soát.

`reports/` và `outputs/figures/` là tùy chọn đối với app; thiếu chúng vẫn xem biểu đồ/bảng,
phần tài liệu/hình hiển thị thông báo. Compose mặc định yêu cầu cả ba thư mục tồn tại;
nếu chỉ có CSV, bỏ hai mount tùy chọn khỏi bản Compose dùng ở máy đó.
Tài liệu và hình chính thức phải cùng snapshot với CSV. Báo cáo gốc không đổi theo bộ lọc.
Chỉ các tài liệu/hình có tên trong allowlist được hiển thị; không phục vụ raw hoặc `.env`.

Các CSV download giữ giá trị thiếu trống, dùng UTF-8 BOM để mở tiếng Việt trong Excel.
UI hiển thị “Chưa đủ dữ liệu” ở ô trống; không sửa số liệu gốc. C06 chỉ tính tỷ trọng
khi đủ bốn mạng và tổng dương. Mẫu dự án 2022 giữ YTD; khảo sát đa ngành không thành tỷ lệ ngành.

## Push lên Docker Hub

Image chỉ chứa mã và thư viện, không chứa dữ liệu. Người kéo image phải có snapshot và mount
theo hợp đồng trên. Từ PowerShell, thay tên tài khoản của cậu:

```powershell
$dockerHubUser = 'YOUR_DOCKERHUB_USERNAME'
docker login
docker tag blockchain-dashboard:local "${dockerHubUser}/blockchain-dashboard:1.0.0"
docker push "${dockerHubUser}/blockchain-dashboard:1.0.0"
```

Ở máy khác, đổi trường `image` trong Compose thành tên vừa push, bỏ trường `build`,
chuẩn bị các thư mục snapshot và chạy `docker compose up -d`. Image build mặc định
theo kiến trúc Docker Engine hiện tại; bản nghiệm thu là Linux amd64.
Không đưa khóa vào Dockerfile, image hoặc lệnh push. Giữ ghi nguồn và điều kiện sử dụng
của Coin Metrics (CC BY-NC 4.0) cùng các nguồn khác khi phân phối dữ liệu riêng.

## Kiểm tra phát triển

```powershell
.\.venv-ui\Scripts\python.exe -m pip install pytest playwright
.\.venv-ui\Scripts\python.exe -m pytest tests/test_dashboard.py -q --basetemp=tmp/dashboard-pytest
.\.venv-ui\Scripts\python.exe -m pip check
```

Kiểm tra trình duyệt Edge khi dashboard đang chạy (lưu ảnh trong `tmp/dashboard-browser/`):

```powershell
.\.venv-ui\Scripts\python.exe tests/dashboard_browser.py
```

Script kiểm tra tám tab, bộ lọc tổng năm, hover, tải CSV và tám ảnh báo cáo;
đòi hỏi đủ báo cáo/hình của snapshot hiện tại. `DASHBOARD_TEST_URL` đổi địa chỉ kiểm tra khi cần.

Kiểm tra vòng đời Docker với snapshot sao chép trong `tmp/`, dùng cổng 7862:

```powershell
.\.venv-ui\Scripts\python.exe tests/dashboard_container.py
```

Script tạo rồi xóa container kiểm tra riêng; kiểm tra lỗi thiếu mount, volume chỉ đọc,
khả năng chạy thiếu tài liệu/hình và restart để nhận thêm bảng vốn hóa từ CSV đã có.

Kết quả nghiệm thu thực tế ghi trong log T13 được dẫn tại [trạng thái](../docs/project-status.md).
