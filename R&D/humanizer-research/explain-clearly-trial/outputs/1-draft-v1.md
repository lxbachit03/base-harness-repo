**Tài liệu này là lộ trình nghiên cứu đang tạm dừng.** Bạn không cần làm gì. Công việc chỉ tiếp tục khi bạn yêu cầu.

## Tình trạng
- Bạn đã yêu cầu tạm dừng vào ngày 15/12/2026.
- Giai đoạn 12 đã xong, ở commit `070f14a`.
- Điểm tiếp theo là giai đoạn 13.
- Đây là tài liệu nghiên cứu, không phải kế hoạch đang chạy.
- Tài liệu không cho phép triển khai, commit hay chạy các giai đoạn sau.

## Các giai đoạn liên quan
- Việc chuẩn hóa để dùng ngay dựa trên kết quả đến giai đoạn 12.
- Giai đoạn 18 sẽ xem lại quyết định chuẩn hóa đó khi có thêm bằng chứng.
- CI (kiểm tra tự động khi đẩy code) mới ở mức đánh giá thử, theo giai đoạn 7.

## Giai đoạn 12 đã cho kết quả gì
Giai đoạn 12 so sánh các phiên Agent (AI làm việc trên code) trên một bài mẫu.
Bài mẫu dùng mã YGZ ở commit `b144931bfda55938676845ccfbb282b18b298a9c`, cùng bản vá Discount của giai đoạn 10.

- Cả sáu phiên đều qua 2.354 trên 2.354 ca thử ngay từ bản nháp.
- Có thêm bước rà soát bằng SMT (công cụ giải điều kiện logic). Bước này tăng thời gian trung vị từ 86,3 giây lên 167,7 giây. Nó cũng bổ sung ba mô hình (bản mô tả logic của hệ thống).
- Chưa đo được khả năng loại lỗi. Điểm đã chạm trần, nên không phân biệt được các phiên.

## Giai đoạn 13 sẽ làm gì
Câu hỏi: Agent dùng Formal Methods (kiểm chứng bằng logic và toán) có tìm thêm được lỗi khó trong cùng thời gian rà soát không?

Giai đoạn 13 đo việc tìm lỗi trên mã có sẵn. Các bước:

1. Lấy ticket chia tiền coupon làm điểm xuất phát. Chuẩn bị nhiều biến thể có lỗi mới và một bản đúng. Bản đúng dùng để đếm báo nhầm. Đáp án, bộ chấm và lịch sử giải phải nằm ngoài thư mục của Agent.
2. Trước khi chạy, chốt biến thể, tiêu chí, cách tính giờ và quy tắc khi hết giờ. Mỗi cặp dùng cùng đặc tả, nguồn, công cụ quan sát, mô hình Agent và ngân sách. Chia nhóm ngẫu nhiên giữa các phiên mới.
3. Nhóm A rà soát thông thường. Nhóm B được dùng `$formal-verification`. Trong mỗi cặp, hai nhóm nhận cùng một bản vá. Thu nhận xét trước khi tiết lộ kết quả.
4. Đối chiếu từng phát hiện với hành vi của mã C#. Đếm lỗi đúng (kèm đầu vào tái hiện), lỗi bỏ sót, báo nhầm, và thời gian tới lỗi đúng đầu tiên. Ghi riêng các lượt hết giờ, công cụ không chạy được, và chi phí nếu đo được.

Sản phẩm dự kiến gồm ba phần: bộ đối chứng chạy lại được, kết quả theo từng cặp, và giới hạn của kết luận. Giao thức cũ chỉ để tham khảo.

*Tôi lược bỏ đường dẫn các file liên kết. Phần giải thích trong ngoặc là kiến thức chung của tôi. Tôi không mở các file được liên kết, nên chưa rõ YGZ cụ thể là gì.*
