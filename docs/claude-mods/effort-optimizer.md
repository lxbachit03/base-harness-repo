# mod-effort-optimizer 0.5.0

## Tác dụng

Với mỗi prompt bạn gõ, một model giám khảo (mặc định Haiku ở effort low) chọn mức effort phù hợp, từ low đến max. Mức này có thể thấp hơn hoặc cao hơn mức của phiên.

- Mức được chọn chỉ áp dụng cho lượt đó. Lượt sau, mức của phiên được dùng lại.
- Mod hiện mức đã chọn trong chat.
- Mod không chạy `/effort`, không sửa settings và không giữ prompt lại.

Mod bỏ qua:

- prompt bắt đầu bằng `/`, prompt có chữ `ultrathink`, prompt ngắn dưới 3 từ;
- worker của Harness, search worker, lần chạy `claude -p` và subagent.

Nếu model giám khảo bạn chọn không trả lời, mod hỏi lại Haiku.

## Lệnh

| Lệnh | Tác dụng |
| --- | --- |
| `/mod-effort-optimizer` | Xem trạng thái. |
| `/mod-effort-optimizer off` / `on` | Tắt hoặc bật mod. |
| `/mod-effort-optimizer judge <model>` | Chọn model giám khảo, ví dụ `judge claude-sonnet-5-5`. `judge default` trả về Haiku. |
| `/mod-effort-optimizer judge-effort <mức>` | Chọn effort của giám khảo (low đến max). `judge-effort default` trả về low. |
