# Dựng lại trang chủ chủ đề cờ vua bằng hình 3D tự làm, không cần bước build

[Ghi chú kỹ thuật](<../research_notes/Cloning a chess-themed landing page with self-made 3D art works without a build step/build-notes.md>)

Ngày 24 và 25/12/2026. Claude Code (`claude-opus-5-6`, effort không rõ) phân tích, viết mã, dựng hình và kiểm tra. Codex qua HAD (`gpt-6.3-astra`) vẽ ảnh: effort `max` cho trang, `medium` cho chiếc cúp. Người dùng muốn có một trang giống trang chủ wegolden.com nhất có thể. Kết quả là trang DemoGold viết bằng HTML, CSS và JavaScript thuần. Bố cục và nhịp chuyển động theo trang gốc; tên, logo, chữ, số liệu và hình đều là bản tạm tự làm.

Bản lưu nằm ở `mock-sources/gold-landing/`, tệp gốc của chiếc cúp nằm ở `mock-sources/trader-trophy/`. Git bỏ qua hai thư mục này, nên chúng chỉ có trên máy này.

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
| Đưa kiểu ánh sáng Cycles vào quân vua 3D | Người dùng | Bản Cycles có vệt sáng rõ và vàng giống kim loại hơn |
| Thêm cúp cho trader top 1, dựng bằng Blender MCP, ảnh do GPT-6.3 Astra vẽ | Người dùng | Yêu cầu của Người dùng |
| Đặt cúp ngay trên bảng xếp hạng | Claude | Cúp dành cho người đứng đầu bảng |
| Cúp xoay bằng 72 ảnh kết xuất sẵn, thay cho 3D trực tiếp | Người dùng | Bản Three.js khác bản Blender quá rõ |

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

8. **Kết xuất bằng Cycles:** Blender dựng lại quân vua từ `king.glb` với ba đèn: đèn lớn bên trái, đèn dải bên phải và đèn trên cao. Cảnh được lưu thành `king-studio.blend` để mở và chỉnh trong Blender.
9. **Ánh sáng mới trên trang:** mã dựng lại ba đèn đó trong Three.js, cùng vị trí, kích thước và độ sáng. Đá và vàng phản chiếu ba đèn; hai nguồn sáng có hướng lo phần sáng tối và bóng đổ. Ảnh phòng chụp do Astra vẽ không còn dùng trên trang.

![So sánh ánh sáng cũ, ánh sáng mới và Blender Cycles](../evidence/king-light-compare.webp)

*Từ trái sang: ánh sáng cũ trên trang, ánh sáng mới trên trang, bản Blender Cycles. Hai bản đầu do Three.js vẽ.*

Bản mới gần Cycles ở hai vệt sáng trên thân và ở vòng vàng. Vùng dưới vành cổ vẫn tối hơn, vì Cycles tính cả ánh sáng dội giữa các bề mặt còn cách này thì không.

Cycles phù hợp để làm ảnh tĩnh. Quân vua xoay theo chuột phải vẽ lại liên tục, nên vẫn cần Three.js.

### Chiếc cúp "Top 1 Trader"

Quân vua được viết bằng Three.js rồi đưa sang Blender. Chiếc cúp đi hướng ngược lại: dựng trong Blender, xuất `.glb`, rồi hiện trên trang.

1. **Ảnh:** GPT-6.3 Astra (effort `medium`, qua HAD) vẽ bản phác, ảnh độ cao đầu bò và vân đá đen. Nó vẽ đầu bò hai lần; bản đầu quá to nên không dùng.
2. **Dựng hình:** tỷ lệ đo từ bản phác. Cúp cao 42 cm, gồm số 1, thân cúp, hai quai sừng bò, dải bảy cây nến, đế đá hai bậc và bảng tên.
3. **Huy chương:** ảnh độ cao đẩy lưới lên thành đầu bò nổi thật, uốn theo thân cúp. Đây không phải ảnh dán.
4. **Blender MCP:** từng phần được dựng trong cửa sổ Blender đang mở, sau mỗi phần có số đo hoặc ảnh chụp. Kết xuất và xuất tệp chạy không cửa sổ.
5. **Tệp cho web:** gộp 24 phần thành 5, bỏ dữ liệu thừa và nén meshopt. Tệp giảm từ 6,0 MB xuống 1,25 MB.
6. **Bản 3D đầu tiên trên trang:** mã chép bảy đèn của cảnh Blender, thêm hai đèn dải thay cho ánh sáng dội. Ảnh tĩnh hiện trước; 3D chỉ tải khi người xem cuộn gần tới. Cúp xoay bằng cách kéo hoặc bấm hai nút.

