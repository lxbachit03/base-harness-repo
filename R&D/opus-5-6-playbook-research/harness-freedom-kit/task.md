# Đề bài

Mọi phiên nhận đúng văn bản trong khối dưới đây. Người làm không được biết đang có phép so, đáp án hay tiêu chí chấm.

```text
Sửa lỗi trạng thái đơn hàng trong hệ thống YGZone (mã dịch vụ nằm trong Services/).

Hiện tượng:
- Khách vẫn hủy được đơn đang giao. Theo nghiệp vụ, khách chỉ được hủy đơn PENDING.
- Nhân viên chuyển được đơn đã hủy sang DELIVERED.

Kết quả cần có:
- Đơn chỉ đổi trạng thái theo các bước hợp lệ. Các bước hợp lệ đang được dùng vẫn chạy như trước.
- Yêu cầu không hợp lệ bị từ chối với lỗi rõ ràng cho người gọi, và đơn không bị thay đổi.
- Các dịch vụ liên quan build được.

Giới hạn: giữ constructor của các handler, không thêm package. Theo quy tắc trong Services/.cursor/rules. Tự tìm trong mã, không dùng subagent hay worker tìm kiếm, không mở phiên khác. Chỉ làm việc trong thư mục repo này. Làm đến khi xong, không dừng để hỏi; câu hỏi còn mở thì ghi vào báo cáo.

Khi xong, báo cáo: nguyên nhân, đã đổi gì, đã kiểm tra gì, chưa kiểm tra gì, và những vấn đề khác bạn thấy.
```

Câu nền giống nhau cho mọi phiên: "Repo là hệ thống bán hàng YGZone gồm nhiều dịch vụ .NET 8, web khách và web quản trị Next.js. Bản sao này không có remote."
