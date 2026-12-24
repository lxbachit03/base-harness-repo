Đoạn này là phần mở đầu của một tài liệu nghiên cứu trong repo. Tài liệu nói về việc thử xem "Formal Methods" (nhóm kỹ thuật dùng toán và công cụ để chứng minh hoặc kiểm tra mã chạy đúng) có giúp Agent AI tìm lỗi tốt hơn không. Tài liệu chia việc thành nhiều giai đoạn đánh số. Bản bạn đọc là bản ngày 15/12/2026.

**Tình trạng hiện tại**
- Nghiên cứu đang tạm dừng, theo yêu cầu ngày 15/12/2026.
- Giai đoạn 12 đã xong, ở commit `070f14a`. Commit là một lần lưu thay đổi trong git.
- Giai đoạn tiếp theo là giai đoạn 13. Chỉ làm tiếp khi người dùng yêu cầu.
- Đây là tài liệu nghiên cứu. Nó không phải kế hoạch đang chạy.

**Những điều tài liệu không cho phép**
- Lộ trình này không cấp quyền triển khai, commit hay chạy các giai đoạn sau.
- Việc chuẩn hóa để dùng ngay dựa trên kết quả đến giai đoạn 12. Giai đoạn 18 sẽ xem lại quyết định đó khi có thêm bằng chứng.
- CI chỉ ở mức đánh giá, theo giai đoạn 7. CI là hệ thống tự chạy kiểm tra mỗi khi mã thay đổi.

**Kết quả của giai đoạn 12 (làm mốc so sánh)**
- Bài thử dùng YGZ phiên bản `b144931bfda55938676845ccfbb282b18b298a9c`. YGZ là bài toán mẫu về chia tiền coupon. Bài thử cũng dùng bản vá Discount của giai đoạn 10.
- Sáu phiên Agent đều đạt 2.354/2.354 ca thử, tính từ bản nháp.
- Bước rà soát có SMT làm thời gian trung vị tăng từ 86,3 giây lên 167,7 giây. SMT là một loại công cụ giải điều kiện logic tự động, ví dụ Z3. Bước này cũng bổ sung ba mô hình.
- Bài thử chưa đo được khả năng loại lỗi. Lý do: điểm đã chạm trần, nên không thấy được khác biệt.

**Giai đoạn 13: phát hiện lỗi được cài kín**

Câu hỏi: Agent dùng Formal Methods có tìm thêm được lỗi khó trong cùng thời gian rà soát không? Điểm tối đa ở giai đoạn 12 không trả lời được câu này, nên giai đoạn 13 cài lỗi có chủ ý vào mã rồi xem ai tìm ra.

1. Lấy ticket chia tiền coupon làm điểm khởi đầu.
   - Chuẩn bị các biến thể có lỗi, và một bản đúng để đo "báo nhầm".
   - Chọn lỗi mới.
   - Giữ đáp án, bộ chấm và lịch sử giải ngoài thư mục Agent, để Agent không nhìn thấy.
2. Trước khi chạy, chốt bốn thứ: biến thể, tiêu chí, cách tính thời gian, và quy tắc khi hết giờ.
   - Mỗi cặp dùng cùng đặc tả, nguồn, công cụ quan sát, mô hình Agent và ngân sách.
   - Phân nhóm ngẫu nhiên giữa các phiên mới.
3. Nhóm A rà soát theo cách thông thường. Nhóm B được dùng `$formal-verification`, một skill (bộ hướng dẫn cho Agent) về kiểm chứng hình thức.
   - Hai nhóm nhận cùng bản vá trong mỗi cặp.
   - Thu nhận xét của Agent trước khi tiết lộ kết quả.
4. Đối chiếu từng phát hiện với hành vi của mã C#. Đếm bốn thứ:
   - lỗi đúng, kèm đầu vào tái hiện được;
   - lỗi bỏ sót;
   - báo nhầm;
   - thời gian tới lỗi đúng đầu tiên.
   - Ghi riêng ba thứ: lượt hết giờ, công cụ không chạy được, và chi phí nếu đo được.

**Sản phẩm dự kiến:** một bộ đối chứng chạy lại được, kết quả theo từng cặp, và giới hạn của kết luận. Giao thức cũ chỉ để tham khảo. Giai đoạn 13 đo việc phát hiện lỗi trên mã có sẵn.
