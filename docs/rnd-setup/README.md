# Cài repo này trên một máy Windows mới

Làm theo bảng dưới từ trên xuống thì máy mới chạy được Harness và mọi công cụ liên quan. Phần cài đặt của
mỗi skill nằm trong chính skill đó, ở thư mục `setup/`. Thư mục này giữ thứ tự làm, script kiểm tra và những
phần không thuộc skill nào. Chỉ bước 1 là bắt buộc; các bước khác làm khi bạn cần công cụ đó.

## Thứ tự

| Bước | Mục | Để dùng | Tải về |
| :--- | :--- | :--- | :--- |
| 0 | [Chuẩn bị ở máy cũ](#0-chuẩn-bị-ở-máy-cũ) | Không mất phần chưa đẩy lên GitHub | |
| 1 | [base](base/README.md), **bắt buộc** | Claude Code, hook, `harness-check`, bài học, phần lớn skill | khoảng 1 GB |
| 2 | [visual-explainer](../../.agents/skills/visual-explainer/setup/README.md) | PowerPoint, video giải thích, tự kiểm trang | 45 MB mỗi host |
| 3 | [motion-studio](../../.agents/skills/motion-studio/setup/README.md) | Video đồ họa chuyển động, 21 skill HyperFrames | khoảng 160 MB |
| 4 | [asset-design-3d-object](../../.agents/skills/asset-design-3d-object/setup/README.md) | Thiết kế 3D bằng Blender | Blender và khoảng 25 MB |
| 5 | [formal-verification](../../.agents/skills/formal-verification/setup/README.md) | Z3, cvc5, TLA+, Lean, Rocq | 31 MB; Lean thêm 616 MB |
| 6 | [desktop-control](../../.agents/skills/desktop-control/setup/README.md) | Điều khiển màn hình | nhỏ |
| 7 | [prd-research](../../.agents/skills/prd-research/setup/README.md) | Đối chiếu báo cáo với PDF | nhỏ |
| 8 | [typesafe-ai](../../.agents/skills/typesafe-ai/setup/README.md) | Khóa cho Jev | |
| 9 | [other-agents](other-agents/README.md) | Codex, OpenCode, Antigravity, HAD | tùy công cụ |
| 10 | [accounts](accounts/README.md) | Khóa API khác, GitHub, mod Claude Code | tùy công cụ |

`anatomy`, `lesson-path`, `matt-teach`, `rnd` và các skill thiết kế không cần cài thêm gì sau bước 1.

## Xem máy còn thiếu gì

Chạy từ gốc repo, bất cứ lúc nào. Script chỉ đọc, không cài và không in giá trị khóa:

```powershell
powershell -ExecutionPolicy Bypass -File docs/rnd-setup/check.ps1
```

## 0. Chuẩn bị ở máy cũ

Git chỉ mang theo những gì đã commit **và** đã đẩy lên. Trên máy cũ, xem cả hai:

```powershell
git status -sb
```

Dòng đầu có `ahead` nghĩa là còn commit chưa đẩy. Các dòng sau là tệp chưa commit.

Git không mang theo những thứ dưới đây. Tự chép bằng USB hoặc cách riêng tư nếu bạn còn cần:

| Thứ | Nơi chứa |
| :--- | :--- |
| Tệp `motion-studio-0.4.1.zip` | `.agents/skills/motion-studio/setup/` |
| Kết quả kiểm chứng cá nhân | `docs-harness/formal-verification/local/`, nếu có |
| Các bản clone dùng để thử | `mock-sources/` |
| Skill, plugin và thiết lập riêng của Claude Code | `%USERPROFILE%\.claude` (đừng chép thông tin đăng nhập) |
| Khóa API | Lấy lại từ trang của dịch vụ |

## Nhờ agent cài giúp

Sau bước 1, mở Claude Code trong repo và gõ:

> Đọc docs/rnd-setup/README.md, chạy check.ps1, rồi cài các mục còn thiếu. Hỏi tôi trước mỗi lần tải.

Bạn tự đăng nhập và tự nhập khóa.

## Thêm một mục

Tạo `setup/README.md` trong skill cần nó, ở cả `.agents/skills` và `.claude/skills`, với bốn phần: cần có gì trước, các bước, cách kiểm tra, cách gỡ. Thêm một dòng vào
bảng trên và một dòng vào `check.ps1`.
