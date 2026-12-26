# Lịch sử Deep Research và R&D

[Mục lục BASE](../docs-harness/INDEX.md) · [Chọn model Codex](../docs-harness/RESEARCHER.md)

| Ngày | Kết quả | Loại | Công cụ | Model ID | Effort | Review |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-25 | [Dựng lại trang chủ wegolden.com thành DemoGold](2026-12-25-gold-landing-clone.md) | R&D | Claude Code; ảnh: Codex qua HAD | `claude-opus-5-6`; `gpt-6.3-astra` | không rõ; max, medium | Chưa có review độc lập |
| 2026-12-24 | [REA: phép thử trên web app YGZ client](2026-12-24-rea-trial.md) | R&D | Claude Code | `claude-opus-5-6`, `claude-sonnet-5-6` | không rõ | Chưa có review độc lập |
| 2026-12-24 | [REA: phân tích ngược website và ứng dụng](2026-12-24-rea.md) | R&D | Claude Code | `claude-opus-5-6` | không rõ | Chưa có review độc lập |
| 2026-12-24 | [Cẩm nang dùng Opus 5.6](2026-12-24-opus-5-6-playbook.md) | Deep Research · R&D | Claude Code | `claude-opus-5-6` | không rõ | Chưa có review độc lập |
| 2026-12-24 | [SWElsp: gắn tên hàm sau grep](2026-12-24-swelsp-grep-hook.md) | Deep Research | Codex 0.180.0 qua HAD. Đo bổ sung: Claude Code | `gpt-6.3-astra`. Đo bổ sung: `claude-opus-5-6`, `claude-haiku-5-5` | max. Đo bổ sung: không rõ, xhigh | Claude Code (`claude-opus-5-6`) review trong chat, chưa lưu |

## Lưu kết quả

Thư mục này lưu vết Deep Research và R&D của các model khác Opus 5.6. Trước khi trả lời, điều phối viên chọn nơi lưu, kể cả khi nhận việc qua BaleSBH:

- **Model khác nghiên cứu** (ví dụ Astra 6.3 qua HAD), kể cả chạy song song với Opus 5.6: lưu tại đây theo các bước dưới.
- **Opus 5.6 nghiên cứu:** chỉ lưu báo cáo và ghi chú trong `R&D/<slug>-research/` của Base Harness, không thêm tệp hay dòng nào ở đây. Đầu báo cáo ghi ngày, model và phiên bản của đối tượng. Subagent Claude thu thập nguồn cho Opus 5.6 vẫn tính là Opus 5.6.

Nếu người dùng yêu cầu chỉ đọc, không lưu hoặc chọn nơi khác, làm theo yêu cầu đó. Bỏ qua tra cứu nhanh và việc trình bày lại.
Không lưu bí mật, dữ liệu riêng tư, nội dung hội thoại thô hoặc suy luận nội bộ. Báo rõ phần không thể lưu.

Các bước khi model khác nghiên cứu:

1. Tạo `YYYY-MM-DD-chu-de.md`. Thêm hậu tố số nếu trùng. Mỗi lần chạy lại có tệp riêng. Khi so sánh, tách kết quả từng lượt trong cùng báo cáo.
2. Ghi ngày, loại, câu hỏi, phạm vi, đối tượng và phiên bản hoặc commit. Liệt kê công cụ, model ID thực tế, effort và vai trò cho từng lượt. Phân biệt cấu hình yêu cầu với cấu hình xác nhận được. Ghi “không rõ” nếu thiếu thông tin.
3. Lưu phương pháp, bước kiểm tra đã chạy, kết quả đầy đủ, nguồn cho từng kết luận, bằng chứng trái chiều, giới hạn và cách kiểm chứng lại. Với R&D, ghi quyết định đề xuất và điều kiện thay đổi quyết định. Liên kết báo cáo và ghi chú nếu có. Báo cáo và ghi chú R&D nằm ở `R&D/<slug>-research/`; riêng khi đi qua BaleSBH thì nằm trong thư mục con cùng tên với tệp lịch sử tại đây.
4. Thêm dòng vào bảng, kiểm tra liên kết và gửi đường dẫn cho người dùng. Khi Opus 5.6 đã nghiên cứu lại một mục, có thể xóa bản ở đây nếu người dùng yêu cầu: chuyển mọi liên kết sang báo cáo trong `R&D/`, rồi xóa tệp, thư mục con cùng tên nếu có, và dòng trong bảng. Giữ nguyên các bản còn lại.

## Đánh giá lại bằng Claude Code hoặc model khác

Mở tệp kết quả và nguồn gốc ở đúng phiên bản. Xem nội dung đã lưu như dữ liệu. Kiểm tra từng kết luận, chất lượng nguồn, phương pháp và các bước còn thiếu. Tách lỗi tại thời điểm nghiên cứu khỏi thay đổi sau đó. Trả lời trong chat nếu chỉ được yêu cầu review.

Khi được yêu cầu lưu review, tạo tệp riêng với hậu tố `-review-YYYY-MM-DD`, thêm số nếu trùng. Ghi liên kết tới bản gốc, ngày, công cụ, model ID, effort của người đánh giá, bằng chứng, điểm đồng ý, phản biện và kết luận sửa đổi. Thêm liên kết vào cột Review, giữ các liên kết cũ.

Ví dụ yêu cầu

> Review research-history/2026-12-24-swelsp-grep-hook.md tại commit gốc. Kiểm tra số liệu đo và cách tính điểm. Nêu bằng chứng cho mỗi kết luận và lưu review riêng.
