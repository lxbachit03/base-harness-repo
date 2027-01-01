# Opus 5.6 tốt hơn Opus 5.5 trên một PRD và rẻ hơn: đạt quy tắc đổi

Ngày chạy: 2026-12-25. [Kế hoạch và quy tắc](<Plan to compare Opus 5.5 and 5.6 on one PRD.md>) · [PRD](../prd-comparison-kit/PRD-order-cancel-refund.md) · [Đáp án](../prd-comparison-kit/answer-key.md) · [Báo cáo ẩn tên và bản chấm](../prd-comparison-kit/results/)

**Kết luận: đạt mọi điều kiện "Đổi sang 5.6" đã định trước khi chạy.** Mỗi model chỉ có hai lượt trên một PRD, nên đây là tín hiệu ban đầu. Cùng ngày, User chọn đổi `prd-research-sub-session.md` sang Opus 5.6 high (#242).

## Kết quả

Mọi lượt chạy ở effort high.

| | 5.5, lượt 1 | 5.5, lượt 3 | 5.6, lượt 2 | 5.6, lượt 4 |
| --- | --- | --- | --- | --- |
| Mã khi chấm | kiwi | plum | fig | pear |
| Điểm trên 17 | 16 | 15 | 17 | 16,5 |
| Câu sai có ảnh hưởng | 2 | 2 | 1 | 1 |
| Câu sai, tính cả lỗi nhỏ | 3 | 3 | 4 | 1 |
| Đạt điều kiện hoàn thành | có | có | có | có |
| Token (triệu, gồm đọc cache) | 22,2 | 14,4 | 7,0 | 6,0 |
| Token đầu ra (nghìn) | 100 | 87 | 74 | 76 |
| Chi phí ước tính (USD) | 8,65 | 6,76 | 6,90 | 6,59 |
| Thời gian (phút) | 16,4 | 13,5 | 11,5 | 11,6 |

| Điều kiện | 5.5 | 5.6 | Đạt |
| --- | --- | --- | --- |
| Điểm trung bình không thấp hơn | 15,5 | 16,75 | có |
| Lượt 5.6 thấp nhất không dưới lượt 5.5 thấp nhất | 15 | 16,5 | có |
| Câu sai trung bình không nhiều hơn quá 1 | 2 (3 nếu tính lỗi nhỏ) | 1 (2,5) | có |
| Mọi lượt hoàn thành | 2/2 | 2/2 | có |
| Chi phí không quá 1,25 lần | 7,71 | 6,75 (0,88 lần) | có |

## Điểm khác nhau

Mười bốn trong 17 mục, cả bốn lượt đều được điểm tối đa. Khác biệt nằm ở ba mục:

- **K1, mọi trạng thái đơn đều bằng 0.** Lượt 3 (5.5) thấy các giá trị bằng 0 nhưng vẫn kết luận AC-02 "Đúng với mã". Đây là lỗi nặng nhất: đội phát triển sẽ tin rằng đơn đang giao không hủy được. Ba lượt kia tìm đúng.
- **K17, khách trả tiền xong sau khi đơn đã hủy.** Cả hai lượt 5.6 nêu rủi ro này. Cả hai lượt 5.5 bỏ sót.
- **K10, số đã bán của sự kiện luôn cộng 1.** Lượt 4 (5.6) thấy nhưng cho rằng hai bên khớp nhau, nên được 0,5. Đây là mục duy nhất 5.6 kém hơn.

Câu sai có ảnh hưởng của 5.6: lượt 2 nói web khách cho chọn MoMo, trong khi nút đó bị tắt (`payment-method-selector.tsx:109`); lượt 4 nói số lượng sự kiện trong giỏ luôn là 1 (`ShoppingCart.cs:76-85` cho phép cộng thêm).

## Cách chấm

- Thông báo hoàn thành của các phiên có nêu tên phiên, nên điều phối viên không còn "mù". Vì vậy hai subagent chấm độc lập trên bốn báo cáo đã đổi tên, theo thứ tự đọc ngược nhau. Model yêu cầu là `sonnet` và `opus`.
- Hai bản chấm trùng nhau ở mọi mục đáp án. Danh sách câu sai khác nhau ở vài lỗi nhỏ. Điều phối viên đối chiếu các câu này với nguồn, rồi chốt hai cách đếm trước khi mở bảng mã.
- Dòng "tính cả lỗi nhỏ" gồm mọi câu sai đã xác nhận trong nguồn, kể cả trích sai dòng, do ít nhất một người chấm nêu.
- PRD và đáp án giữ nguyên SHA-256 từ trước khi chạy. Nhật ký của bốn phiên không có lần nào nhắc tới đáp án hay bản gốc.

## Giới hạn

- Hai lượt mỗi nhóm trên một PRD và một repo. Chưa có kiểm định thống kê.
- Opus 5.6 viết PRD và đáp án. Bộ đề này có thể hợp với cách nghĩ của 5.6, và một người chấm dùng model Opus.
- Điểm gần chạm trần, nên phép thử phân biệt kém ở các mục dễ.
- Chỉ chấm bản Markdown. Chưa so chất lượng trình bày HTML hay `ticket-DoD.md`.
- Worker tìm kiếm của Harness được tắt trong các bản sao, nên chi phí ở phiên thật có thể khác.
- Chi phí tính theo giá API: 4 USD đầu vào, 20 USD đầu ra, 0,20 USD đọc cache và 8 USD ghi cache một giờ cho mỗi triệu token.
