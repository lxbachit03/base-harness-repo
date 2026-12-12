# mod-read-router 0.12.2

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

## Ghi chú trông thế nào (từ 0.11.0)

Một đoạn script (không phải Helper) cắt file thành các mục: một heading markdown cùng các dòng đến heading kế tiếp (heading trong khối code bị bỏ qua). Số dòng luôn do script ghi, nên không còn bước kiểm tra số dòng của 0.9.x.

| Mục | Trong ghi chú |
| --- | --- |
| Ngắn (từ 600 ký tự trở xuống), tiếng Anh | Chép nguyên văn. |
| Ngắn, có chữ không phải tiếng Anh (0.11.2) | Helper dịch sang tiếng Anh từng dòng, đánh dấu "translated to English". Bản dịch chỉ được dùng khi số dòng không rỗng bằng bản gốc; nếu lệch thì chép bản gốc. Dòng chỉ có anchor `<a id="..."></a>` không gửi cho Helper. |
| Dài | `Lx-Ly <heading>` và `(summary)` do Helper viết. Heading và summary luôn bằng tiếng Anh, dù file là tiếng Việt. |

- Mục chép nguyên văn dài hơn 60 dòng chỉ hiện 40 dòng đầu và ghi phần còn lại.
- Ghi chú luôn bằng tiếng Anh (0.11.1 đến 0.11.5).
- Summary là bản rút gọn mất mát: chi tiết như câu trích dài của BA có thể mất. Trước khi trích hay sửa, đọc đúng dải dòng trong file.
- Độ dài summary: 100 từ cho mục dài, 180 từ cho mục trên 3.000 ký tự, cắt ở 260 từ (kèm "[summary cut]"). Chỉnh bằng `words`, `words long`, `words cut`. Số từ chỉ là yêu cầu gửi Helper nên mỗi lần chạy lệch một ít.
- Dấu `[end of notes]` và dòng "These notes end early" (0.8.0) vẫn dùng khi Helper bị cắt vì hết giới hạn token.

Số đo ngày 2026-12-12 trên file FRD 5.590 dòng (đọc dòng 1-700, trước đó 9.858 token): 0.12.0 ở 50 từ còn 4.441; ở 100 từ còn 3.571 và 3.772. Đọc cả file (0.11.0): 78.390 còn 13.042. Chưa thử file Sumsub FRD với thiết kế theo mục.

File dài được chia thành các phần (tối đa 8, mỗi phần dưới 120.000 ký tự) và mỗi phần có ghi chú riêng ("Part i of N").

## Khi nào file lớn vẫn không có ghi chú

Ghi chú chỉ xuất hiện khi lần đọc qua được hai cổng: engine của Claude Code và mod.

| Trường hợp | Kết quả |
| --- | --- |
| Đọc nguyên file mà engine cắt ở 25.000 token (file khoảng 60 KB trở lên với văn bản dày) | Nguyên văn. Mod thấy "partial read" và cho qua, vì ghi chú của nửa file sẽ thiếu phần cuối. Log ghi `pass ...: partial read, N of M lines`. |
| Đọc theo đoạn dưới 100 dòng | Nguyên văn (lối thoát khi cần sửa hoặc trích dẫn). |
| File dưới ngưỡng `min` theo ước lượng của mod | Nguyên văn, không có dòng log. Mod ước lượng token bằng số ký tự chia 4, và ký tự ngoài ASCII (tiếng Việt có dấu) chia 2 từ 0.8.0. |
| Đọc theo đoạn từ 100 dòng trở lên (ví dụ 300 đến 400 dòng) và đủ ngưỡng | Có ghi chú cho đoạn đó. |
| Đọc nguyên file với `allow_large: true` | Engine không cắt, nên mod tóm tắt cả file thành nhiều phần. Helper phải đọc toàn bộ file, tốn token Haiku tương ứng. |

Hai giới hạn: 25.000 token là giới hạn của công cụ `Read` chứ không phải của mod, và ngưỡng của mod chỉ là ước lượng nên file dày tiếng Việt có thể rơi vào khoảng không có ghi chú.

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
| `/mod-read-router min default` | Trả cỡ file về mặc định 10.000 tokens. Từ 0.10.0 `min` có thể là 0. |
| `/mod-read-router max <tokens>` | Đặt trần (0.10.0): file bằng hoặc lớn hơn mức này được đọc nguyên văn, nên có ghi chú khi cỡ từ `min` đến dưới `max`. |
| `/mod-read-router max off` | Bỏ trần (mặc định). |
| `/mod-read-router words <n>` | Độ dài summary của mục dài, từ 10 đến 800 từ. Mặc định 100 (0.12.1). |
| `/mod-read-router words long <n>` | Độ dài summary của mục trên 3.000 ký tự. Mặc định 180. |
| `/mod-read-router words cut <n>` | Summary dài hơn mức này bị cắt kèm "[summary cut]", tối đa 2.000. Mặc định 260. |
| `/mod-read-router words` / `words default` | Xem ba số, hoặc trả cả ba về mặc định. |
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
