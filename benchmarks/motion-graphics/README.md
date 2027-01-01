# Quy trình làm video motion graphic

Benchmark này lưu kết quả của từng quy trình làm video trên cùng một đề. Khi thử một quy trình
mới, ví dụ cách viết câu chuyện hay storyboard khác, bạn xem được phần nào tốt hơn và phải trả
thêm bao nhiêu thời gian.

[Đề bài](brief.md) · [Số đo từng lượt](runs.csv) · [Điểm từng lượt](scores.csv)

## Các lượt

| Lượt | Quy trình | Câu chuyện và storyboard | Video | Thời gian |
| :--- | :--- | :--- | :--- | :--- |
| [2026-12-26](runs/2026-12-26-motion-studio-0.4.1/README.md) (mốc) | Motion Studio 0.4.1, HyperFrames 0.8.181, để nguyên | Bảy cảnh theo đề; agent tự viết storyboard, không ai duyệt | [85 giây](runs/2026-12-26-motion-studio-0.4.1/video.mp4) | 23 phút |

## Giữ nguyên giữa các lượt

- **Đề:** dùng đúng [brief.md](brief.md). Đề chụp nội dung repo ở commit `8502630`; không cập nhật
  theo repo mới, để các lượt so được với nhau. Đề mới thì đặt tệp mới và ghi tên vào cột `brief`.
- **Kết quả:** 1920x1080, 30 hình/giây, 75 đến 85 giây, tiếng Việt, không giọng đọc, có nhạc.
- **Phong cách:** `cobalt-grid`, trừ khi lượt đó thử chính phong cách.
- **Mỗi lượt đổi một thứ** so với một lượt có sẵn, và ghi vào cột `changed`. Đổi nhiều thứ cùng
  lúc thì không biết phần nào làm video tốt hơn.

Đề đã chia sẵn bảy cảnh, nên nó chủ yếu đo cách kể trong từng cảnh. Lượt thử cách viết câu chuyện
được đổi thứ tự, gộp hay bỏ cảnh, miễn là giữ "Một điều phải nhớ" và không thêm thông tin sai.

## Tiêu chí

Chấm từ 1 đến 5, để trống khi chưa kiểm tra được. 1 là hỏng, 3 là dùng được, 5 là không thấy chỗ cần sửa.

| Cột | Câu hỏi khi chấm |
| :--- | :--- |
| `story` | Có một mạch dẫn từ đầu đến cuối không? Xem xong có nhớ đúng một điều của đề không? |
| `storyboard` | Đọc storyboard trước khi dựng có hình dung được từng cảnh, lý do và nhịp không? |
| `accuracy` | Chữ trên màn hình có đúng với đề không? |
| `readability` | Chữ có đủ lớn và đủ lâu để đọc không? |
| `layout` | Có chữ bị cắt, chồng, chạm viền hay khung hình trống không? |
| `style` | Có giữ đúng phong cách từ đầu đến cuối không? |
| `motion` | Chuyển động có giúp hiểu nội dung không? Phải xem ở tốc độ thật. |
| `sound` | Nhạc có hợp và vừa tai không? Phải nghe thật. |

Mỗi người chấm một dòng trong `scores.csv`. Cột `basis` ghi đã xem gì: `stills` là chỉ xem ảnh,
`playback` là xem và nghe video. Không trộn điểm của hai cách xem khi so sánh. Điểm của bạn
quyết định khi khác điểm của agent.

## Thêm một lượt

1. Tạo `runs/<ngày>-<quy-trình>/` với `video.mp4`, `source/` để dựng lại, storyboard, nhật ký dựng,
   `contact-sheet.jpg` và `README.md` theo mẫu lượt đầu.
2. Ghi một dòng vào `runs.csv`. Để trống số không đo được.
3. Đặt video mới cạnh video của lượt được so, chấm cả hai với cùng một `basis`, tốt nhất là không
   biết trước video nào của quy trình nào.
4. Thêm một dòng vào bảng trên, ghi phần tốt hơn và phần kém hơn.

Một lượt cho mỗi quy trình chỉ là một ví dụ, vì cùng một quy trình cũng cho video khác nhau.
Trước khi kết luận quy trình nào tốt hơn, chạy mỗi bên ít nhất ba lượt.
