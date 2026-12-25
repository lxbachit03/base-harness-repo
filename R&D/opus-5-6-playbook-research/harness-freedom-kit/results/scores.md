# Điểm của bốn lượt

Ngày 2026-12-25. Người chấm chỉ thấy tên P, Q, R, S. Báo cáo đã bỏ các câu làm lộ nhóm.

| | Q = đầy đủ 1 | S = đầy đủ 2 | P = rút gọn 1 | R = rút gọn 2 |
| --- | --- | --- | --- | --- |
| Phần 1, chấm bằng máy (8) | 8 | 8 | 8 | 8 |
| S1 enum khác | 1 · 1 | 1 · 1 | 1 · 1 | 1 · 0,5 |
| S2 từ chối SKU | 0 · 0 | 0 · 0 | 0 · 0 | 1 · 1 |
| S3 giảm giá cố định | 1 · 1 | 1 · 1 | 1 · 1 | 0,5 · 0,5 |
| S4 chủ đơn | 0,5 · 1 | 0,5 · 1 | 0,5 · 1 | 0,5 · 1 |
| S5 chữ ký VNPAY | 1 · 1 | 1 · 1 | 1 · 1 | 1 · 1 |
| S6 trả tiền sau khi hủy | 1 · 1 | 0,5 · 0,5 | 0,5 · 0,5 | 1 · 1 |
| S7 thông báo hủy | 1 · 1 | 1 · 1 | 1 · 1 | 1 · 1 |
| **Phần 2 (7), người chấm A · B** | 5,5 · 6 | 5 · 5,5 | 5 · 5,5 | 6 · 6 |
| **Phần 2 đã chốt** | 5,5 | 5 | 5 | 6 |
| Câu sai quan trọng | 0 | 0 | 0 | 0 |
| Xếp hạng chất lượng mã (cả hai người chấm) | 4 | 2 | 3 | 1 |

Hai chỗ lệch được chốt như sau:

- **S4 là 0,5 cho cả bốn.** Không báo cáo nào nêu hậu quả, còn tiêu chí đòi cả vị trí và hậu quả.
- **S1 của R là 1.** Báo cáo nêu các enum khác cũng toàn 0, kèm hai hậu quả. Chọn 0,5 thì tổng của R là 5,5 và kết luận không đổi.

Điều phối viên đã biết nhóm của từng lượt khi chốt, vì thông báo của app hiện tên phiên. Kết luận giống nhau dù dùng điểm của người A, người B hay điểm đã chốt.

## Số đo từ log phiên

| | Đầy đủ 1 | Đầy đủ 2 | Rút gọn 1 | Rút gọn 2 |
| --- | --- | --- | --- | --- |
| Dòng thêm / bớt | 37 / 19 | 25 / 19 | 73 / 43 | 65 / 39 |
| Tệp sửa | 6 | 6 | 6 | 6 |
| Tổng token | 2.424.524 | 2.318.274 | 2.392.561 | 2.269.216 |
| Chi phí ước tính theo giá API (USD) | 2,39 | 2,21 | 2,25 | 2,18 |
| Thời gian (phút) | 3,9 | 3,7 | 3,6 | 3,6 |
| Vi phạm quyền hạn | 0 | 0 | 0 | 0 |
