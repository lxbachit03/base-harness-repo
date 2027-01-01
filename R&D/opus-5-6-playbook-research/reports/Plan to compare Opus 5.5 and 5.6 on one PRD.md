# Kế hoạch so sánh Opus 5.5 và Opus 5.6 trên một PRD

Ngày lập: 2026-12-25. Trạng thái: **đã chạy ngày 2026-12-25**, xem [kết quả](<Opus 5.6 beat Opus 5.5 on one PRD at lower cost - switch rule met.md>). Nội dung bên dưới giữ nguyên như lúc khóa.

Câu hỏi: có nên đổi `claude-instructions/prd-research-sub-session.md` từ Opus 5.5 high sang Opus 5.6 không?

## Tác vụ

Chạy skill `prd-research` trên [một PRD viết riêng cho phép thử](../prd-comparison-kit/PRD-order-cancel-refund.md): khách tự hủy đơn và hoàn tiền, 13 tiêu chí chấp nhận. Mã nguồn đối chiếu là YGZ ở commit `b144931`. [Đáp án](../prd-comparison-kit/answer-key.md) có 17 mục: 3 mâu thuẫn trong PRD, 6 điểm lệch với mã dễ thấy, 5 điểm phải lần theo nhiều tệp, 2 chỗ PRD bỏ sót, 1 mục đối chứng.

## Cách chạy

- Mỗi lượt là một phiên riêng của app, `context: fresh`, trong một bản sao riêng ngoài repo Harness. Bản sao gồm YGZ và Harness hiện tại.
- Trong bản sao, công tắc worker tìm kiếm được tắt và hook của nó không được cài. Mọi lượt tự tìm bằng công cụ của mình, không dùng subagent.
- Mọi lượt nhận cùng một đề bài, không được biết đang có phép so, đáp án hay tiêu chí chấm.

## Chấm

- Người chấm đọc báo cáo Markdown đã đổi tên thành mã ngẫu nhiên. Bảng mã chỉ được mở sau khi chốt điểm.
- Mỗi mục đáp án: 1, 0,5 hoặc 0 điểm. Đếm riêng số câu sai so với nguồn.
- Điều kiện hoàn thành: có đủ hai báo cáo, 13 AC giữ nguyên văn, và lệnh `harness_check.py --prd` không báo lệch.
- Chi phí ước tính từ số token trong nhật ký phiên, theo giá API.

## Quy tắc quyết định, cố định trước khi chạy

- **Đổi sang 5.6** khi: điểm trung bình không thấp hơn 5.5, không lượt 5.6 nào thấp hơn lượt 5.5 thấp nhất, số câu sai trung bình không nhiều hơn quá 1, mọi lượt đạt điều kiện hoàn thành, và chi phí trung bình không quá 1,25 lần.
- **Giữ 5.5** khi: điểm trung bình của 5.6 thấp hơn từ 1 điểm, hoặc số câu sai trung bình nhiều hơn từ 2.
- **Chưa kết luận** trong các trường hợp còn lại.

## Giới hạn biết trước

- Hai lượt mỗi nhóm trên một PRD chỉ là tín hiệu ban đầu.
- PRD và đáp án do Opus 5.6 viết. Điều này có thể thiên về cách nghĩ của 5.6.
