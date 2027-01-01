# Lượt mốc: Motion Studio 0.4.1

[Video](video.mp4) · [Ảnh mỗi 2 giây](contact-sheet.jpg) · [Mười khung lớn](key-frames.jpg) ·
[Bản tóm tắt](source/BRIEF.md) · [Storyboard](source/STORYBOARD.md) · [Nhật ký dựng](build-log.md)

## Quy trình đã dùng

1. Agent điều phối soạn [đề bài](../../brief.md) từ bài học và các tệp trong repo, chia sẵn bảy cảnh.
2. Người dùng chọn phong cách `cobalt-grid`.
3. Một subagent mới đọc Motion Studio, rồi `hyperframes`, rồi quy trình `faceless-explainer`.
4. Subagent viết bản tóm tắt và storyboard. Bước duyệt storyboard bị bỏ qua, vì đề nói "làm luôn".
5. Dựng bảy cảnh lần lượt, dù quy trình gốc muốn mỗi cảnh một subagent.
6. Kiểm tra tự động, xem ảnh, sửa bố cục, tạo nhạc `vibes`, xuất hai lần.

Các câu xác nhận bản tóm tắt, đăng nhập và xuất video là mô phỏng.

## Kết quả

85 giây, 1920x1080, 30 hình/giây, 8,1 MB, âm lượng -16,3 LUFS. Dựng mất khoảng 23 phút và 141.174
token của subagent; chưa tính phần soạn đề, nghiên cứu và kiểm tra của agent điều phối. Lần kiểm tra
cuối: 0 lỗi, 0 cảnh báo, độ tương phản 19/19.

## Điểm và lý do

Điểm do `claude-opus-5-6` chấm từ ảnh, sau khi đã biết quy trình. Đây cũng là agent điều phối lượt
này, nên điểm chỉ để tham khảo. Chưa ai xem ở tốc độ thật hay nghe nhạc.

| Tiêu chí | Điểm | Lý do |
| :--- | :--- | :--- |
| Câu chuyện | 3 | Rõ từng cảnh, nhưng là bảy chủ đề nối nhau. Không có nhân vật hay một việc xuyên suốt; ví dụ link hỏng chỉ có ở cảnh 3 và 5 |
| Storyboard | 3 | Có tiêu điểm, thời lượng và cách nối cảnh. Không có hình phác, không ghi lý do kể chuyện, cảnh 6 và 7 gần như không mô tả nhịp |
| Đúng nội dung | 5 | Chữ trong ảnh khớp với đề |
| Dễ đọc | 4 | Chữ chính lớn. Nhãn bảy bước ở cảnh 2 và tên tệp ở cảnh 4 còn nhỏ |
| Bố cục | 4 | Không thấy chữ bị cắt hay chồng. Khoảng giây 10,8 và 64,9 khung hình gần như trống |
| Phong cách | 5 | Một màu mực, một lưới và một khối vuông dẫn suốt video |
| Chuyển động | | Chưa chấm: cần xem ở tốc độ thật |
| Âm thanh | | Chưa chấm: mới đo âm lượng |

## Điểm yếu nên thử ở lượt sau

- **Câu chuyện:** kể bằng một việc thật từ đầu đến cuối, ví dụ một người mới sửa link hỏng.
- **Storyboard:** vẽ phác từng cảnh và để người dùng duyệt trước khi dựng.
- **Nhịp:** lấp hai chỗ khung hình trống khi chuyển cảnh.

## Dựng lại

`source/` không có tệp nhạc vì nó nặng 16 MB. Tạo `source/assets/music.wav` bằng `music.mjs` của
Motion Studio với kiểu `vibes`, 85 giây, rồi xuất bằng HyperFrames 0.8.181.