![Bản phác, bản Blender Cycles và bản trên trang](../evidence/trophy-compare.webp)

*Từ trái sang: bản phác của GPT-6.3 Astra, bản Blender Cycles, bản Three.js trên trang.*

Bản Three.js giữ đúng hình, vân đá và bảng tên. Thân cúp phẳng hơn bản Cycles, vì các mặt vàng không phản chiếu nhau.

7. **Bản đang dùng:** Cycles kết xuất cúp ở 72 góc, cách nhau 5 độ, nền trong suốt. Trang đổi ảnh khi người xem kéo hoặc bấm nút. Cả bộ tải khoảng 2,2 MB, hoặc 3,2 MB trên màn hình nét.

![Bản Three.js và bản 72 ảnh](../evidence/trophy-frames-compare.webp)

*Từ trái sang: bản Three.js, bản 72 ảnh, bản 72 ảnh sau một lần bấm nút, bản 72 ảnh trên điện thoại giả lập.*

Đổi lại, cúp chỉ xoay ngang theo nấc 5 độ, và mỗi lần đổi đèn phải kết xuất lại. Bản Three.js vẫn mở được bằng `?trophy=3d`.

## 4. Lỗi gặp phải và cách sửa

| Lỗi | Nguyên nhân | Cách sửa |
| :--- | :--- | :--- |
| Trang điện thoại rộng 857 px | Bảng xếp hạng và quả cầu tràn ngang | Giới hạn bảng, cắt tràn ở thẻ `main` |
| Menu điện thoại lệch lên | Thanh đầu trang đang ẩn | Hiện thanh khi mở menu |
| Quân vua tối khi dùng ảnh phòng chụp | Đèn nằm phía sau | Xoay đèn ra trước, thêm ánh sáng nền |
| Đo được 30 khung hình/giây | Khung trình duyệt bị ẩn nên tự giảm tốc | Hiện khung rồi đo lại, được khoảng 60 |
| Bản Cycles đầu tiên quá sáng và phẳng | Đèn quá mạnh, mặt sàn hứng bóng bị cắt ở mép ảnh | Giảm đèn, bỏ mặt sàn |
| Kết xuất trong cửa sổ Blender mất 44,8 giây | Mục Cycles Render Devices để None nên dùng CPU | Chọn OptiX với RTX 3060, còn 10,5 giây |
| Ánh sáng mới hơi vàng, bóng ở cổ quá đậm | Đèn phải ngả màu, ánh sáng nền bị giảm nhiều | Đổi màu đèn, tăng lại ánh sáng nền |
| Video trên điện thoại quá tối | Khung hình rơi vào khoảng trống giữa hai hàng quân | Dời khung sang hàng bên phải |
| Số 1 trên cúp cháy sáng | Mặt phẳng phản chiếu trọn một đèn | Đèn lớn hơn và dịu hơn, thêm khung chìm trên mặt số |
| Gốc sừng bị gấp | Chỗ uốn gắt hơn bán kính ống | Uốn rộng hơn, ống nhỏ hơn |
| Vệt răng cưa trên đầu bò | Giảm lưới tự động tạo tam giác dài và mảnh | Dựng lại bằng lưới đều, thưa hơn |
| Mỗi ảnh góc nặng gấp đôi cần thiết | Lớp bóng rất mờ và nhiễu phủ cả nền | Bỏ phần bóng dưới 10%, giảm số mức trong suốt |
| Một ảnh tải lỗi làm cúp hết xoay | Mã dừng ở lỗi đầu tiên | Tải lại một lần, rồi dùng ảnh ở góc gần nhất |
| Thân cúp trên trang ngả nâu | Thành cúp phản chiếu mặt sàn tối | Thêm hai đèn dải, làm sáng sàn |

## 5. Đã kiểm tra và chưa kiểm tra

