# Tái tạo môi trường và dữ liệu

Giao diện Gradio và Docker dùng môi trường riêng; xem [hướng dẫn dashboard](dashboard-guide.md).
Chạy UI chỉ đọc snapshot đã có, không thực thi lại pipeline dưới đây.

Thứ tự nghiệp vụ: 01 → 05 → 02 → 03 → 04 → 06 → 07. Chạy PowerShell từ gốc dự án.
Python hệ thống được kiểm tra: 3.12.5. Mọi gói cài trong `.venv`, không đổi ExecutionPolicy.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe src/check_environment.py
```

`requirements.txt` ghi phiên bản thực tế bằng pip freeze sau cài thành công, gồm pypdf
được bổ sung khi đọc PDF khảo sát ở T06. BeautifulSoup dùng cho HTML, được cố định cùng môi trường.
Kiểm tra môi trường import thư viện, ưu tiên biến process trên `.env`, thiếu file, giá trị rỗng;
dùng dữ liệu thử trong thư mục tạm, không chạm `.env` thật. Font DejaVu Sans được kiểm tra
glyph tiếng Việt và xuất PNG tạm. Chạy trực tiếp interpreter nên không cần activate.

`src/config.py` nạp `.env` ở gốc với `override=False`. Khóa DefiLlama tùy chọn, không in
giá trị. Người dùng tự tạo `.env` nếu cần theo [hướng dẫn API](../docs/api-access.md).
Không cần khóa cho nguồn công khai; không tự mua gói.

## Phạm vi mã

T02 có `src/config.py` và `src/check_environment.py`. T03–T06 đã tạo `src/collect.py`,
hai manifest JSON, `src/extract_projects.py`, `src/extract_enterprise.py`, `src/check_collection.py`.
T07 đã tạo `src/clean.py` và `src/validate_clean.py`. Lệnh đã chạy thành công:

```powershell
.\.venv\Scripts\python.exe src/collect.py --source network
.\.venv\Scripts\python.exe src/collect.py --source tvl
.\.venv\Scripts\python.exe src/collect.py --source projects --resume
.\.venv\Scripts\python.exe src/collect.py --source evidence --resume
.\.venv\Scripts\python.exe src/extract_projects.py
.\.venv\Scripts\python.exe src/extract_enterprise.py
.\.venv\Scripts\python.exe src/check_collection.py
.\.venv\Scripts\python.exe src/clean.py
.\.venv\Scripts\python.exe src/validate_clean.py
```

Hai lệnh collect đầu tải bản mới, không ghi đè; hai lệnh có manifest hỗ trợ `--resume` để
bỏ URL đã lưu thành công và còn đúng hash. Các probe Community API dùng endpoint công khai,
phản hồi 403 do metric không có quyền được lưu riêng làm bằng chứng, không phải số liệu.
Lỗi HTTP/timeouts/challenge không được coi là tải bài thành công; retry tối đa 2 lần,
timeout kết nối 15 giây và đọc 120 giây. Kiểm tra nội dung sau tải trước khi trích.

Phần sàng lọc ifo/Deloitte do agent đọc trang gốc qua web tool, rồi ghi tay metadata/câu hỏi
loại bỏ trong `extract_enterprise.py`; không tuyên bố requests tải được bài/PDF này.
Muốn xác minh lại ghi tay, mở đúng URL và mục được dẫn trong phiếu `data/raw/survey_screening/`.
Phần PDF Economist phải đối chiếu trực quan trang 28 Figure 10: thứ tự text không phải thứ tự
màu chú giải. Đã render kiểm tra bằng PyMuPDF có sẵn ở Python hệ thống; rendering này là
bước rà thủ công, không cần khi tái chạy clean từ raw. Mã trích dùng pypdf trong `.venv`,
có xử lý glyph số dạng `/digit.fitted` và kiểm tra metadata/tên/ngày.

Chạy clean từ raw đã lưu không cần mạng. `reports/input-selection.json` cố định snapshot
được dùng; `--refresh-inputs` chỉ dùng khi chủ ý nhận các bản raw mới. Validate đối chiếu toàn
bộ chuỗi với raw, mẫu đầu/giữa/cuối, bảng bằng chứng, khoảng thiếu và chạy lại clean để kiểm tra
các CSV có cùng hash. Báo cáo kiểm tra nằm trong `reports/cleaning-checks.json`,
`reports/validation-checks.json`, [nhật ký làm sạch](cleaning-log.md), [độ phủ](data-coverage.md).

## Tái tạo phân tích và báo cáo offline (T08–T12)

Đã có `prepare.py`, `validate_preparation.py`, `visualize.py`, `build_report.py`, notebook
đã thực thi và HTML nhúng ảnh. Từ các bảng sạch đã có trong repo, không cần API hoặc `.env`:

```powershell
.\.venv\Scripts\python.exe src/prepare.py
.\.venv\Scripts\python.exe src/validate_preparation.py
.\.venv\Scripts\python.exe src/visualize.py
.\.venv\Scripts\python.exe src/build_report.py
.\.venv\Scripts\python.exe src/execute_notebook.py
```

Notebook gọi lại prepare/validate/visualize/build_report, đọc dữ liệu cục bộ và chặn kết nối
ngoài máy trong kernel. `execute_notebook.py` mở kernel mới bằng đúng interpreter gọi script,
không phụ thuộc kernel Python hệ thống và không cần đăng ký kernel toàn máy. Đầu ra:
`notebooks/blockchain-analysis.ipynb`, `outputs/blockchain-analysis.html` (ảnh nhúng),
`reports/final-report.md`, `outputs/figures/C01–C08-*.png` và CSV trong `outputs/figure-data/`.
Không dùng `build_notebook.py` khi chỉ muốn chạy lại: script đó tạo lại template và xóa output
notebook cũ; chỉ chạy khi chủ ý sửa/tạo template, rồi phải thực thi lại.

Để mở notebook tương tác:

```powershell
.\.venv\Scripts\python.exe -m jupyter lab
```

## Kiểm tra toàn bộ từ raw đã lưu

Máy hiện tại có đủ 41 file raw khớp registry; một bản clone Git chưa bao gồm raw.
Không gọi collect khi muốn đối chiếu snapshot đã chốt. Lệnh đã chạy thành công:

```powershell
.\.venv\Scripts\python.exe src/final_validate.py
```

Lệnh sao lưu đầu ra hiện có vào `tmp/final-validation/<UTC>/` trước khi chạy
clean → validate_clean → prepare → validate_preparation → visualize → build_report → notebook
kernel mới. Mỗi script được gọi qua `run_offline.py`, chặn kết nối ngoài loopback; notebook
tự chặn trong kernel. So sánh CSV/PNG/Markdown bằng hash; notebook bằng nội dung và output
ngữ nghĩa, HTML bằng chữ/ảnh nhúng (metadata thời gian thực thi có thể đổi).
Đối chiếu 71 con số báo cáo theo bảng/bộ lọc và source_id; raw phải đúng hash trước/sau.
[Kết quả T12](final-validation.md) và `reports/final-validation.json` ghi lệnh, so sánh,
vị trí bản trước và hạn chế. Bản sao cục bộ trong `tmp/` không đưa lên Git.

Trong lần kiểm tra đầu T12, hash văn bản chuẩn hóa LF khác byte CRLF của báo cáo Windows;
đã sửa `build_report.py` băm `read_bytes()` và chạy lại toàn bộ đạt. Nội dung/số liệu không đổi.
Tải lại URL tạo snapshot mới, không mặc định trùng hash lịch sử.
