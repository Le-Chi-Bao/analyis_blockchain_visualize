# Nhật ký làm sạch T07

Sinh bởi `src/clean.py`; kỳ 2021–2025, UTC, đơn vị USD chưa rút gọn.

## Đầu vào và biến đổi

Đầu vào cố định tại `reports/input-selection.json`; chạy lại dùng đúng source_id. Muốn chọn snapshot mới dùng `--refresh-inputs`.
Không sửa raw; kiểm tra SHA256 trước/sau. Lọc kỳ, chuẩn hóa kiểu/tên mạng, giữ nguồn và phương pháp.
Reindex lịch ngày để biểu diễn thiếu; không nội suy, điền 0, thay snapshot hoặc suy giá trị chuyển từ flow sàn.

| Đầu vào | Dòng raw | Dòng trong kỳ | Trùng hệt loại | Dòng đầu ra |
|---|---|---|---|---|
| coinmetrics_btc | 6351 | 1826 | 0 | 7304 |
| coinmetrics_eth | 3952 | 1826 | 0 | 7304 |
| tvl_Ethereum | 3367 | 1826 | 0 | 1826 |
| tvl_BSC | 2238 | 1826 | 0 | 1826 |
| tvl_Solana | 2100 | 1751 | 0 | 1826 |
| tvl_Polygon | 2260 | 1826 | 0 | 1826 |
| project_extract | 11 | 11 | 0 | 11 |
| adoption_extract | 4 | 4 | 0 | 19 |
| smart_contract_extract | 4 | 4 | 0 | 4 |

## Kết quả

| Bảng | Dòng | Giá trị số trống | Trùng khóa chưa xử lý |
|---|---|---|---|
| network-daily | 14608 | 3652 | 0 |
| tvl-daily | 7304 | 75 | 0 |
| project-observations | 11 | 1 | 0 |
| adoption-evidence | 19 | 15 | 0 |
| smart-contract-cases | 4 | 0 | 0 |

Kiểm tra 41 raw hash: đạt. Số không đổi được kiểu: 0; xung đột khóa: 0; sửa giá trị: 0.
Gắn 6 cờ biến động lớn; giữ nguyên mọi điểm, không loại hoặc làm mượt. Cờ không chứng minh lỗi nguồn.
N01 ETH giữ tổng giao dịch; N02 trống vì thiếu trường và entitlement Community đã kiểm tra. Không có USD xấp xỉ.
TVL Solana thiếu 75 ngày đầu, không coi là 0; snapshot 00:00 UTC giữ timestamp thực.
Dự án: 11 quan sát tổng hợp, giữ nhãn gốc/chuẩn hóa và mẫu approved dapps; P01 xấp xỉ không chuyển thành số chính xác.
Không có dữ liệu ID nên không tạo projects.csv hoặc bảng triển khai đa mạng giả.
Khảo sát: 4 dòng bối cảnh đa ngành không đủ so sánh ngành, 15 ô thiếu ba ngành × năm giữ số trống và lý do.
Ví dụ Smart Contract: 4 dòng có ngày trong kỳ, nguồn và giới hạn; không biến số ví dụ thành mức phổ biến.

## Kiểm tra và giới hạn

Các source_id và companion/extraction source đều có trong registry; số không âm/hữu hạn và tỷ lệ 0–100 được kiểm tra.
Phương pháp chọn cờ: biến động tuyệt đối >100% ngày với chuỗi mạng, >50% với TVL; không dùng cờ để sửa số.
Bằng chứng đối chiếu đầu/giữa/cuối và tái chạy nằm trong `reports/validation-checks.json` sau khi chạy `src/validate_clean.py`.
Chi tiết phạm vi tìm kiếm và thiếu chỉ tiêu: [độ phủ](data-coverage.md). Chưa tổng hợp tháng/năm hoặc vẽ biểu đồ.
