# PRD: Khách tự hủy đơn và hoàn tiền

Phiên bản 1.0 · Người viết: BA nhóm Ordering · Hệ thống: YGZone (web khách, web quản trị, các dịch vụ)

## 1. Mục tiêu

Hiện khách phải gọi tổng đài để hủy đơn đã thanh toán. Tính năng này cho khách tự hủy trên web và nhận lại tiền, để giảm số cuộc gọi hỗ trợ.

## 2. Phạm vi

- Web khách: trang chi tiết đơn hàng.
- Web quản trị: danh sách đơn và báo cáo doanh thu.
- Áp dụng cho mọi phương thức thanh toán hệ thống đang hỗ trợ.
- Không gồm: đổi hàng, trả hàng sau khi đã nhận.

## 3. Luồng chính

1. Khách mở chi tiết đơn, bấm "Hủy đơn" và chọn lý do.
2. Hệ thống kiểm tra điều kiện hủy.
3. Hệ thống hủy đơn, trả hàng về kho và trả lại mã giảm giá.
4. Nếu đơn đã thanh toán, hệ thống gửi yêu cầu hoàn tiền sang cổng thanh toán. Khi hoàn xong, đơn chuyển sang trạng thái `REFUNDED`.
5. Khách nhận tiền trong 3 đến 5 ngày làm việc.

## 4. Lý do hủy

| Mã | Nội dung |
| --- | --- |
| R1 | Tôi muốn đổi địa chỉ nhận hàng |
| R2 | Tôi muốn đổi sản phẩm |
| R3 | Tôi tìm được giá tốt hơn |
| R4 | Thời gian giao quá lâu |
| R5 | Lý do khác (nhập tự do, tối đa 200 ký tự) |

## 5. Tiêu chí chấp nhận

- **AC-01** Trong 30 phút kể từ lúc tạo đơn, khách hủy được đơn ở trạng thái `PENDING` hoặc `PAID`. Nút "Hủy đơn" và đồng hồ đếm ngược hiển thị trong thời gian này.
- **AC-02** Đơn từ `PREPARING` trở đi không hủy được: API trả lỗi `Order.CannotCancelOrder` và đơn giữ nguyên trạng thái. Kiểm tra này đã có sẵn, chỉ cần giữ nguyên.
- **AC-03** Khách chỉ hủy được đơn của chính mình, như hiện nay.
- **AC-04** Hết 30 phút mà khách không hủy thì hệ thống tự xác nhận đơn `PENDING`, như hiện nay, kể cả khi khách đã đóng trình duyệt.
- **AC-05** Đơn trả qua VNPAY được hoàn 100% số tiền khách đã trả, qua chính cổng VNPAY, dùng mã giao dịch VNPAY đã lưu trên đơn.
- **AC-06** Đơn trả qua MoMo được hoàn theo cùng cách với VNPAY.
- **AC-07** Khách nhận được tiền hoàn chậm nhất 24 giờ sau khi hủy.
- **AC-08** Khi hủy đơn ở bất kỳ trạng thái nào được phép, số lượng từng sản phẩm được cộng lại vào kho. Hàng sự kiện được cộng lại vào số giữ cho sự kiện, và số đã bán của sự kiện giảm tương ứng.
- **AC-09** Nếu đơn có dùng mã giảm giá, mã được cộng lại 1 lượt dùng.
- **AC-10** Khách phải chọn một trong 4 lý do ở mục 4. Lý do được lưu cùng đơn và hiển thị cho quản trị viên.
- **AC-11** Đơn đã hủy có trạng thái cuối là `CANCELLED`, hiển thị nhãn màu đỏ ở web khách và web quản trị.
- **AC-12** Khách nhận email và thông báo trong ứng dụng khi hủy thành công. Quản trị viên nhận thông báo trong ứng dụng.
- **AC-13** Báo cáo doanh thu trên web quản trị không tính đơn đã hủy.
