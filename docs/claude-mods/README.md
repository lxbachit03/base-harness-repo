# Claude Code Mods

Tác dụng và hướng dẫn sử dụng 5 mod của repo `lxbachit03/claude-mods`, viết ngày 2026-12-11, cập nhật ngày 2026-12-24.

| Mod | Phiên bản | Tác dụng | Hướng dẫn |
| --- | --- | --- | --- |
| `mod-cache-watch` | 0.2.0 | Cho biết prompt cache còn hạn hay đã hết hạn và chi phí của lượt gửi tiếp theo. | [cache-watch.md](cache-watch.md) |
| `mod-read-router` | 0.12.2 | Cho Haiku đọc kết quả lớn của connector và file lớn, rồi đưa ghi chú tóm tắt cho model chính thay cho nguyên văn. | [read-router.md](read-router.md) |
| `mod-subagent-router` | 0.6.0 | Chọn model cho subagent khi không ai chọn: việc đơn giản chạy Haiku, việc thường chạy Sonnet, việc khó giữ model chính. | [subagent-router.md](subagent-router.md) |
| `mod-effort-optimizer` | 0.6.0 | Chọn mức effort (low đến max) cho từng prompt, chỉ áp dụng trong lượt đó. Chạy trong terminal và Claude Desktop. | [effort-optimizer.md](effort-optimizer.md) |
| `mod-login-watch` | 0.1.0 | Cảnh báo từ 7 ngày trước khi login claude.ai hết hạn, để kịp chạy `/login`. | [login-watch.md](login-watch.md) |

`mod-read-router`, `mod-subagent-router` và `mod-effort-optimizer` là bản Harness dựa trên `usage-mods` 0.1.0 của Nhật Anh AI (https://nhatanh.ai/claude-usage/). Nhật ký của cả 3 mod nằm trong `~/.claude/usage-mods-harness/`.

## Cài đặt, cập nhật và gỡ

Repo `lxbachit03/claude-mods` là repo private. Máy cài phải có tài khoản GitHub đọc được repo và có git credential cho github.com (SSH key, hoặc `gh auth login` rồi `gh auth setup-git`).

| Việc | Lệnh trong shell |
| --- | --- |
| Cài lần đầu | `claude plugin install <mod> --marketplace lxbachit03/claude-mods` |
| Cài khi đã có marketplace | `claude plugin install <mod>@claude-mods --scope user` |
| Cập nhật | `claude plugin marketplace update claude-mods`, sau đó `claude plugin update <mod>@claude-mods --scope user` |
| Bật hoặc tắt | `claude plugin enable <mod>@claude-mods` hoặc `claude plugin disable <mod>@claude-mods` |
| Gỡ | `claude plugin uninstall <mod>@claude-mods` |
| Xem phiên bản | `claude plugin list` |

Trong phiên đang mở, gõ `/plugin install <mod> --marketplace lxbachit03/claude-mods`. Sau khi cài, cập nhật, bật hoặc tắt, gõ `/reload-plugins` để phiên đang mở nạp bản mới.

Không bật cùng lúc bản Harness và bản gốc `nhatanhai-<name>` của cùng một mod, vì cả hai sẽ chạy trên cùng một lượt.

## Ghi chú

- Trừ `mod-login-watch` (không có lệnh), ở mọi mod, lệnh `/<mod>` không có tham số sẽ cho biết trạng thái hiện tại.
- Thiết lập đổi bằng lệnh `/<mod> ...` được lưu lại, nên vẫn còn khi mở chat mới, trừ các lệnh ghi rõ "chỉ chat này".
- Quy tắc của Harness cho các mod này nằm ở [harness-usage-mods.md](../../docs-harness/claude-instructions/mods/harness-usage-mods.md). Kết quả đo nằm ở [R&D/usage-mods-research/live-tests/](../../R&D/usage-mods-research/live-tests/).
