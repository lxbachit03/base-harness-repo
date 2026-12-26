# Visual Explainer gốc làm được mọi thứ đã hứa, trừ PowerPoint: giữ trọn bộ, nhưng bản trong Harness đang thiếu gói

**Visual Explainer (`nicobailon/visual-explainer`) biến câu trả lời của agent thành trang HTML có hình, slide, video và trang kế hoạch**. Ngày 26/12/2026 nó có 11.936 sao, giấy phép MIT, và gần như một người viết toàn bộ ([API](https://api.github.com/repos/nicobailon/visual-explainer), [đóng góp](https://api.github.com/repos/nicobailon/visual-explainer/contributors)). Harness đang có hai bản: `visual-explainer-original` (gốc, bạn gọi) và `visual-explainer` (rút gọn, agent tự gọi, `lesson-path` dùng). Lần thử này tìm ra rằng **bản gốc trong Harness chưa chạy được PowerPoint, MCP, video và bước tự nhìn trang**, vì thiếu gói npm và một tệp.
Khuyến nghị: **Adopt: giữ trọn bộ bản gốc, cài đủ gói và sửa một dòng cho MCP; bản rút gọn cần sửa ba lỗi**.

## Bạn viết ý, bộ dựng vẽ hình rồi tự mở trang ra nhìn

Agent viết một tệp `.src.html` ngắn bằng các thẻ riêng như `<ve-flow>`. Lệnh `kit/render.mjs` biến nó thành trang hoàn chỉnh. Sau đó lệnh mở trang trong Chrome ở khổ điện thoại và máy tính, báo chữ tràn, chữ chồng và chữ quá nhỏ ([look.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/look.mjs)). Skill có mười lệnh, thêm phần PowerPoint, video và máy chủ MCP.

## Mười lệnh và MCP đều chạy; PowerPoint chạy nhưng chưa dùng được

Tôi cài bản gốc nguyên vẹn, đủ gói, tại commit `916b212`, rồi giao việc thật của Harness.

| Tính năng | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| Sơ đồ web | Chạy, 1,2 phút | Bảy bước khởi động phiên |
| Review một commit | Chạy, 0,4 phút | Commit `8502630`, ra bốn rủi ro |
| Kiểm chứng (`fact-check`) | Chạy | 27 ý đúng, sửa 3, bỏ 1 ý không có căn cứ trong bài review trên |
| Máy trạng thái | Chạy, 2,8 phút | Tìm ra một đường đi phá quy tắc do agent tự đề xuất |
| So sánh | Chạy | Không cảnh báo |
| Góp ý của người đọc | Chạy | Chọn chữ, bấm hình, tạo câu trả lời để chép |
| Kế hoạch và review kế hoạch | Chạy | 7 nhận định, 3 quyết định cần trả lời |
| Tóm tắt dự án | Chạy | 43 commit; máy bắt được 2 lỗi nhãn |
| Slide HTML | Chạy | 6 slide, chữ Việt đúng dấu |
| Video | Chạy sau khi thêm `ffprobe` | 30,2 giây, 1920x1080, có phụ đề, không tiếng; xuất mất 54 giây |
| Máy chủ MCP | Chạy | 2 công cụ, 10 lệnh mẫu, 22 tài liệu; chặn ghi ra ngoài thư mục |
| Cửa sổ xem riêng Glimpse | Chạy sau khi tự biên dịch | Mở sau 2 giây |
| **PowerPoint** | **Chạy, kết quả kém** | Tôi mở trong PowerPoint thật: mất hết sơ đồ, đổi màu, bảng rất nhỏ, chèn câu tiếng Anh |
| Giọng đọc | Chưa chạy | Cần khóa API trả phí; bạn chọn video không tiếng |
| Pi, quay ứng dụng đang chạy | Chưa chạy | Máy không có Pi; chưa có ứng dụng mẫu |

### Điểm yếu cần biết khi dùng

1. **Bước tự nhìn trang bỏ sót lỗi.** Nó báo đạt với một sơ đồ bị cắt và một mũi tên đi xuyên qua hộp. Vẫn cần người hoặc agent xem ảnh.
2. **Nút bấm luôn là tiếng Anh**, dù trang viết tiếng Việt. Không thấy cài đặt để đổi.
3. **Phông mặc định của slide thiếu chữ Việt.** Agent phải đổi sang Newsreader và Be Vietnam Pro.
4. **Trên điện thoại, sơ đồ rộng phải kéo ngang.**

## Dự án trẻ, đổi nhanh, không có kiểm tra tự động

- **Không có CI** ([API](https://api.github.com/repos/nicobailon/visual-explainer/actions/workflows)). Bộ kiểm tra tôi chạy trên Windows đạt ba trong năm. Hai cái còn lại hỏng vì liên kết tượng trưng và đường dẫn kiểu Windows, không phải vì tính năng sai.
- **Mã trong trang có thể chạy thật.** Trang máy trạng thái chứa mã Node chạy với đủ quyền của bạn, không có vùng cách ly ([tài liệu](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/machines.md)). Ba lệnh review cũng chưa dặn agent coi nội dung lạ là dữ liệu ([#157](https://github.com/nicobailon/visual-explainer/issues/157)). Hãy cẩn thận khi review mã của người ngoài.
- **Mở trang sẽ tải phông từ Google.** Tôi chỉ thấy hai máy chủ của Google Fonts, không thấy nơi nào khác.

## So với bản rút gọn: hình thức hơn nhờ phông chữ, nội dung ngang nhau

Hai agent làm cùng hai đề bằng hai bản. Bố cục gần như một. Bản gốc có phông đẹp hơn; bản rút gọn không gọi mạng. Mỗi đề chỉ chạy một lần, nên khác biệt về nội dung chưa nói lên điều gì.

**Bản rút gọn có ba lỗi thật:**

| Lỗi | Bằng chứng |
| :--- | :--- |
| Bước nhìn trang bị bỏ qua mà lệnh vẫn báo thành công | Dòng `Visual check skipped`, mã thoát 0. Bản gốc trong Harness cũng vậy |
| Hai chỗ dẫn tới mục không tồn tại | `references/style-guide.md:42`, `commands/generate-web-diagram.md:8` |
| Phông khai báo nhưng không có | CSS gọi Geist và IBM Plex; trang hiện bằng phông Windows |

Với việc chuyên sâu, công cụ khác mạnh hơn: `motion-studio` cho video và [skill pptx của Anthropic](https://github.com/anthropics/skills/tree/main/skills/pptx) cho PowerPoint. Tôi không tìm thấy nghiên cứu nào chứng minh trang HTML giúp review đúng hơn Markdown.

## Trong Harness: đủ tệp, thiếu gói

| Mục | Kết quả |
| :--- | :--- |
| Trùng lặp | Hai bản cùng tồn tại theo quyết định của bạn ở #245. Video trùng `motion-studio` |
| Nơi ghi tệp | `~/.agents/diagrams/` hoặc đường dẫn bạn chọn. Không sửa cài đặt |
| Khởi động phiên | Không chặn bước nào |
| Bốn host | Cài được cả bốn; mới chạy trên Claude Code |
| Ngữ cảnh | Bản gốc: bạn tự gọi, mô tả 297 ký tự. Bản rút gọn: 121 ký tự, luôn nạp. MCP thêm khoảng 860 token (3.439 ký tự) nếu bật |
| Dữ liệu | Google Fonts khi mở trang. Nếu có khóa API, lời đọc gửi tới dịch vụ giọng nói |
| Giấy phép | MIT |

**Vì sao MCP hỏng:** `mcp/server.mjs` đọc `package.json` ở hai thư mục phía trên. Khi chép riêng thư mục skill vào Harness, tệp đó không đi theo. Trong bản thử, tôi thêm `package.json` vào thư mục skill, sửa dòng 18 và cài gói; MCP chạy lại.

## Tích hợp trọn bộ: ba việc cho bản gốc, ba sửa cho bản rút gọn

1. Thêm `package.json` vào `visual-explainer-original` và sửa một dòng của MCP.
2. Cài gói bằng một lệnh, rồi thêm `node_modules` vào `.gitignore`. Bản cài tối thiểu nặng 45 MB, mất 7 giây.
3. Ghi vào hướng dẫn: video cần cả `ffmpeg` và `ffprobe`.
4. Ở bản rút gọn, sửa hai chỗ dẫn sai và dùng chung gói để bước nhìn trang chạy.

| Phần đề nghị để ngoài | Khả năng mất đi | Lý do |
| :--- | :--- | :--- |
| `extension.ts` | Dùng trong Pi | Harness không hỗ trợ Pi, và máy không có Pi |
| Hai gói cho Pi và Glimpse (khoảng 150 MB) | Cửa sổ xem riêng | Trình duyệt đã mở được trang. Bạn có thể giữ nếu thích |

PowerPoint vẫn nên giữ, nhưng chỉ để lấy chữ và bảng. Bạn quyết định từng phần để ngoài.

## Kết luận

**Adopt, giữ trọn bộ.** Mọi khả năng bạn nhắc tới (Google Fonts, MP4, PowerPoint, MCP) đều chạy khi có đủ gói. Việc cần làm trước nhất là cài gói, vì hiện nay chúng chưa dùng được từ Harness. Xem lại kết luận nếu upstream bỏ tính năng ở phiên bản sau, hoặc lỗi [#157](https://github.com/nicobailon/visual-explainer/issues/157) gây sự cố thật.
