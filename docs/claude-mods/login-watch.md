# mod-login-watch 0.1.0

## Tác dụng

Cảnh báo trước khi login claude.ai hết hạn, để bạn kịp chạy `/login`. Dùng Claude Code không kéo dài login; chỉ `/login` mới gia hạn.

Mod đọc `claude auth status` khi mở session và mỗi 6 giờ trong lúc session mở. Mod không gửi request nào tới model.

| Thời gian còn lại | Mod hiện gì |
| --- | --- |
| Trên 7 ngày | Không hiện gì. |
| Từ 7 ngày trở xuống | Status line với số ngày còn lại. |
| Từ 3 ngày trở xuống | Thêm toast và thông báo của hệ điều hành, một lần mỗi ngày cho cả máy. |
| Không đọc được ngày | Status line ghi "không rõ ngày hết hạn". |

Khi Claude Code báo một khoảng ngày, mod dùng ngày sớm hơn. Mod chỉ cảnh báo khi có session đang mở.

## Cách dùng

Mod không có lệnh và không có thiết lập. Để xem ngày hết hạn bất kỳ lúc nào, chạy `claude auth status --text`.

Các lần mất login được ghi ở mục `losses` trong `~/.claude/plugins/store/mod-login-watch_claude-mods-*.json`, gồm thời điểm và ngày hết hạn đã biết. Tự chạy `/logout` cũng được ghi.
