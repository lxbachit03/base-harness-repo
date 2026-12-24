**Câu trả lời trước nói: kiểm tra quyền bằng Z3 đã đạt, nhưng việc đóng #127 chưa xong.** Còn hai mục phải chạy trên máy khác, và một lượt thử trong session mới.

## Z3 là gì và đã kiểm tra gì
Z3 là công cụ giải logic. Nó tìm xem một bộ quy tắc có tự mâu thuẫn không.
Thay đổi ở #074 (một quy tắc của Harness) không tạo xung đột trong mô hình quyền.
Số bằng chứng formal hết hiệu lực giảm từ 3 xuống 2.

## Cách kiểm tra
- Z3 5.1.0 được tải về. Mã SHA-256 của file khớp với mã đã ghi trong repo. Z3 nằm trong thư mục tạm và không được cài vào máy.
- Ba hành động được kiểm tra: viết test, sửa code, mở worker. Không hành động nào vừa được phép vừa bị cấm.
- Phép thử ngược: AI thêm một quy tắc xung đột giả định, và Z3 phát hiện đúng. Phép này cho thấy công cụ có khả năng bắt xung đột.
- Worker thông thường vẫn bị cấm mở worker khác.

AI cũng cập nhật mã băm của #074 trong mô hình, ở cả hai bản skill. Kết quả được ghi vào Registry, #171 và #127.

## Giới hạn
- Lần này chỉ dùng Z3. Chưa đối chiếu bằng cvc5 (một công cụ giải logic khác).
- Z3 chỉ kiểm tra quyền của worker. Nó không chứng minh session mới sẽ nhận ra mình là worker. Việc đó cần chạy thử thật.

## Tình trạng kiểm tra
- Kiểm tra thông thường: `RESULT: clean (exit 0)`. Không có sai lệch.
- Kiểm tra kèm formal: `RESULT: drift` (exit 1). Còn hai mục chưa xong:
  - `worker-authority.tla` cần Java và TLC (công cụ kiểm tra mô hình).
  - `worker-authority.replay` cần thêm Lean, Rocq và OCaml.

## Bạn cần làm gì
AI khuyên chạy hai mục này trên một máy đã từng chạy chúng. Cách này tránh cài nhiều công cụ trên máy hiện tại.
Máy đó cần có commit này trước. Vì vậy bạn phải push sau khi commit.

Để đóng #127, cần ba việc:
1. Chạy `worker-authority.tla`.
2. Chạy `worker-authority.replay`.
3. Thử đề xuất 1 và 2 trong một session mới.

*Tôi lược bỏ chi tiết các bản skill. Tôi thêm phần giải thích Z3, cvc5, TLC và phép thử ngược từ kiến thức chung. Tôi không mở #171 và #127, nên chưa rõ "đề xuất 1, 2" cụ thể là gì.*
