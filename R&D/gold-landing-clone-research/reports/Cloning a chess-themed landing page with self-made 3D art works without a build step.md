# Dựng lại trang chủ chủ đề cờ vua bằng hình 3D tự làm, không cần bước build

[Ghi chú kỹ thuật](<../research_notes/Cloning a chess-themed landing page with self-made 3D art works without a build step/build-notes.md>) · [Lịch sử](../../../research-history/2026-12-25-gold-landing-clone.md)

Ngày 24 và 25/12/2026. Người dùng muốn có một trang giống trang chủ wegolden.com nhất có thể. Kết quả là trang DemoGold viết bằng HTML, CSS và JavaScript thuần. Bố cục và nhịp chuyển động theo trang gốc; tên, logo, chữ, số liệu và hình đều là bản tạm tự làm.

Bản lưu nằm ở `mock-sources/gold-landing/`. Git bỏ qua thư mục này, nên nó chỉ có trên máy này.

## 1. Tìm hiểu trang gốc

Chỉ xem phần công khai bằng trình duyệt có sẵn. Không đăng nhập, không điền form. JavaScript của trang chủ không nén nên đọc thẳng được, không cần REA.

| Mặt | Nhận xét |
| :--- | :--- |
| Công nghệ | WordPress với theme riêng, sau Cloudflare, 20 ngôn ngữ. Hiệu ứng dùng GSAP 3.15 và Lenis 1.3.4 |
| Khu khách hàng | Angular 20.3. Mã mang tên `b2core`, có thể là sản phẩm B2CORE mua ngoài |
| Luồng chính | Đăng ký, nạp tiền, giao dịch MT5 hoặc copy trading; đối tác nhận hoa hồng theo lot |
| Màu | Đen `#101012`, vàng `#c9a24b`, nền `#ececee` |
| Chữ | Tiêu đề Lato 900, nội dung Wix Madefor Display |
| Hình khối | Nút bo tròn, thẻ bo 28 px, khung rộng 1440 px |
| Chuyển động | Quân mã nhảy giữa các ô, chữ sáng dần khi cuộn, sản phẩm xoay theo vòng cung |

## 2. Các quyết định

| Quyết định | Người chọn | Lý do |
| :--- | :--- | :--- |
| Thương hiệu tạm DemoGold | Người dùng | Không dùng tên, logo, ảnh, chữ và số giấy phép của trang gốc |
| HTML, CSS, JavaScript thuần với GSAP và Lenis | Claude | Giống thư viện trang gốc, không phải cài gói hay build |
| Quân cờ dựng bằng Three.js rồi xuất ảnh | Claude | Trang nhẹ, hiện giống nhau trên mọi máy |
| Riêng quân vua đầu trang là 3D thật | Người dùng | Xoay theo chuột; điện thoại vẫn dùng ảnh |
| Vân đá và vân vàng do GPT-6.3 Astra vẽ | Người dùng | Vân bằng công thức trông đều và "máy móc" |
| Chỉ quân vua và hai tốt dùng đá mới | Người dùng | Các phần khác giữ đá cũ |
| Giữ video cuối trang | Người dùng | Trang gốc cũng dùng video ở phần này |

## 3. Quá trình làm

1. **Dựng trang:** đo kích thước 13 phần của trang gốc rồi viết lại. Trang cao 15.388 px, trang gốc khoảng 15.700 px (ở cỡ 1440×900).
2. **Dựng quân cờ:** vua, hậu, tượng, xe và tốt được xoay từ một đường viền, giống tiện gỗ. Quân mã được "thổi phồng" từ hình nhìn ngang.
3. **Quân vua 3D:** trang hiện ảnh trước, rồi đổi sang mô hình. Góc xoay tối đa khoảng 43 độ.
4. **Vân đá:** Astra vẽ đá trắng, đá đen và ảnh phòng chụp. Mã chiếu ảnh đá từ ba hướng để tránh đường ghép.
5. **Vân vàng:** Astra vẽ thêm vàng vào chính hai ảnh đá. Mã nhận ra màu vàng và cho phần đó phản chiếu như kim loại. Bản đầu được chọn vì bản sau quá nhiều vàng.
6. **Video:** máy quay ảo đi một vòng khép kín 14 giây giữa hai hàng quân. Trình duyệt tự ghi MP4, không cần ffmpeg. Giảm bitrate đưa tệp từ 4,6 MB xuống 2,7 MB.
7. **Tệp `.glb`:** vân đá là công thức chiếu ảnh nên không xuất thẳng được. Mã in kết quả thành ảnh màu và ảnh kim loại, độ nhám, rồi gắn vào mô hình.

![Quân vua mở bằng Blender 5.3](../evidence/king-blender.png)

*Ảnh kết xuất bằng Blender 5.3.1 từ `king.glb`, dùng đèn dựng riêng để kiểm tra.*

## 4. Lỗi gặp phải và cách sửa

| Lỗi | Nguyên nhân | Cách sửa |
| :--- | :--- | :--- |
| Trang điện thoại rộng 857 px | Bảng xếp hạng và quả cầu tràn ngang | Giới hạn bảng, cắt tràn ở thẻ `main` |
| Menu điện thoại lệch lên | Thanh đầu trang đang ẩn | Hiện thanh khi mở menu |
| Quân vua tối khi dùng ảnh phòng chụp | Đèn nằm phía sau | Xoay đèn ra trước, thêm ánh sáng nền |
| Đo được 30 khung hình/giây | Khung trình duyệt bị ẩn nên tự giảm tốc | Hiện khung rồi đo lại, được khoảng 60 |
| Video trên điện thoại quá tối | Khung hình rơi vào khoảng trống giữa hai hàng quân | Dời khung sang hàng bên phải |

## 5. Đã kiểm tra và chưa kiểm tra

**Đã kiểm tra**

- Trang ở 1440×900, 1200×760 và 390×844: không tràn ngang, không có lỗi trong console.
- Quân vua chạy khoảng 60 khung hình/giây trên máy có RTX 3060. Khi 3D bị ngắt, trang quay về ảnh.
- Video chạy, lặp và dừng khi cuộn đi. Khung cuối gần trùng khung đầu.
- `king.glb` mở được bằng Three.js và Blender 5.3.1: 5 phần, 6 ảnh, đáy nằm ở độ cao 0. Hình trong Three.js trông giống quân vua của trang khi so bằng mắt.

**Chưa kiểm tra**

- Safari, Firefox, điện thoại thật, máy có card đồ họa yếu và chế độ giảm chuyển động.
- Cỡ máy tính bảng mới xem vài phần.
- In 3D: mô hình gồm nhiều phần chồng nhau, chưa ghép thành một khối kín.

## 6. Kết luận

Cách làm này đủ để dựng lại bố cục và chuyển động của một trang giới thiệu mà không cần framework. Khoảng cách còn lại nằm ở hình ảnh, rõ nhất là quân mã, và ở nội dung thật.

Ba điều có thể dùng lại cho lần sau:

- Tìm hiểu trang bằng trình duyệt trước. Chỉ xét công cụ phân tích ngược khi mã bị nén quá khó đọc.
- Vân đá bằng ảnh kết hợp mã nhận màu cho kết quả thật hơn vân bằng công thức.
- Trình duyệt ghi được video và xuất được `.glb`, nên không cần cài thêm công cụ dựng hình.

Trước khi đưa trang lên mạng, cần thay thương hiệu, giấy phép, địa chỉ và cảnh báo rủi ro bằng nội dung thật.
