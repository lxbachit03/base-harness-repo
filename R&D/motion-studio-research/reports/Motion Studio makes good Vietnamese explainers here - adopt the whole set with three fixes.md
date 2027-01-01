# Motion Studio làm được video hướng dẫn tiếng Việt tốt ngay trên máy: nên dùng trọn bộ, kèm ba chỗ sửa

**Motion Studio 0.4.1 là một skill miễn phí của Nhật Anh AI, giúp Claude Code làm video đồ họa chuyển động bằng tiếng Việt**. Nó là lớp hướng dẫn đặt trên [HyperFrames](https://github.com/heygen-com/hyperframes) 0.8.181, công cụ mã nguồn mở của HeyGen biến một trang HTML thành video. Ngày 26/12/2026 HyperFrames có 113.748 sao, 1.878.939 lượt tải npm trong tuần 18–24/12 và giấy phép Apache-2.0, nhưng dự án mới được 9,5 tháng. Tôi đã cài trọn bộ vào một bản sao của repo này và chạy gần như mọi tính năng không cần tài khoản. Video hướng dẫn repo này dài 85 giây và được làm xong trong khoảng 23 phút. Repo này có 46 skill. Bộ cài thêm 22 skill, tức thêm khoảng 3.000 token vào mỗi phiên nếu giữ nguyên.
Khuyến nghị: **Adopt: tích hợp đủ 22 skill, sửa ba chỗ, và chưa đẩy mã Motion Studio lên GitHub khi chưa có phép của tác giả**.

## Bạn chọn phong cách trước, máy dựng video từ HTML sau

Quy trình có năm bước: chọn phong cách, kể nội dung bằng lời thường, xác nhận bản tóm tắt, máy dựng và tự kiểm tra, rồi bạn sửa trong Studio và xuất video ([bài viết](https://nhatanh.ai/video-minh-hoa/)).

- **HyperFrames làm phần chính.** Mỗi cảnh là một trang HTML. Chrome mở trang đó, dừng ở từng khung hình, rồi FFmpeg ghép các khung thành video ([README](https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/README.md)). Vì vậy chữ tiếng Việt, số và đường nét luôn đúng như trong mã.
- **Motion Studio thêm năm thứ.** Đó là bộ cài cho Windows và Mac, trang chọn phong cách, bản giao việc bằng tiếng Việt, nhạc nền tự tạo và cách làm nhiều video từ một bảng tính.
- **Bản HyperFrames bị ghim ở 0.8.181** (20/10/2026). Bản mới nhất là 0.10.72 (25/12/2026), cách 215 bản ổn định. Tác giả ghim vì bản mới đổi quy trình.

## Cài trọn bộ mất 54 giây, và gần như mọi tính năng cục bộ đều chạy

Bản thử nằm trong thư mục nháp, với thư mục người dùng tách riêng và tắt gửi dữ liệu thống kê. Bộ cài thêm 159 MB cho Motion Studio. Nó dùng Chrome có sẵn trên máy, nên không tải thêm trình duyệt.

| Tính năng | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| Trang chọn phong cách, lưu phong cách riêng | Chạy | 13 phong cách có sẵn |
| Lấy phong cách từ video mẫu hoặc từ website | Chạy | 6 ảnh từ video; 20 ảnh, màu và phông chữ từ website |
| Tự kiểm tra chữ, độ tương phản, bố cục | Chạy | Bắt được một phông chữ thiếu khai báo |
| Xuất MP4, 60 hình/giây, 4K, GIF, WebM | Chạy | Đoạn 6 giây mất 13 đến 22 giây |
| Video nền trong suốt | Chạy | ProRes 4444, đã đặt thử lên nền khác |
| Mỗi dòng bảng tính một video | Chạy | 2 dòng thành 2 video trong 29 giây |
| Sửa trong Studio, đồng bộ chữ | Chạy | Sửa ở hai nơi khác nhau thì công cụ dừng lại hỏi |
| Nhạc nền không cần tài khoản | Chạy | Hai kiểu `vibes` và `pulse` |
| Nhận giọng nói theo từng từ | Chạy với tiếng Anh | Windows phải tự tải bản dựng sẵn của whisper. Tiếng Việt chưa thử vì máy không có giọng hoặc băng tiếng Việt |
| Chèn đồ họa lên video đang nói | Chạy | Thanh chữ vào đúng giây 2,94, lúc câu thứ hai bắt đầu. Đoạn thử là ảnh tĩnh ghép giọng máy |
| Giọng đọc trên máy (Kokoro) | Chạy, chỉ tiếng nước ngoài | Kokoro không có tiếng Việt |
| Tách người khỏi nền | Lệnh chạy, chất lượng chưa rõ | Ảnh mẫu duy nhất là tranh vẽ, bị xóa gần hết. Chưa thử với người thật |
| Giọng, nhân vật ảo, kho nhạc và xuất trên mạng của HeyGen | Chưa chạy | Cần tài khoản HeyGen |
| Nhạc AI trên máy (MusicGen), Parakeet | Chưa chạy | Cần cài PyTorch nặng vài GB, chưa có trong danh sách bạn duyệt |

### Hai lỗi thật tìm được khi chạy

1. **Phần đầu của `SKILL.md` sai cú pháp.** `claude plugin validate` báo skill sẽ nạp với phần mô tả trống. Claude Code khi đó khó tự chọn đúng skill. Đổi dấu nháy của một dòng là hết lỗi.
2. **Máy chủ xem trước nhận lệnh ghi từ trang web khác.** Tôi gửi một yêu cầu mang tên miền `example.com` và nó tạo tệp trong dự án thử. Lỗi chỉ có tác dụng khi Studio đang mở. HyperFrames ghi là đã chặn từ bản [0.9.30](https://github.com/heygen-com/hyperframes/releases/tag/v0.9.30), nhưng Motion Studio ghim bản cũ hơn.

## Video thật: 85 giây, khoảng 23 phút, chữ Việt đúng dấu

[Video](../../../benchmarks/motion-graphics/runs/2026-12-26-motion-studio-0.4.1/video.mp4) có bảy cảnh: vì sao cần Harness, agent đọc gì, ba mức quyền, đặt nội dung ở đâu, thế nào là xong, vòng cải tiến và ba câu để thử. Phong cách là `cobalt-grid` do bạn chọn. Các câu xác nhận còn lại trong lúc dựng là mô phỏng.

- **Kết quả:** 1920x1080, 30 hình/giây, 8,1 MB, có nhạc nền. Lần kiểm tra cuối không có lỗi, độ tương phản đạt 19/19.
- **Máy kiểm tra không thay được mắt người.** Có lần kiểm tra báo đạt nhưng bố cục vẫn lỗi. Agent phải xem ảnh mới thấy và sửa.
- **Phong cách có sẵn chưa hợp ngay với tiếng Việt.** `cobalt-grid` thiếu tệp phông chữ, và phông `DM Mono` không có chữ Việt. Agent phải tải thêm phông và tăng cỡ chữ.
- **Bước ghép cảnh xóa phần chỉnh tay.** Chạy lại `assemble-index.mjs` là mất các ô chữ đã khai báo.
- **Chưa kiểm tra:** chưa ai xem video ở tốc độ thật hay nghe nhạc. Tôi chỉ xem ảnh, mỗi 2 giây một ảnh, và đo âm lượng.

## Động cơ mã nguồn mở và rất năng động, còn skill thì chưa có giấy phép

- **HyperFrames:** kho mã có từ 10/03/2026, 190 người đóng góp, một tài khoản viết 56% số lần sửa. Không có cảnh báo bảo mật nào được công bố, và `npm audit` sạch. Các bản sau 0.8.181 có thêm nhiều lớp chặn mà bản ghim không có.
- **Motion Studio:** là một tệp zip trên trang của tác giả, không kèm giấy phép, nhật ký thay đổi hay mã kiểm tra. **Không có giấy phép nghĩa là mặc định bạn chưa được quyền phát hành lại** ([choosealicense](https://choosealicense.com/no-permission/)). Repo này đang mở công khai trên GitHub, nên đẩy mã của Motion Studio lên đó là phát hành lại. Dùng trên máy mình thì đúng mục đích bài viết.
- **Tránh bản sao trên mạng.** Gói `KhangDaoz/motion-studio` là bản chép lại, tự gắn giấy phép MIT và không ghi công tác giả.
- **Phần đi kèm:** bộ cài dùng `skills@1.7.2`, kéo theo `tar` 7.5.24 có 22 cảnh báo bảo mật ([OSV](https://osv.dev/list?q=tar&ecosystem=npm)). Nó chỉ chạy lúc cài. FFmpeg là bản 6.1.1 cũ; nên tránh mở video lạ bằng bản này.
- **GSAP** (thư viện chuyển động) miễn phí kể cả khi bán video, nhưng cấm dùng để làm công cụ dựng hoạt họa cạnh tranh với Webflow ([giấy phép](https://gsap.com/community/standard-license/)).

## Phương án khác có điểm hơn, nhưng không cái nào thay trọn

| Phương án | Hơn Motion Studio ở đâu | Kém ở đâu |
| :--- | :--- | :--- |
| `visual-explainer-original` (đã có trong repo) | Chạy trên cả bốn host, giấy phép MIT, một tệp HTML | Không có trang chọn phong cách, Studio, nhạc nền hay bảng tính |
| HyperFrames 0.10.72 dùng thẳng | Mới hơn, hỗ trợ Codex, OpenCode, Antigravity | Tiếng Anh, quy trình dài hơn, ra bản mới gần như mỗi ngày |
| [Remotion](https://www.remotion.dev/docs/license/pricing.md) | Lâu năm nhất, nhiều người dùng | Chỉ miễn phí cho công ty tối đa 3 người |
| [Claude Motion](https://claude.com/changelog/claude-motion-is-now-generally-available) | Không cần cài | Chỉ có trong gói Team và Enterprise, kết quả không nằm trong repo |

Bài viết ghi Claude Motion là bản thử nghiệm. Thông tin đó đã cũ: bản chính thức ra ngày 17/12/2026. Hai nghiên cứu so sánh HyperFrames với Remotion không cho thấy bên nào thắng rõ ([FrontierAnimation](https://arxiv.org/html/2612.33372), [EcoVid](https://arxiv.org/html/2611.40472)); cả hai chưa qua bình duyệt và không thử tiếng Việt. Tôi chưa dựng cùng một video bằng `visual-explainer-original` để so trực tiếp.

## Với repo này: không trùng tên, nhưng ba chỗ phải chỉnh

| Mục kiểm tra | Kết quả |
| :--- | :--- |
| Trùng chức năng | Chỉ trùng một phần với đường video của `visual-explainer-original`. Repo chưa có chọn phong cách, chỉnh tay hay làm video hàng loạt |
| Ghi vào đâu | `.claude/settings.json` của dự án: đường dẫn riêng của máy và một hook lúc mở phiên. Mỗi thư mục video có thêm `AGENTS.md` và `CLAUDE.md` riêng |
| Đọc quy tắc đầu phiên | Không cản. Agent dựng video vẫn đọc đủ trước khi làm |
| Bốn host | Bộ cài chỉ hỗ trợ Claude Code. Codex, OpenCode và Antigravity chưa thử |
| Nạp vào mỗi phiên | Thêm khoảng 3.000 token. Các skill hiện có dùng khoảng 2.260 token. Đây là ước tính, 4 ký tự tính 1 token |
| Dữ liệu ra ngoài | HyperFrames mặc định gửi thống kê sử dụng, tắt được. Lệnh `usage` đọc phiên đăng nhập Claude hoặc Codex để xem hạn mức còn lại ([mã nguồn](https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/utils/harnessUsage.ts)) |
| Giấy phép | HyperFrames: Apache-2.0. Motion Studio: không ghi |

## Tích hợp trọn bộ: giữ đủ 22 skill, sửa ba chỗ, chưa đưa mã Motion Studio lên GitHub

Tôi đã thử cách này trong một bản sao thứ hai. Kiểm tra của Harness sạch, trừ một liên kết cũ hỏng do đường dẫn thư mục nháp quá dài.

1. **Đặt đủ 22 skill vào cả `.claude/skills` và `.agents/skills`.** Bộ cài gốc chỉ ghi một bên nên `harness-check` báo lệch. Tổng cộng 1.928 tệp.
2. **Sửa dấu nháy ở phần đầu `SKILL.md`** để Claude Code đọc được mô tả.
3. **Chuyển đường dẫn riêng của máy và hook sang `.claude/settings.local.json`,** để máy khác không nhận đường dẫn sai.

Về giấy phép, 21 skill của HyperFrames là Apache-2.0 nên đưa vào repo được. Riêng thư mục `motion-studio` nên cài đủ trên máy nhưng để Git bỏ qua, kèm một ghi chú có địa chỉ tải và mã SHA-256. Khi tác giả đồng ý thì đưa vào repo như các skill khác. Cách này không làm mất tính năng nào trên máy bạn.

Các phần sau là lựa chọn của bạn. Tôi không tự bỏ phần nào.

| Phần | Nếu đổi thì mất gì | Lý do cân nhắc |
| :--- | :--- | :--- |
| Để 21 skill HyperFrames chỉ chạy khi được gọi | Agent không tự chọn thẳng chúng; Motion Studio vẫn mở được qua đường dẫn tệp | Phần nạp mỗi phiên giảm từ khoảng 3.000 còn khoảng 270 token |
| Tắt gửi thống kê của HyperFrames | HeyGen không nhận số liệu sử dụng | Mặc định đang bật |
| Bỏ bước `usage` | Agent không tự biết hạn mức còn lại | Lệnh này đọc phiên đăng nhập của Claude hoặc Codex |

## Kết luận

**Adopt.** Bản thử cho ra một video dùng được, chạy trên máy và không cần tài khoản. Repo hiện chưa có công cụ nào vừa cho chọn phong cách, vừa chỉnh tay, vừa làm video hàng loạt.

Bước tiếp theo là một yêu cầu `improve-harness` riêng. Yêu cầu đó làm ba chỗ sửa ở trên, rồi mở một phiên Claude Code mới để xem nó có tự chọn Motion Studio khi bạn xin làm video không. Nếu không, phải sửa tiếp phần mô tả trước khi coi là xong.

Nên giữ bản ghim 0.8.181 cho đến khi có lý do nâng cấp. Trong thời gian đó, chỉ mở Studio khi cần và tắt sau khi dùng.
