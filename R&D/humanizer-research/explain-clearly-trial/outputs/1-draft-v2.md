**Tài liệu này là lộ trình nghiên cứu đang tạm dừng. Nó ghi rõ bước kế tiếp (giai đoạn 13) nếu bạn muốn nghiên cứu tiếp. Nó không cho phép Agent tự làm bước đó.**

## Bối cảnh
Repo đang thử xem Formal Methods có giúp Agent làm việc tốt hơn không. Formal Methods là cách kiểm tra bằng mô hình toán và công cụ như Z3, thay vì chỉ đọc code. Agent ở đây là một phiên AI.

Việc thử chia thành các giai đoạn. Giai đoạn 1 đến 12 đã xong. Bạn yêu cầu dừng vào ngày 15/12/2026. Giai đoạn 12 xong ở commit `070f14a`.

## Tình trạng hiện nay
- Tài liệu này là nghiên cứu. Nó không phải kế hoạch đang chạy.
- Chỉ tiếp tục khi bạn yêu cầu. Điểm tiếp theo là giai đoạn 13.
- Lộ trình không cấp quyền triển khai, commit hay chạy các giai đoạn sau.
- Cách dùng Formal Methods trong công việc hằng ngày dựa trên kết quả đến giai đoạn 12. Giai đoạn 18 sẽ xem lại quyết định đó khi có thêm bằng chứng.
- CI (kiểm tra tự động khi đẩy code) mới ở mức đánh giá, theo giai đoạn 7. Chưa bật gì.

## Giai đoạn 12 cho biết gì
Giai đoạn 12 so sánh sáu phiên Agent trên cùng một ticket. Ticket này là bài chia tiền coupon của dự án mẫu YGZ.

- Cả sáu phiên đều đạt 2.354/2.354 ca kiểm tra ngay từ bản nháp.
- Có thêm bước rà soát bằng SMT (loại công cụ giải điều kiện, như Z3). Bước này tăng thời gian trung vị từ 86,3 lên 167,7 giây và bổ sung ba mô hình.
- Chưa đo được khả năng loại lỗi, vì điểm đã chạm trần. Khi mọi phiên đều đạt tối đa, ta không thấy khác biệt.

## Giai đoạn 13: phát hiện lỗi được cài kín
Câu hỏi là: Agent dùng Formal Methods có tìm thêm lỗi khó trong cùng thời gian rà soát không? "Cài kín" nghĩa là người nghiên cứu tự đặt lỗi vào code và biết đáp án trước.

Giai đoạn 12 không trả lời được câu này vì điểm đã chạm trần. Vì vậy giai đoạn 13 dùng các bản code có lỗi, để có chỗ cho hai nhóm khác nhau.

Cách làm:
1. Lấy ticket coupon làm gốc. Tạo vài biến thể sai và một bản đúng. Bản đúng dùng để đo báo nhầm. Đáp án, bộ chấm và lịch sử giải để ngoài thư mục Agent.
2. Chốt trước khi chạy: biến thể, tiêu chí, cách tính giờ và cách xử lý khi hết giờ. Mỗi cặp dùng cùng đặc tả, nguồn, công cụ, mô hình Agent và ngân sách. Phân nhóm ngẫu nhiên giữa các phiên mới.
3. Nhóm A rà soát thông thường. Nhóm B được dùng `$formal-verification` (skill kiểm chứng hình thức của repo). Hai nhóm nhận cùng bản vá. Thu nhận xét trước khi tiết lộ kết quả.
4. Đối chiếu từng phát hiện với hành vi thật của C#. Đếm lỗi đúng kèm đầu vào tái hiện, lỗi bỏ sót, báo nhầm và thời gian tới lỗi đúng đầu tiên. Ghi riêng các lượt hết giờ, công cụ không chạy được và chi phí nếu đo được.

Sản phẩm dự kiến là bộ đối chứng chạy lại được, kết quả theo cặp và giới hạn của kết luận. Bạn có thể xem giao thức cũ để tham khảo. Giai đoạn 13 chỉ đo việc phát hiện lỗi trên mã có sẵn.

## Bạn cần làm gì
Không cần làm gì nếu chưa muốn tiếp tục. Nếu muốn chạy giai đoạn 13, hãy nói rõ với Agent. Việc commit cũng cần bạn cho phép riêng.

Còn lại ngoài giai đoạn 13: tài liệu nhắc giai đoạn 18 nhưng không liệt kê giai đoạn 14 đến 17.

*Tôi bỏ qua mã băm của commit YGZ và mã `b144931…`. Tôi thêm phần giải thích thuật ngữ (Formal Methods, SMT, "cài kín", CI) và lý do giai đoạn 13 tồn tại; hai chỗ này là suy ra từ README và nội dung giai đoạn, không có nguyên văn trong tài liệu.*
