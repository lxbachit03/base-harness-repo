# mod-read-router 0.7.0

## Tác dụng

Mod để một model phụ (Helper, mặc định Haiku) đọc dữ liệu lớn trước model chính, rồi đưa cho model chính bản ghi chú thay cho nguyên văn. Mục đích là giảm token của model chính.

| Nguồn | Mặc định | Điều kiện để có ghi chú |
| --- | --- | --- |
| Kết quả lớn của MCP connector | Bật | Nguyên văn được lưu trên đĩa để đọc lại khi cần. |
| File lớn ngoài dự án | Tắt | `/mod-read-router files on` và file từ khoảng 10.000 tokens. |
| File lớn trong dự án | Tắt | `/mod-read-router files project on`, đuôi file có trong danh sách `/mod-read-router ext` và file từ khoảng 10.000 tokens. |

Các file sau luôn được đọc nguyên văn:

- file chỉ dẫn: `AGENTS.md`, `CLAUDE.md`, `SKILL.md`, `MEMORY.md`, settings;
- mọi file dưới `/skills/`, `/memory/`, `/.claude/`, `/.claude-plugin/`, `/.agents/`;
- `docs-harness/`, trừ `docs-harness/tickets/`;
- PDF, `.ipynb` và ảnh;
- lần đọc theo đoạn nhỏ (offset/limit);
- lần đọc bị engine cắt giữa chừng, để ghi chú không bỏ sót phần cuối file.

Ghi chú bắt đầu bằng `[Read Router] Unverified summary of <file> (lines a-b of n)`, nên model chính biết đó là ghi chú chưa kiểm chứng và phủ bao nhiêu dòng.

## Nên bật khi nào

Ghi chú có thể bỏ sót chi tiết. Khi cần độ chính xác cao hơn tiết kiệm token, để file notes tắt (mặc định).

Kết quả đo ngày 2026-12-11 với model chính Sonnet:

- Cả 8 lần chạy đều trả lời đúng 6/6 câu hỏi.
- File .md ngoài dự án: `files on` giảm khoảng 60% chi phí (0,53–0,60 USD so với khoảng 1,45 USD), nhưng lượt đầu chậm hơn 2–3 lần.
- File PDF và file trong dự án khi tắt: chi phí gần như không đổi.

## Lệnh

Gõ `/mod-read-router` không có tham số để xem trạng thái và việc mod đã làm.

| Lệnh | Tác dụng |
| --- | --- |
| `/mod-read-router off` / `on` | Tắt hoặc bật mod, chỉ trong chat này. |
| `/mod-read-router off everywhere` / `on everywhere` | Tắt hoặc bật mod ở mọi chat. |
| `/mod-read-router full` | Lần đọc lớn tiếp theo được đưa nguyên văn. |
| `/mod-read-router files on` / `files off` | Bật hoặc tắt ghi chú cho file lớn ngoài dự án. |
| `/mod-read-router files project on` / `files project off` | Bật hoặc tắt ghi chú cho file lớn trong dự án. |
| `/mod-read-router ext` | Xem danh sách đuôi file trong dự án được phép có ghi chú. |
| `/mod-read-router ext add <đuôi> ...` | Thêm đuôi, ví dụ `/mod-read-router ext add json yaml`. |
| `/mod-read-router ext remove <đuôi> ...` | Bỏ đuôi, ví dụ `/mod-read-router ext remove csv log`. |
| `/mod-read-router ext default` | Trả danh sách về mặc định `.csv .html .log .md .txt`. |
| `/mod-read-router min <tokens>` | Đặt cỡ file tối thiểu để có ghi chú, từ 1.000 đến 1.000.000, ví dụ `min 20000` hoặc `min 20k`. |
| `/mod-read-router min default` | Trả cỡ file về mặc định 10.000 tokens. |
| `/mod-read-router haiku` / `sonnet` | Chọn Helper. Sonnet đọc kỹ hơn và đắt hơn Haiku khoảng 20 lần mỗi token. |
| `/mod-read-router pane` | Mở pane Hand-offs, nơi hiện từng lần Helper đọc và ghi chú. |
| `/mod-read-router pane auto` (hoặc `pane on`) | Tự mở pane ở mỗi lần Helper nhận việc. |
| `/mod-read-router pane manual` | Chỉ mở pane khi gõ `/mod-read-router pane` (mặc định). |
| `/mod-read-router pane off` | Như `pane manual`, đồng thời đóng pane đang mở. |

Về đuôi file:

- Viết `csv`, `.csv` hay `*.csv` đều được.
- PDF, `.ipynb` và ảnh bị từ chối.
- Thêm đuôi file code (`.ts`, `.py`, `.json`, ...) được, nhưng mod cảnh báo, vì ghi chú của code dễ thiếu chi tiết cần để sửa code.
- Danh sách đuôi chỉ áp dụng cho file trong dự án. File ngoài dự án chỉ xét `files on|off`.
