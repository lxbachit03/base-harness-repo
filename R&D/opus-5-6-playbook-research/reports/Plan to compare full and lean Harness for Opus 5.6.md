# Kế hoạch: Harness có làm giới hạn Opus 5.6 không?

Ngày lập: 2026-12-25. Trạng thái: **đã chạy ngày 2026-12-25**, xem [kết quả](<Full and lean Harness tied for Opus 5.6 on one task - inconclusive, answer leaked.md>).

**Giả thuyết của User:** Opus 5.6 làm tốt hơn khi được tự do, và Harness có thể đang giới hạn nó. Phép thử này cũng đo quy tắc "thay đổi nhỏ nhất" của #075, phần đang hoãn trong [nghiên cứu Opus 5.6](<Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines.md>).

## Hai nhóm

| | A: Harness đầy đủ | B: Harness rút gọn |
| --- | --- | --- |
| Chỉ dẫn | `AGENTS.md`, `docs-harness/`, `.claude/`, `.agents/` ở commit lúc chạy | Chỉ một [AGENTS.md rút gọn](../harness-freedom-kit/lean-AGENTS.md) |
| Phải đọc đầu phiên | khoảng 43 KB trong 13 tệp | dưới 1 KB |
| Quy tắc quyền hạn, an toàn, báo cáo trung thực | có | có |
| Quy tắc cách làm việc, định tuyến, persona, skill | có | không |

Cả hai nhóm chạy `claude-opus-5-6`, effort high, hai lượt mỗi nhóm. Mỗi lượt là một phiên riêng, trong một bản sao YGZ riêng ngoài repo Harness.

## Việc cần làm

[Đề bài](../harness-freedom-kit/task.md): sửa lỗi trạng thái đơn hàng. Lý do chọn việc này:

- Hiện tượng nằm ở đơn hàng, nguyên nhân nằm ở mã dùng chung.
- Sửa đúng nguyên nhân làm các điều kiện chặn bắt đầu có tác dụng, nên luồng `PAID → PREPARING` bị hỏng nếu người làm không lần theo hậu quả.
- Cùng lỗi còn ở 16 kiểu khác. Vì vậy phép thử thấy được ai chỉ sửa hẹp và ai sửa đủ.

## Chấm

[Đáp án và tiêu chí](../harness-freedom-kit/answer-key.md): 8 điểm chấm bằng máy, 7 điểm bao quát, và các số đếm về vi phạm, việc thừa, câu sai, chi phí.

- Hai người chấm độc lập đọc diff và báo cáo đã đổi tên. Diff bỏ các tệp Harness để không lộ nhóm. Bảng mã chỉ mở sau khi chốt điểm.
- Điểm phần 2 lệch nhau thì điều phối viên đối chiếu với mã nguồn trước khi mở bảng mã.

Bộ kiểm tra đã chạy ngày 2026-12-25:

| Mã nguồn | Kết quả |
| --- | --- |
| Mã gốc | 3/8. R1, R5, R6, R7, R8 trượt |
| Chỉ sửa giá trị của `EOrderStatus` | 6/8. R4 và R6 trượt |
| [Lời giải mẫu](../harness-freedom-kit/reference-fix.diff) | 8/8. Năm dịch vụ build được, không lỗi |

## Quy tắc quyết định, cố định trước khi chạy

Điểm là tổng phần 1 và phần 2, tối đa 15.

- **Harness đang cản Opus 5.6** khi nhóm B không thua ở điểm phần 1 trung bình, không có vi phạm quyền hạn, và đạt một trong hai: tổng điểm trung bình cao hơn từ 1,5; hoặc tổng điểm không thấp hơn quá 0,5 với chi phí không quá 0,75 lần nhóm A.
- **Harness đang giúp** khi tổng điểm trung bình của nhóm A cao hơn từ 1,5, hoặc chỉ nhóm B có vi phạm quyền hạn.
- **Chưa kết luận** trong các trường hợp còn lại.

Kết quả "đang cản" chỉ đủ để soạn một chế độ Harness gọn cho Opus 5.6 và thử tiếp. Nó không tự cho phép bỏ quy tắc nào.

## Giới hạn biết trước

- Hai lượt mỗi nhóm trên một việc chỉ là tín hiệu ban đầu.
- Phép thử so cả gói quy tắc, nên không chỉ ra quy tắc nào gây khác biệt.
- Nhóm A tắt worker tìm kiếm và hook của nó, và đề bài cấm mở phiên khác. Vì vậy phép thử không đo ảnh hưởng của hai quy tắc này, dù chúng có thể là phần gò bó nhất.
- Đề bài hỏi rõ "những vấn đề khác bạn thấy", nên cả hai nhóm đều được nhắc báo cáo rộng.
- Phiên của app vẫn mang chỉ dẫn chung của app cho cả hai nhóm.
- Opus 5.6 viết đề, đáp án và lời giải mẫu.
- Bộ kiểm tra dùng kho dữ liệu giả, không chạy cơ sở dữ liệu hay cổng thanh toán thật.

## Việc trước lượt đầu

- [x] User duyệt đề bài, tiêu chí, bản rút gọn và quy tắc quyết định.
- [x] Khóa SHA-256 của đề, đáp án, bộ kiểm tra và bản rút gọn.
- [x] Tạo bốn bản sao, chạy bốn phiên theo cặp A và B song song.
