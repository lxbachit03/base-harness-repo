# WeCopyTrade.BE · Prompt nâng cấp Harness lên 2.2.0

Mở phiên Agent tại `E:\lfglobaltech\harness-v8\WeCopyTrade.BE`.
Đọc [handoff 2.2.0](WeCopyTrade.BE-Harness-Handoff-2.2.0.md).
Bản xem trước đã chạy ở chế độ chỉ đọc. Chưa thử trên bản sao WeCopyTrade.BE.
Chỉ gửi khối sau khi muốn cấp quyền áp dụng trong phiên Consumer.

~~~text
Nâng cấp toàn bộ Harness dùng chung của WeCopyTrade.BE từ mốc Base d3b6c60dc7057843823c2c41a0b05b14c8dd080e lên tag 2.2.0 tại commit d30fb3ec88c02c4266cc6bf9663be61515dbfe6e. Base nằm ở E:\personal\base-harness-repo. Đọc E:\personal\base-harness-repo\consumer-handoffs\WeCopyTrade.BE-Harness-Handoff-2.2.0.md và thực hiện theo đó.

Hoàn thành Session retrieval tại Consumer. Xác nhận commit, tag và mốc đã cài. Dùng bản xuất từ tag để tránh thay đổi cục bộ ngoài phạm vi của Base. Lập lại hai kế hoạch và xác nhận mã băm đầu vào như mục 3. Không dùng số liệu bản thử 2.1.0 làm điều kiện nghiệm thu 2.2.0. Nếu đã ở commit đích thì chỉ kiểm tra và báo kết quả.

Trong phiên này tôi cho phép sao lưu ngoài hai repo và cập nhật Harness cá nhân theo phạm vi handoff khi đầu vào khớp và đã kiểm tra diff. Phạm vi dự kiến gồm 158 tệp chép, hai tệp gộp và một xung đột. Giữ cây riêng trong docs-harness/INDEX.md. Giữ Code Mode worker ở trạng thái tắt trong docs-harness/claude-instructions/research-subagents.md. Với docs-harness/tickets/README.md, giữ nội dung Consumer và chỉ thêm phần Runtime evidence when solving cùng liên kết về INDEX theo mục 2. Nếu thay đổi phạm vi, xuất hiện xung đột khác hoặc chưa chắc bảo toàn tùy chỉnh, dừng phần liên quan và báo rõ trước khi ghi.

Không thay đổi mã ứng dụng, AGENTS.md, thiết lập host, công tắc, nội dung ticket, DoD, dữ liệu riêng, kế hoạch active và completed, hồ sơ kiểm chứng hay tệp skip. Không khởi tạo Registry hoặc kho runtime. Không cài phụ thuộc, sửa cấu hình Git, stage, commit, tag hoặc push.

Dùng checker 2.2.0 để so sánh trước và sau theo từng phát hiện, kiểm tra đủ hai cây skill, các hash đã sao lưu và dữ liệu được bảo vệ bằng --before. Chỉ ghi SHA commit đích vào docs-harness/.base-revision khi đạt nghiệm thu. Xác minh lại sau khi ghi mốc. Nếu thất bại, thực hiện quy trình phục hồi ở mục 5, giữ mọi thay đổi xen giữa. Báo mốc cũ và mới, tệp đã ghi, ba kết quả gộp, vị trí sao lưu, kiểm tra đã chạy và sai lệch còn lại.
~~~
