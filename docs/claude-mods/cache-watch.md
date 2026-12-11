# mod-cache-watch 0.2.0

## Tác dụng

Hiện một dải phía trên ô nhập prompt cho biết trạng thái prompt cache của luồng chính:

- cache còn hạn hay đã hết hạn, và thời gian còn lại (TTL 5 phút hoặc 1 giờ, đọc từ usage của API);
- số token đang được cache;
- chi phí ước tính của lượt gửi tiếp theo khi cache còn hạn (`keep`) và khi cache đã hết hạn (`if expired`).

Khi còn 5 phút trước lúc hết hạn, mod hiện toast và thông báo của hệ điều hành. Gửi một prompt trước lúc hết hạn sẽ giữ cache, nên lượt sau rẻ hơn.

Chi phí là ước tính phía máy theo bảng giá API (2026-11). Hóa đơn thật mới là số chính xác.

## Cách dùng

| Lệnh | Tác dụng |
| --- | --- |
| `/mod-cache-watch` | Hiện hoặc ẩn dải trạng thái. |
