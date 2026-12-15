# Tái tạo môi trường và dữ liệu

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

`prepare.py`, `visualize.py` và notebook thuộc các stage sau, chưa được tạo hoặc chạy.
Lệnh Jupyter sau chỉ để mở môi trường soạn notebook:

```powershell
.\.venv\Scripts\python.exe -m jupyter lab
```

Chưa có notebook để thực thi nbconvert. Không coi thiết lập môi trường là chạy pipeline nghiên cứu.
