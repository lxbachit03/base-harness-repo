# Lượt 2026-12-26: skill sau khi gộp

Máy: Windows 11, Node.js 24.18, Google Chrome. Các tệp nguồn do agent Claude viết. Trang so sánh là
trang duy nhất viết bằng skill đã gộp; năm nguồn còn lại có từ
[nghiên cứu cùng ngày](<../../../../R&D/visual-explainer-research/reports/Keep the full Visual Explainer - the installed copy needs its packages.md>) và được dựng lại.

| Sản phẩm | Nguồn | Nhận xét |
| :--- | :--- | :--- |
| [So sánh anatomy và visual-explainer](compare/anatomy-vs-visual-explainer.html) | [src](compare/anatomy-vs-visual-explainer.src.html) | Hình 1 bị cắt mép phải ở khổ 390 px; bước tự kiểm không báo |
| [So sánh nơi chạy worker tìm code](search-host/search-host-comparison.html) | [src](search-host/search-host-comparison.src.html) | Tự kiểm không có lỗi |
| [Vòng đời hồ sơ cải tiến](state-machine/improvement-record-lifecycle.html) | [src](state-machine/improvement-record-lifecycle.src.html) | 10 trạng thái; 1 trong 3 quy tắc bị vi phạm sau 7 bước |
| [Kế hoạch xóa hồ sơ cũ](plan/xoa-ho-so-cu.html) | [src](plan/xoa-ho-so-cu.src.html) | Kế hoạch mẫu. Nó dẫn ba tệp đã xóa, nên phải dựng tại commit `223403c`. Dựng với `VISUAL_EXPLAINER_EDITOR=none` |
| [Slide về rnd](slides/rnd-deck.html), [bản PowerPoint](slides/rnd-deck.pptx) | chính tệp HTML | PowerPoint giữ chữ nhưng mất hình vẽ |
| [Video về rnd](video/rnd-video.mp4) | [HTML](video/rnd-video.html) | 30,2 giây, 1920x1080, có phụ đề, không có tiếng; dựng mất 53 giây |

Tệp `.sheet.png` là ảnh skill tự chụp để kiểm tra trang.

## Dựng lại

Cài gói trước theo [hướng dẫn](../../../../.agents/skills/visual-explainer/setup/README.md). Chạy từ gốc repo,
với `SKILL` là `.claude/skills/visual-explainer`:

```text
node SKILL/kit/render.mjs <trang>.src.html
node SKILL/pptx/export.mjs rnd-deck.html rnd-deck.pptx
node SKILL/video/render.mjs rnd-video.html rnd-video.mp4 --captions
```
