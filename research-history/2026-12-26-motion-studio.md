# Motion Studio: làm video đồ họa chuyển động bằng Claude Code

[Danh mục](README.md) · [Báo cáo](<../R&D/motion-studio-research/reports/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes.md>) · Ghi chú: [bản thử](<../R&D/motion-studio-research/research_notes/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes/trial.md>), [sản phẩm](<../R&D/motion-studio-research/research_notes/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes/product_and_architecture.md>), [độ chín và rủi ro](<../R&D/motion-studio-research/research_notes/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes/maturity_license_and_risk.md>), [phương án khác](<../R&D/motion-studio-research/research_notes/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes/alternatives_and_fit.md>) · [Video và mốc so sánh](../benchmarks/motion-graphics/runs/2026-12-26-motion-studio-0.4.1/README.md)

- **Ngày:** 26/12/2026. **Loại:** R&D.
- **Câu hỏi:** Harness có nên dùng skill trong [bài viết của Nhật Anh AI](https://nhatanh.ai/video-minh-hoa/) không, ở dạng nào, và nó có làm được video hướng dẫn dùng Base Harness Repo không?
- **Phạm vi:** cài trọn bộ và chạy trong thư mục nháp, dựng một video thật. Chưa cài gì vào repo này hay vào thư mục người dùng.
- **Đối tượng:** Motion Studio 0.4.1 (zip, SHA-256 `2c697e8a4a22d960dfdcb3faec19aa40ec4c47e2ab62b93d905d4a86dec647ee`) và [HyperFrames](https://github.com/heygen-com/hyperframes) 0.8.181 tại `ae02e5a`. Harness đo tại `8502630`.

| Vai trò | Công cụ | Model ID | Effort |
| --- | --- | --- | --- |
| Điều phối, cài, chạy thử tính năng, đánh giá, viết báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Ba ghi chú nghiên cứu, mỗi ghi chú một subagent | Claude Code | alias `sonnet`, không xác nhận ID | không rõ |
| Dựng video theo đúng skill, phần người dùng được mô phỏng | Claude Code | alias `opus`, không xác nhận ID | không rõ |

## Kết quả

**Adopt trọn bộ, sửa ba chỗ.** Giữ đủ 22 skill. Đặt chúng vào cả hai thư mục skill, sửa phần đầu `SKILL.md`, và chuyển đường dẫn riêng của máy sang `settings.local.json`. Chưa đẩy mã Motion Studio lên GitHub vì repo công khai còn tệp zip không có giấy phép.

- Video 85 giây được làm xong trong khoảng 23 phút, kiểm tra cuối không có lỗi. Chưa ai xem ở tốc độ thật hay nghe nhạc.
- Các tính năng cục bộ đã thử đều chạy. Chất lượng tách nền chưa rõ. Dịch vụ HeyGen, MusicGen và Parakeet chưa chạy.
- Hai lỗi thật: phần đầu `SKILL.md` sai cú pháp; máy chủ xem trước nhận lệnh ghi từ trang khác.

**Đã tích hợp cùng ngày** ([#247](../harness-improvements/1226-add-motion-studio.md)), khác báo cáo ở hai chỗ. Đường dẫn máy do một hook tự tìm, vì `settings.local.json` cũng nằm trong Git. 21 skill HyperFrames đặt `"name-only"`, vì khi chỉ cho User gọi, Motion Studio không mở được chúng.

## Phương pháp và kiểm tra

- Đọc hết 22 tệp của Motion Studio và mã HyperFrames ở đúng bản ghim trước khi cài.
- Cài bằng `install.sh` của tác giả vào một bản sao của repo, không sửa gì. Thư mục người dùng được tách riêng và tắt gửi thống kê.
- Chạy từng tính năng có trong tài liệu. Bảng kết quả nằm trong ghi chú bản thử.
- Người dùng duyệt tải thêm whisper, mô hình tách nền và Kokoro. Người dùng chọn phong cách `cobalt-grid`. Các câu xác nhận khác trong lúc dựng video là mô phỏng.
- Thử tích hợp trọn bộ trong một bản sao thứ hai rồi chạy `harness-check`.
- Đối chiếu lại năm số chính với npm, OSV và trang của Anthropic.

## Bằng chứng trái chiều

- HyperFrames có 113.748 sao và nhiều lượt tải, nhưng ít đánh giá độc lập. Một bài thử qua kết nối MCP cho rằng không video nào dùng được.
- Bài viết nói bộ cài cần khoảng 700 MB. Trên máy này chỉ mất 159 MB vì đã có Chrome.
- Bài viết ghi Claude Motion là bản thử nghiệm. Bản chính thức đã ra ngày 17/12/2026.

## Giới hạn và điều kiện đổi quyết định

- Chưa thử nhận giọng nói tiếng Việt, tách nền người thật, dịch vụ HeyGen, và ba host ngoài Claude Code.
- Chưa dựng cùng video bằng `visual-explainer-original` để so sánh.
- Xem lại nếu tác giả không cho phát hành lại, hoặc nếu một phiên mới không tự chọn được skill sau khi sửa phần mô tả.

Để kiểm chứng lại, tải zip, so mã SHA-256, rồi chạy các lệnh trong ghi chú bản thử. Số sao, lượt tải và phiên bản thay đổi theo thời gian.
