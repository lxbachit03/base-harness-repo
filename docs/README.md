# Team Documentation (`docs/`)

Thư mục này chứa các tài liệu nghiên cứu, đúc kết kinh nghiệm và tài liệu hướng dẫn dành cho người dùng và nhóm phát triển (Team-Facing Documentation).

> [!NOTE]
> Các tài liệu trong thư mục này **không** phải là ngữ cảnh nạp tự động của AI Agent hay Harness repo, trừ khi người dùng có yêu cầu cụ thể.

---

## Danh Sách Tài Liệu

- [**`PHILOSOPHY.md`**](PHILOSOPHY.md) giải thích cách kết hợp Top-Down, Bottom-Up và kiểm chứng tất định để tìm đủ bằng chứng và tiết kiệm token.
- [**`AI_PROBLEMS.md`**](AI_PROBLEMS.md): Tổng hợp toàn diện 9 vấn đề / rào cản phổ biến nhất mà AI Agent thường gặp phải khi làm việc cùng User (Context Bloat, Trôi dạt mục tiêu, Sửa code ngoài phạm vi, Tuyên bố xong sớm, Mất trí nhớ giữa các session...) kèm theo phân tích nguyên nhân gốc rễ và bảng giải pháp kiến trúc khắc phục.
- [**`WORKFLOWS.md`**](WORKFLOWS.md): Phân tích chi tiết 5 trường phái kiến trúc & quy trình làm việc phổ biến của AI Agents hiện đại (Prompt Engineering, Loop Engineering, Graph Engineering, Context / RAG Engineering, Harness Engineering), chỉ ra ưu nhược điểm, cạm bẫy thực tế và ma trận ra quyết định lựa chọn kiến trúc.
- [**`claude-mods/README.md`**](claude-mods/README.md): Tác dụng và hướng dẫn sử dụng 4 mod Claude Code của `lxbachit03/claude-mods` (mod-cache-watch, mod-read-router, mod-subagent-router, mod-effort-optimizer): cài đặt, cập nhật, gỡ và các lệnh.
- [**`raw-requirements/README.md`**](raw-requirements/README.md): Raw requirements của User dưới dạng cây JSON, là single source of truth cho repo và Harness. AI agent chỉ đọc và đề xuất thay đổi; User là người trực tiếp sửa.
- [**`rnd-setup/README.md`**](rnd-setup/README.md): Cài repo trên một máy Windows mới từ đầu đến khi dùng được mọi công cụ. Phần cài của mỗi skill nằm trong `setup/` của skill đó; `check.ps1` báo máy còn thiếu gì.
- [**`tools/antigravity/README.md`**](tools/antigravity/README.md): Cẩm nang tổng hợp chi tiết toàn bộ các Built-in Tools (Filesystem, Terminal, Subagents, Web, Visual), MCP Servers (Chrome DevTools MCP), Plugins, Built-in Skills và Slash Commands có sẵn của Google Antigravity.
- [**`tools/codex/README.md`**](tools/codex/README.md): Cẩm nang tổng hợp Tools, MCP Servers, Codex Apps, Plugins và Skills có sẵn trong Codex, cùng workflow chọn capability và guardrails.
- [**`tools/opencode/README.md`**](tools/opencode/README.md): Cẩm nang Built-in Tools, MCP Servers, Plugins, Skills và Agents của OpenCode, đối chiếu runtime cục bộ `1.18.30` với tài liệu chính thức, kèm permission matrix và connection ladder.
- [**`tools/graphify/README.md`**](tools/graphify/README.md): Cẩm nang dùng Graphify `0.9.115` ở chế độ code-only, qua MCP cục bộ, cho các project áp dụng harness mà có codebase lớn: nguyên tắc tích hợp, lệnh, cấu hình MCP theo host và rủi ro. Pilot 2026-11-23 cho thấy graph tốn thêm 69–101% token, nên skill `code-graph` đã bị gỡ; tài liệu giữ làm tham khảo.
- [**`tools/claude/README.md`**](tools/claude/README.md): Cẩm nang Built-in Tools, Deferred Tools (`ToolSearch`), MCP Connectors, Plugins, Skills, Subagents và Artifacts của Claude Code, đối chiếu runtime cục bộ `2.1.330` (bản app) và `2.1.304` (CLI ở PATH), kèm connection ladder và điều kiện ủy thác.
