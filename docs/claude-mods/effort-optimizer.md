# mod-effort-optimizer 0.6.0

## Tác dụng

Với mỗi prompt bạn gõ, một model giám khảo (mặc định Haiku ở effort low) chọn mức effort phù hợp, từ low đến max. Mức này có thể thấp hơn hoặc cao hơn mức của phiên.

- Mức được chọn chỉ áp dụng cho lượt đó. Lượt sau, mức của phiên được dùng lại.
- Mod hiện mức đã chọn trong chat.
- Mod không chạy `/effort`, không sửa settings và không giữ prompt lại.

Mod chạy trong terminal (`claude`) và trong app Claude Desktop (từ 0.6.0). Desktop điều khiển engine như một SDK host, nên mod nhận cờ "không tương tác" giống lần chạy `claude -p`. Mod phân biệt hai trường hợp bằng client đang gắn vào phiên: lần chạy `-p` không có client, Desktop có. Một prompt được tính là do người gõ khi nó đến từ terminal hoặc Remote Control, hoặc đến từ SDK và có client gắn vào. Trước 0.6.0, mod đứng im trên Desktop.

Mod bỏ qua:

- prompt bắt đầu bằng `/`, prompt có chữ `ultrathink`, prompt ngắn dưới 3 từ;
- worker của Harness, search worker, lần chạy `claude -p` (không có client gắn vào) và subagent.

Nếu model giám khảo bạn chọn không trả lời, mod hỏi lại Haiku.

Nếu mod im lặng, gõ `/mod-effort-optimizer`: dòng cuối của bộ đếm cho biết loại prompt và các client đang gắn vào. Log ở `~/.claude/usage-mods-harness/mod-effort-optimizer.log` có dòng "skipped a prompt" cho prompt đầu tiên bị bỏ qua trong phiên.

## Lệnh

| Lệnh | Tác dụng |
| --- | --- |
| `/mod-effort-optimizer` | Xem trạng thái. |
| `/mod-effort-optimizer off` / `on` | Tắt hoặc bật mod. |
| `/mod-effort-optimizer judge <model>` | Chọn model giám khảo, ví dụ `judge claude-sonnet-5-5`. `judge default` trả về Haiku. |
| `/mod-effort-optimizer judge-effort <mức>` | Chọn effort của giám khảo (low đến max). `judge-effort default` trả về low. |