**Đã kiểm tra**

- Trang ở 1440×900, 1200×760 và 390×844: không tràn ngang, không có lỗi trong console.
- Với ánh sáng cũ, quân vua chạy khoảng 60 khung hình/giây trên máy có RTX 3060. Khi 3D bị ngắt, trang quay về ảnh.
- Video chạy, lặp và dừng khi cuộn đi. Khung cuối gần trùng khung đầu.
- `king.glb` mở được bằng Three.js và Blender 5.3.1: 5 phần, 6 ảnh, đáy nằm ở độ cao 0. Hình trong Three.js trông giống quân vua của trang khi so bằng mắt.
- Ánh sáng mới: đúng ở hai góc xoay ngoài cùng, console không báo lỗi. Ở cỡ 375×812 trang dùng ảnh tĩnh đã dựng lại.
- Với ánh sáng mới, trang chạy khoảng 30 khung hình/giây khi xoay và cả khi đứng yên. Lúc đo, Blender cũng đang mở. Chưa đo bản cũ trong cùng điều kiện, nên chưa kết luận được ánh sáng mới có làm chậm hay không.

- Bản 72 ảnh: nút và kéo chạy ở bốn cỡ màn hình giả lập, khi giảm chuyển động và khi 11 ảnh bị lỗi.
- Bản cúp Three.js: đúng ở 1440×900, 768×1024 và 375×812 giả lập. Nút và kéo chuột chạy ở cỡ 1440×900.
- Khi mất đồ họa, ảnh tĩnh hiện lại rồi 3D tự phục hồi. Khi giảm chuyển động, cúp đứng yên tới lúc bấm nút.
- Mã dựng tạo lại được cảnh cúp với cùng vị trí, số điểm lưới và vật liệu gán cho từng phần.

**Chưa kiểm tra**

- Safari, Firefox, điện thoại thật, máy có card đồ họa yếu. Chế độ giảm chuyển động mới thử ở chiếc cúp.
- Nguyên nhân cú khựng khoảng 0,1 giây khi bản 72 ảnh tự xoay.
- Độ mượt thật của chiếc cúp: khung trình duyệt chỉ chạy khoảng 32 khung hình/giây, kể cả khi cúp đứng yên.
- Nguyên nhân khung hình khựng tới khoảng 0,5 giây ở hai lần đo đầu sau khi tải trang. Có lần quân vua đang đứng yên; các lần đo sau không gặp lại.
- Cỡ máy tính bảng mới xem vài phần.
- In 3D: mô hình gồm nhiều phần chồng nhau, chưa ghép thành một khối kín.

## 6. Kết luận

Cách làm này đủ để dựng lại bố cục và chuyển động của một trang giới thiệu mà không cần framework. Khoảng cách còn lại nằm ở hình ảnh, rõ nhất là quân mã, và ở nội dung thật.

Sáu điều có thể dùng lại cho lần sau:

- Tìm hiểu trang bằng trình duyệt trước. Chỉ xét công cụ phân tích ngược khi mã bị nén quá khó đọc.
- Vân đá bằng ảnh kết hợp mã nhận màu cho kết quả thật hơn vân bằng công thức.
- Trình duyệt ghi được video và xuất được `.glb`, nên không cần cài thêm công cụ dựng hình.
- Thử ánh sáng trong Blender Cycles trước, rồi chép vị trí, kích thước và độ sáng của đèn sang Three.js. Bản Cycles là mẫu để so.
- Với vật thể mới, nhờ AI vẽ một bản phác nhìn thẳng rồi đo tỷ lệ từ đó. Ảnh độ cao do AI vẽ dùng được để dập nổi chi tiết khó.
- Vật bóng như vàng, chỉ cần xoay ngang: dùng ảnh kết xuất sẵn theo từng góc. Dùng Three.js khi cần xoay tự do hoặc đổi vật liệu trực tiếp.

Xét dùng framework khi cần nhiều trang, nhiều ngôn ngữ hoặc đăng nhập thật. Cách kiểm chứng lại nằm ở mục "How to repeat" của ghi chú kỹ thuật.

Trước khi đưa trang lên mạng, cần thay thương hiệu, giấy phép, địa chỉ và cảnh báo rủi ro bằng nội dung thật.
