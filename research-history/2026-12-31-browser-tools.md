# Chi phí đọc trang trong Harness trên Windows

Ngày 31/12/2026 (UTC+07) · R&D · Base `8e613c9`. Cập nhật [báo cáo hiện có](../R&D/browser-tools-research/reports/Browser_tools_token_comparison.md) theo yêu cầu. Giữ tên tệp và thư mục cũ để bảo toàn liên kết.

Người dùng chọn `gpt-6.3-astra`. Codex giao đúng ID này cho bốn lượt nghiên cứu, một lượt kiểm tra tính năng và một lượt thử skill mới. Effort mặc định của host, không có xác nhận riêng từng lượt. Điều phối, đo bằng Python và tổng hợp trong phiên Codex hiện tại, không xác nhận được ID biến thể và effort của phiên chính.

## Cách nào giảm số token khi dùng trình duyệt?

- [Claude Browser và Claude in Chrome](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/claude_in_chrome.md) ghi điều kiện sử dụng, CLI 2.1.358 và tình trạng máy. Không có kết nối pane hoặc extension cô lập để đo Claude mới.
- [Playwright](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/playwright_cli.md) đối chiếu bản CLI 0.1.27 và MCP 0.0.88. [Kiểm kê](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/fit.md) ghi các host và 65 tên skill. [Đối chiếu nguồn](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/token_economics.md) ghi các kết quả trái chiều và tính lại dữ liệu tháng 11.
- [Quy trình](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/trial.md) dùng Chromium headless, trang loopback, tiktoken 0.14.0 o200k_base. [24 lượt đọc YAML](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/rows.csv) và [12 lượt tìm tên](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/find.csv) đều trả Selected rnd. Lấy trung vị observed theo số nút, công cụ và cách đọc. Với 65 nút, CLI giảm từ 1.190 xuống 387, MCP từ 1.178 xuống 375. Với 5 nút, CLI giảm từ 367 xuống 354, MCP từ 355 xuống 342. Không suy ra hóa đơn hoặc tổng token agent.
- [137 lệnh kiểm tra thêm](../R&D/browser-tools-research/research_notes/Browser%20tools%20token%20comparison/features.md) phát hiện mã sinh sai khi ghi hộp thoại và thả dữ liệu. Kiểm tra trước khi dùng lại. Bản sao và gói cài thử ở `%TEMP%/bt31`. Không cài toàn cục.

**Borrow.** Giữ cách chọn công cụ hiện tại. Thử tìm tên khi biết đích trên trang dài. Xem xét đổi sau khi đo ít nhất 10 cặp cùng model trên Claude, tỷ lệ đúng không giảm và trung vị chi phí giảm ít nhất 10%. Chưa triển khai thay đổi vào Harness.
