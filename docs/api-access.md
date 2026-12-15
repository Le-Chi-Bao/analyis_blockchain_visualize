# API và cấu hình môi trường

## Mặc định

Chưa cần API key để bắt đầu. Ưu tiên CSV công khai Coin Metrics và endpoint TVL miễn phí
DefiLlama; kiểm tra độ phủ thực tế trong T03/T04. Khóa không mặc định giải quyết việc thiếu khảo sát.

Tham chiếu: [Coin Metrics](https://github.com/coinmetrics/data),
[DefiLlama Free API](https://api-docs.defillama.com/llms-free.txt).
Tài liệu được xem ngày 15/12/2026; chưa kiểm thử endpoint từ repo.

## Hợp đồng cấu hình cho T02

- Mẫu tại [`.env.example`](../.env.example); người dùng tự tạo `.env` nếu cần.
- Không tạo/ghi đè `.env` thật, không yêu cầu gửi khóa qua chat hoặc in toàn bộ file.
- T02 triển khai `python-dotenv` với `override=False`: biến môi trường đã có ưu tiên.
- Giá trị thiếu/rỗng là chưa cấu hình; chỉ báo đã/chưa cấu hình, không hiện khóa.
- Chỉ có `DEFILLAMA_API_KEY` tùy chọn; chưa có khóa bắt buộc.
- Không khóa: dùng `https://api.llama.fi/v2/historicalChainTvl/{chain}`.
- Có khóa: dùng `https://pro-api.llama.fi/api/v2/historicalChainTvl/{chain}`,
  header `x-api-key`; xác minh tài liệu hiện hành trước triển khai.
- Khóa bị từ chối: báo lỗi đã che thông tin, ghi chờ đầu vào; không giả thành công hoặc lặp vô hạn.
- Không ghi request headers, exception thô chứa bí mật hoặc URL có khóa vào log.
- Mẫu cấu hình không chứng minh mã nạp `.env` đã có; mã thuộc T02.

## Khi cần quyền bổ sung

Sau khi xác định nguồn công khai không đáp ứng chỉ tiêu, xác minh tài liệu nhà cung cấp,
ghi yêu cầu theo bảng sau; không ghi bí mật:

| Nhiệm vụ | Nhà cung cấp | Tên biến `.env` | Chỉ tiêu / kỳ | Lý do cần quyền | Gói / chi phí cần lựa chọn | Phương án thay thế | Bằng chứng kiểm tra |
|---|---|---|---|---|---|---|---|

Hiện không có yêu cầu cấp khóa. Không tự mua/nâng gói hoặc giả định có quyền trả phí.
Nếu không thể tiếp tục, ghi `Chờ đầu vào` và hành động cụ thể người dùng cần làm.
Sau khi người dùng cấp, kiểm tra hiện diện/xác thực không in giá trị, tiếp tục từ checkpoint.
