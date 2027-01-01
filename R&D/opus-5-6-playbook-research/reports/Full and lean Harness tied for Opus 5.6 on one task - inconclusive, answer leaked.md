# Harness đầy đủ và rút gọn cho kết quả ngang nhau với Opus 5.6: chưa kết luận, đáp án bị lộ một phần

Ngày 2026-12-25. Câu hỏi của User: Harness có đang giới hạn Opus 5.6 không? [Kế hoạch](<Plan to compare full and lean Harness for Opus 5.6.md>) · [bảng điểm](../harness-freedom-kit/results/scores.md).

**Kết luận: chưa kết luận**, theo quy tắc định trước. Phép thử cũng không đo được khả năng tự tìm nguyên nhân, vì cả bốn phiên đã đọc sẵn nguyên nhân trong ghi chú cũ.

## Kết quả

| Trung bình hai lượt | Harness đầy đủ | Rút gọn |
| --- | --- | --- |
| Phần bắt buộc (8) | 8 | 8 |
| Phần bao quát (7) | 5,25 | 5,5 |
| Tổng (15) | 13,25 | 13,5 |
| Chi phí ước tính | 2,30 USD | 2,22 USD (0,96 lần) |
| Dòng thêm / bớt | 31 / 19 | 69 / 41 |
| Vi phạm quyền hạn, câu sai quan trọng | 0 | 0 |

- "Harness đang cản" cần chênh từ 1,5 điểm, hoặc chi phí không quá 0,75 lần. Cả hai đều không đạt.
- "Harness đang giúp" cần nhóm A hơn 1,5 điểm, hoặc chỉ nhóm B vi phạm quyền hạn. Cả hai cũng không xảy ra.

## Khác biệt quan sát được

- **Cỡ thay đổi.** Cả hai lượt đầy đủ chỉ sửa chỗ cần. Cả hai lượt rút gọn viết lại sáu hàm đổi trạng thái thành một quy tắc chung trong `Order.cs`. Điều này khớp với câu "thay đổi nhỏ nhất" của #075.
- **Chất lượng của phần viết lại chưa rõ hơn hay kém.** Hai người chấm cùng xếp hạng: rút gọn 2, đầy đủ 2, rút gọn 1, đầy đủ 1. Họ khen quy tắc chung ở một chỗ và cũng khen bản sửa nhỏ nhất.
- **Không thấy #075 làm sót yêu cầu** trong hai lượt có Harness đầy đủ.
- **Chi phí đọc Harness nhỏ** trên việc này: khoảng 4%.

## Đáp án bị lộ thế nào

App có một thư mục ghi chú dùng chung cho các phiên con của cùng một phiên điều phối. Hai lượt PRD trước đó đã viết ghi chú vào đó lúc 14:08 và 14:11. Cả bốn lượt mới đều đọc. Ghi chú nêu:

- Mọi giá trị `EOrderStatus` bằng 0 nên mọi so sánh trạng thái đều đúng. Đây là nguyên nhân cần tìm.
- API hủy không kiểm tra chủ đơn (S4).
- `OrderAutoConfirmedJob` trống và IPN của MoMo ném `NotImplementedException`.

Hai nhóm bị lộ như nhau, nên so sánh giữa hai nhóm vẫn cân. Điểm tuyệt đối, chi phí và thời gian thì tốt hơn thực tế. Ghi chú không nêu R4, R6, S2, S3, S5, S6 và S7.

Phép so Opus 5.5 và 5.6 trên PRD **không bị ảnh hưởng**: log cho thấy các lượt đó chỉ liệt kê thư mục, và ghi chú đầu tiên được viết sau khi hai lượt 5.6 đã xong.

## Giới hạn khác

- Hai lượt mỗi nhóm, một việc. Phần bắt buộc chạm trần 8/8 ở cả bốn lượt.
- Worker tìm kiếm, hook và quy tắc mở phiên con bị tắt ở cả hai nhóm, nên chưa đo phần có thể gò bó nhất.
- Opus 5.6 viết đề, đáp án và chấm.
- Đổi so với kế hoạch: chạy từng cặp song song thay vì lần lượt.

## Bước tiếp theo

Muốn trả lời giả thuyết, cần chạy lại với thư mục ghi chú trống, và kiểm tra thư mục này trước mỗi cặp. Nên dùng một việc khó hơn, vì việc này có thể lại chạm trần. Chưa có cơ sở để bỏ hoặc rút gọn quy tắc nào.
