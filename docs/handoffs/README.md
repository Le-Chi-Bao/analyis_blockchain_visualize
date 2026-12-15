# Nhật ký bàn giao giữa các phiên

## Quy tắc

- Mỗi phiên làm việc ghi file mới `Txx-YYYYMMDD-HHMMSS.md`, timestamp UTC.
- Nếu trùng tên, thêm hậu tố ngắn; không ghi đè log cũ.
- Log là lịch sử; trạng thái hiện tại lấy từ [bảng trạng thái](../project-status.md).
- Đính chính bằng file mới dẫn log trước, không âm thầm sửa lịch sử.
- Không ghi khóa, token, header xác thực, `.env` hoặc URL chứa bí mật.
- Liên kết chỉ tới file đã có; đường dẫn dự kiến viết dạng mã và ghi chưa tạo.
- Lưu log trước rồi cập nhật bảng Txx, tổng hợp stage, liên kết mới nhất và việc tiếp theo.

## Mẫu mỗi phiên

```markdown
# Bàn giao Txx — tên nhiệm vụ

- Thời gian UTC: YYYY-MM-DDTHH:MM:SSZ
- Agent/người thực hiện: tên thực tế nếu có
- Bàn giao trước: đường dẫn hoặc không có
- Phạm vi phiên: việc được giao

## Kết quả và file thay đổi

Việc đã làm, đường dẫn file thực tế và phần chưa xong.

## Kiểm tra

Lệnh/phương pháp, kết quả thật, bằng chứng. Chưa chạy thì ghi chưa chạy.

## Lỗi và phương án đã thử

Triệu chứng, nguyên nhân đã biết/chưa rõ, cách đã thử và lỗi còn lại.

## Quyết định và giới hạn

Mã Dxx mới nếu có, giả định, thiếu dữ liệu và phần bị ảnh hưởng.

## API / đầu vào đang chờ

Tên biến và mục đích hoặc không có; tuyệt đối không ghi giá trị khóa.

## Tiếp tục chính xác từ đâu

File/lệnh đầu tiên, checklist còn lại và điều kiện hoàn thành.
Kết quả phiên: hoàn thành / chưa hoàn thành / chờ đầu vào / cần sửa.
Nhiệm vụ tiếp theo và lý do nếu chuyển sang việc độc lập.
```

## Nhận lại việc

1. Đọc dòng Txx, log gần nhất và bàn giao phụ thuộc được dẫn; chỉ mở log cũ hơn khi cần.
2. Xác minh đầu ra tồn tại, đọc được, phù hợp với log.
3. Nếu `Đang làm` mà không có log, kiểm tra file/thay đổi để tiếp tục phần còn thiếu.
4. Không xóa dữ liệu hoặc tải lại hàng loạt chỉ vì phiên trước bị ngắt.
5. Đầu ra sai: ghi `Cần sửa`, chặn việc phụ thuộc bị ảnh hưởng, bàn giao chỗ sửa cụ thể.
6. Chờ API: làm phần độc lập đủ điều kiện; không có việc phù hợp thì ghi yêu cầu còn thiếu rồi dừng.
