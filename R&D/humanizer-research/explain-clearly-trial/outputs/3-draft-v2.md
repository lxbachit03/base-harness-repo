**Kết quả chính: bằng Z3 (một công cụ kiểm tra logic), Agent xác nhận rằng thay đổi ở quy tắc #074 không làm các quy tắc về quyền mâu thuẫn nhau. Phần còn dang dở là hai kiểm tra khác cần công cụ chưa cài. Hồ sơ #127 chưa đóng được vì hai kiểm tra đó và hai lượt thử trong session mới.**

## Bối cảnh
Repo có các quy tắc cho Agent, gọi là constraint. #074 nói về vai trò của một session và có thêm câu mới: session do session khác tạo ra là worker (session phụ). Agent muốn biết câu mới có làm quy tắc quyền xung đột không. Bằng chứng kiểu này gọi là bằng chứng formal (kiểm chứng bằng toán). Nó "hết hiệu lực" khi quy tắc nguồn đổi. Số bằng chứng hết hiệu lực giảm từ 3 xuống 2.

## Việc đã làm
- Tải Z3 5.1.0 vào thư mục tạm. Mã SHA-256 (dấu vân tay của file) khớp với mã ghi trong repo. Z3 không được cài vào máy.
- Kiểm tra ba hành động: viết test, sửa code, mở worker. Không có trường hợp nào vừa được phép vừa bị cấm.
- Phép thử ngược: Agent thêm một quy tắc xung đột giả. Z3 phát hiện đúng, nên phép kiểm tra có tác dụng.
- Worker thông thường vẫn bị cấm mở worker khác.
- Agent cập nhật mã băm của #074 trong mô hình ở cả hai bản skill. Kết quả được ghi vào Registry (danh sách bằng chứng), vào #171 và vào #127.

## Giới hạn
- Chỉ dùng Z3. Chưa đối chiếu bằng cvc5, một công cụ tương tự.
- Z3 chỉ kiểm tra quyền của worker. Nó không chứng minh session mới tự nhận ra mình là worker. Việc đó cần chạy thử thật.

## Tình trạng kiểm tra
- Kiểm tra thông thường: `RESULT: clean (exit 0)`.
- Kiểm tra kèm formal: `RESULT: drift` (exit 1), vì còn hai mục chưa chạy lại:
  - `worker-authority.tla` cần Java và TLC (công cụ kiểm tra mô hình TLA+).
  - `worker-authority.replay` cần thêm Lean, Rocq và OCaml (các công cụ chứng minh).

## Bạn cần làm gì
Agent khuyên chạy hai mục này trên máy đã từng chạy chúng, thay vì cài nhiều công cụ ở máy này. Máy kia cần có commit này trước. Vì vậy bạn phải push sau khi commit.

Để đóng #127, còn cần hai mục trên và lượt thử "đề xuất 1" và "đề xuất 2" trong session mới. Hai đề xuất đó là:
1. Khi worker tìm kiếm bị chặn khởi động, Agent tự dùng subagent Explore và báo một dòng.
2. Session do session khác mở được coi là worker.

Cập nhật từ hồ sơ #127 (tôi bổ sung, không có trong câu trả lời gốc): hồ sơ hiện ghi các kiểm tra TLA+ và replay đã chạy lại và đạt, hai lượt thử session mới đã chạy, và trạng thái là hoàn thành. Việc đó có thể xảy ra sau câu trả lời này.

*Tôi bỏ qua việc đặt tên hai file `.tla` và `.replay` ngoài tên gốc. Tôi thêm lời giải thích thuật ngữ, nội dung hai đề xuất và cập nhật từ #127.*
