# mod-subagent-router 0.6.0

## Tác dụng

Khi model chính gọi một subagent có sẵn mà không chọn model cho nó, một model giám khảo (mặc định Haiku) đọc nhiệm vụ rồi chọn model:

- việc đơn giản (tìm, đọc, tóm tắt, tra cứu): Haiku;
- việc thường (nghiên cứu, viết, code): Sonnet;
- việc khó: giữ model của chat chính.

Model mà người gọi đã chọn thì không bao giờ bị đổi. Nếu giám khảo không trả lời trong 8 giây, subagent chạy với model ban đầu.

## Lệnh

| Lệnh | Tác dụng |
| --- | --- |
| `/mod-subagent-router` | Xem các lần đã chọn và số tiền tiết kiệm. |
| `/mod-subagent-router pane` | Mở pane hiện các lần chọn. Bấm "Details" trên một thẻ để xem câu trả lời của giám khảo, nhiệm vụ, câu trả lời của subagent (Response) và các số liệu của lần chạy (Run facts: thời gian, model, token, giá). |
| `/mod-subagent-router pane off` | Đóng pane. Việc chọn model giữ nguyên bật hoặc tắt. |
| `/mod-subagent-router off` / `on` | Tắt hoặc bật mod. |
| `/mod-subagent-router haiku` / `sonnet` | Chọn model giám khảo. Sonnet đọc các việc khó phân loại tốt hơn. |

## Thiết lập khác

Các thiết lập sau đổi trong mục cấu hình của plugin (`/plugin`, chọn `mod-subagent-router`):

| Thiết lập | Mặc định | Ý nghĩa |
| --- | --- | --- |
| `fastModel` | `claude-haiku-5-5` | Model cho việc đơn giản. |
| `balancedModel` | `claude-sonnet-5-5` | Model cho việc thường. |
| `deepModel` | trống | Model cho việc khó. Trống nghĩa là giữ model của chat chính. |
| `minUpgradeConfidence` | 0.3 | Mức chắc chắn cần có để chuyển sang model lớn hơn. |
| `minDowngradeConfidence` | 0.6 | Mức chắc chắn cần có để chuyển sang model rẻ hơn. |
| `timeoutMs` | 8000 | Thời gian chờ giám khảo, tính bằng mili giây. |
| `logDecisions` | false | In mỗi lần chọn thành một dòng mờ trong chat. |

Trạng thái trên máy ngày 2026-12-12: `mod-subagent-router@claude-mods` 0.6.0 đang bật, bản gốc `nhatanhai-subagent-router` 0.1.0 đang tắt. Không bật cả hai cùng lúc.

## Khác bản gốc 0.1.0

- Chỉ đổi model của subagent chưa ai chọn model và thuộc loại có sẵn; bản gốc đổi cả model đã được chọn.
- Giám khảo mặc định là Haiku; bản gốc là Sonnet.
- Pane chỉ mở khi gõ `/mod-subagent-router`; bản gốc tự mở mỗi khi có subagent.
- Ghi log bằng `$.fs`, chạy được trên Windows; bản gốc thử `/bin/sh` trước.
- Dữ liệu ở `~/.claude/usage-mods-harness/`; bản gốc ở `~/.claude/usage-mods/`.
- Từ 0.5.0 mod không ghi file chi tiết cho từng lần chạy. Phần chi tiết nằm trong thẻ của pane: Run facts từ 0.5.0, câu trả lời của subagent (cắt ở 4.000 ký tự) từ 0.6.0. Thẻ tạo trước khi cập nhật không có các mục này. Các file `.md` cũ trong `~/.claude/usage-mods-harness/mod-subagent-router/` vẫn còn và có thể xóa tay.
