Đây là câu trả lời trước đó của một AI cho bạn, ngày 24/12/2026. Nó báo kết quả một lần kiểm tra bằng Z3. Z3 là công cụ tự động kiểm tra xem một bộ quy tắc có tự mâu thuẫn không. Ở đây, bộ quy tắc là quyền của Agent trong Harness. "Worker" là một session Agent do session khác mở ra để làm việc phụ. "#074" là số hiệu của một quy tắc (constraint) vừa được thay đổi.

**Kết luận:** kiểm tra quyền bằng Z3 đã đạt. Thay đổi ở #074 không tạo xung đột trong mô hình quyền. Số bằng chứng formal hết hiệu lực giảm từ 3 xuống 2. "Hết hiệu lực" nghĩa là bằng chứng cũ không còn khớp với quy tắc hiện tại, nên cần chạy lại.

**Những gì đã làm**
- **Tải Z3 5.1.0.** Mã SHA-256 (dấu vân tay của file) khớp với mã đã ghi trong repo, nên file đúng là bản mong đợi. Z3 nằm trong thư mục tạm và không được cài vào máy.
- **Kiểm tra ba hành động:** viết test, sửa code và mở worker. Không hành động nào vừa được phép vừa bị cấm.
- **Phép thử ngược.** AI thêm một quy tắc xung đột giả định, và Z3 phát hiện đúng. Phép thử này cho thấy công cụ có khả năng bắt xung đột, nên kết quả "không xung đột" đáng tin hơn.
- **Worker thông thường** vẫn bị cấm mở worker khác.

**Việc đã ghi lại**
- AI cập nhật mã băm của #074 trong mô hình, ở cả hai bản của skill (bộ hướng dẫn cho Agent).
- Kết quả được ghi vào Registry (sổ đăng ký bằng chứng), vào #171 và vào #127. Hai mục này là hai bản ghi cải tiến của repo.

**Giới hạn**
- Lần này chỉ dùng Z3. AI chưa đối chiếu bằng cvc5, một công cụ tương tự.
- Z3 chỉ kiểm tra quyền của worker. Nó không chứng minh rằng một session mới sẽ tự nhận ra mình là worker. Phần đó cần chạy thử thật.

**Tình trạng kiểm tra**
- Kiểm tra thông thường: `RESULT: clean (exit 0)`. Nghĩa là không có sai lệch.
- Kiểm tra kèm formal: `RESULT: drift` (exit 1). "Drift" nghĩa là có chỗ lệch giữa bằng chứng và quy tắc. Lần này còn 2 mục lệch:
  - `worker-authority.tla` cần Java và TLC. TLC là công cụ kiểm tra mô hình viết bằng TLA+.
  - `worker-authority.replay` cần thêm Lean, Rocq và OCaml. Đây là các công cụ chứng minh và biên dịch.

**Đề xuất của AI:** chạy hai mục này trên máy đã từng chạy chúng, thay vì cài nhiều công cụ trên máy hiện tại. Máy đó cần có commit này trước. Vì vậy bạn sẽ phải push sau khi commit.

**Để đóng #127**, còn cần làm hai việc: chạy hai mục trên, và chạy lượt thử đề xuất 1, 2 trong một session mới.
