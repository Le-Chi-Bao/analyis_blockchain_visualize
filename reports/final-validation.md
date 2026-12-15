# Kiểm tra cuối và tái tạo — T12

Thời gian UTC: 2026-12-15T08:26:51.533002+00:00. Kết quả: **PASS**.

## Lệnh thực tế và bản đối chiếu

Đã sao lưu 35 đầu ra trước chạy vào `tmp/final-validation/20261215T082611144190Z` (cục bộ, ngoài Git). Không tải lại nguồn.
Chạy bằng interpreter `.venv`, mỗi script qua `src/run_offline.py` để chặn kết nối ngoài loopback; notebook tự chặn trong kernel mới.

| Script | Exit | Giây |
|---|---|---|
| `clean.py` | 0 | 2.02 |
| `validate_clean.py` | 0 | 3.53 |
| `prepare.py` | 0 | 1.91 |
| `validate_preparation.py` | 0 | 5.61 |
| `visualize.py` | 0 | 5.39 |
| `build_report.py` | 0 | 2.17 |
| `execute_notebook.py` | 0 | 17.64 |

## Kết quả đối chiếu

- 41 bản raw đúng SHA256 trước/sau; registry và các CSV sạch giữ nguyên.
- Bảy bảng dẫn xuất, tám CSV dữ liệu hình, tám PNG, báo cáo Markdown và bảng bằng chứng không đổi hash.
- 71 con số đối chiếu lại bằng bảng/bộ lọc/cột và source_id: đạt. Các con số chất lượng và nhận xét cực đại năm cũng khớp.
- Notebook chạy kernel mới đúng `.venv`: chín ô mã, không lỗi, không có thử kết nối ngoài máy; nội dung/đầu ra ngữ nghĩa giống bản trước.
- HTML có tám ảnh PNG nhúng; nội dung chữ và ảnh giống bản trước. Timestamp sinh sổ con số và metadata thời gian thực thi notebook có thể đổi; không phải đổi kết quả phân tích.
- Kiểm tra 287 liên kết nội bộ tại lúc chạy, đủ bảy bước và Q01–Q07, đủ C01–C08, DPI đạt 220.
- T10 đã mở từng hình; không có hình thay đổi hash sau tái tạo nên dùng lại bằng chứng rà hình, không cần xem lặp.
- Đối soát chuẩn bị: 260 tổng lưu lượng, 270 snapshot và 12 trường hợp biên; xem [preparation-checks](preparation-checks.md).

## Hạn chế và quyền truy cập

N02 Community thiếu, Solana thiếu 75 ngày đầu, dự án không đủ chuỗi/ID và tỷ lệ ngành không đủ so sánh được giữ nguyên.
Không cần API key để tái chạy local. URL ngoài mạng được giữ và truy xuất theo raw/registry; không kiểm tra lại live URL trong phiên offline.
Một số nguồn trước đó gặp challenge/DNS hoặc chỉ đủ sàng lọc bằng web; giới hạn và phương thức ghi tay được ghi tại [độ phủ](data-coverage.md).
Bản clone Git thiếu raw nên cần khôi phục đúng archive khi muốn chạy lại bước clean/kiểm tra hash; có thể chạy phân tích/notebook từ CSV sạch được bàn giao.
Chưa chứng nhận hệ điều hành/Python khác Windows 3.12.5. Không suy bộ mẫu thành toàn cầu và không điền dữ liệu thiếu.

Chi tiết máy đọc: `reports/final-validation.json`; [báo cáo](final-report.md), [notebook](../notebooks/blockchain-analysis.ipynb), [tái tạo](reproduction.md).
