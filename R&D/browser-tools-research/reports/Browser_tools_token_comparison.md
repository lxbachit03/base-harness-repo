# Giữ trình duyệt theo từng host và tìm đúng nút khi trang có nhiều lựa chọn

**Borrow — giữ [cách chọn công cụ hiện có](../../../docs-harness/DESKTOP-CONTROL.md), dùng thêm `find` khi biết tên nút trên trang dài.** Ngày 31/12/2026, cả 36 lượt Playwright đều chọn đúng skill `rnd`. Với 65 nút, tìm theo tên giảm khoảng **68% token văn bản quan sát** trên cả CLI và MCP. Với 5 nút, mức giảm dưới 4%. Chưa đủ bằng chứng để đổi công cụ mặc định hoặc xếp hạng chi phí toàn tác vụ của Claude Browser và Claude in Chrome.

Nghiên cứu bằng Codex, nhóm nghiên cứu `gpt-6.3-astra`, effort mặc định của host. [Lịch sử và phạm vi](../../../research-history/2026-12-31-browser-tools.md) · [Ghi chú](../research_notes/Browser%20tools%20token%20comparison/).

## Cách đọc kết quả tạo ra chênh lệch lớn nhất trên trang 65 nút

[Thử nghiệm Windows](../research_notes/Browser%20tools%20token%20comparison/trial.md) dùng Chromium 160.0.8195.19 và hai trang nội bộ tạo từ tên skill của Harness. Mỗi lượt mở trang mới, tìm đúng một nút `rnd`, bấm theo ref hiện tại rồi kiểm tra trạng thái mới `Selected rnd`. Hai công cụ đổi thứ tự qua từng cặp.

Trung vị token văn bản mỗi lượt, đếm bằng [tiktoken 0.14.0](https://pypi.org/project/tiktoken/0.14.0/) với `o200k_base`. Mỗi ô gồm phản hồi từ lúc mở trang đến lúc xác nhận kết quả, cộng phần tệp cần đọc.

| Số nút | Công cụ | [Đọc YAML đầy đủ](../research_notes/Browser%20tools%20token%20comparison/rows.csv) | [Dùng find](../research_notes/Browser%20tools%20token%20comparison/find.csv) | Giảm | Lọc một dòng tại máy¹ |
|---:|---|---:|---:|---:|---:|
| 5 | CLI | 367 | 354 | 3,5% | 286 |
| 5 | MCP | 355 | 342 | 3,7% | 274 |
| 65 | CLI | 1.190 | 387 | 67,5% | 283 |
| 65 | MCP | 1.178 | 375 | 68,2% | 271 |

¹ Tính lại từ cùng dữ liệu sau khi kiểm tra chỉ có một kết quả khớp. Cột này giả định host đọc được tệp và chỉ chuyển dòng cần thiết cho model. Chưa tính lệnh đọc tệp. Có sáu lượt đọc đầy đủ và ba lượt `find` cho mỗi dòng. Trên trang lớn, riêng YAML chiếm 918 token. Nếu chỉ đếm stdout của CLI thì bỏ sót phần này.

**Giới hạn.** Đây là số token của văn bản được quan sát. CSV tách riêng lệnh gửi đi. Ví dụ với CLI trên trang lớn, khi cộng cả lệnh thì 1.190 + 38 = 1.228 và 387 + 48 = 435. Chưa tính lịch sử, cache, ảnh, lệnh của host hay suy luận. Thử nghiệm dùng kịch bản cố định. Không có số liệu thanh toán hoặc tổng usage của một agent tự quyết định từng bước.

## Cả hai gói Playwright đều trả phần thay đổi và đường dẫn tệp

[CLI 0.1.27](https://github.com/microsoft/playwright-cli/releases/tag/v0.1.27) và [MCP 0.0.88](https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88) cùng dùng Playwright `1.67.0-alpha-2026-12-17`. Khi trang thay đổi ít, [engine](https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/response.ts#L295-L352) có thể gửi phần khác biệt. Cả 36 lượt đều xác nhận được kết quả từ phần này. Lệnh snapshot riêng có thể trả YAML trực tiếp.

Đọc trọn [skill CLI](https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md) tốn 4.277 token theo cùng bộ đếm. Mảng định nghĩa 25 tool MCP mặc định dài 4.722 token. Bật thêm vision, PDF và devtools cho 45 tool, dài 7.391 token. Host có thể tải theo nhu cầu. Không cộng các số này mặc định vào mỗi lượt.

[137 lần gọi CLI](../research_notes/Browser%20tools%20token%20comparison/features.md) kiểm tra thêm biểu mẫu, tab, mạng, lưu trạng thái, ảnh, PDF, trace và video. Chromium, Firefox và WebKit mở được trang. Chỉ Chromium chạy bộ thao tác rộng. Trình ghi sinh mã đóng cả hai hộp thoại dù trang nhận một lần đồng ý. Lệnh thả dữ liệu tạo mã thiếu dấu nháy. Cần kiểm tra mã sinh ra trước khi phát lại. Upload thành công khi thử lại sau khi tắt ghi và thay đổi viewport. Chưa tách được tác động từng thay đổi. Chromium thử nghiệm thiếu API đăng ký WebMCP.

Microsoft phát hành hai gói theo Apache-2.0. Lịch sử npm bắt đầu ngày 26/01/2026 cho [CLI](https://registry.npmjs.org/@playwright/cli) và 13/03/2025 cho [MCP](https://registry.npmjs.org/@playwright/mcp). Cả hai cập nhật ngày 17/12/2026. [Kiểm tra nguồn và giấy phép](../research_notes/Browser%20tools%20token%20comparison/playwright_cli.md) xác nhận gói khớp với mã phát hành. Nên ghim phiên bản và kiểm tra lại phụ thuộc mỗi lần đổi engine. Chỉ chạy mã phía máy chủ từ nguồn đã kiểm tra.

## Chrome đã có trên máy nhưng chưa có phép đo mới cho Claude

[Kiểm tra tại máy](../research_notes/Browser%20tools%20token%20comparison/claude_in_chrome.md) ghi nhận Chrome 159, Claude Code CLI 2.1.358 và Claude Desktop 20.10192.1.0. [Desktop dùng bản Code riêng](https://code.claude.com/docs/en/desktop#check-your-version). Phiên Codex này không có tool của pane. Chưa xác nhận kết nối [Claude in Chrome](https://code.claude.com/docs/en/chrome) trong profile tách biệt. Không truy cập tài khoản hay phiên đăng nhập thật. Khi cần thử extension, ưu tiên Chrome vì [phạm vi hỗ trợ](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) chưa thống nhất cho Brave.

[Pane](https://code.claude.com/docs/en/desktop) có thể giữ cookie riêng. Chỉ cân nhắc extension khi cần trạng thái của profile sẵn có và người dùng yêu cầu. Theo [công thức ảnh Anthropic](https://platform.claude.com/docs/en/build-with-claude/vision), kích thước [đã đo ở #096](../../../harness-improvements/1123-browser-screenshot-scale.md) tương ứng **638 token cho 800×600 và 165 cho 400×300** nếu model nhận nguyên kích thước. Đây là ước tính giảm 74,1%. Không dùng đơn vị này để cộng vào kết quả của tiktoken.

### Dữ liệu cũ ngày 23/11/2026 vẫn hữu ích cho bài điền form

Bài cũ điền đơn giao hàng, kiểm tra bố cục và đọc mã nhỏ ở footer. CLI 0.1.25 dùng Edge. Cả sáu lượt đúng. Giữ số tổng và thời gian từ [bản trước](https://github.com/lxbachit03/base-harness-repo/blob/8e613c9/R%26D/browser-tools-research/reports/Browser_tools_token_comparison.md).

| Lượt | Pane, tổng token | CLI, tổng token | Pane, giây | CLI, giây |
|---|---:|---:|---:|---:|
| 1 | 65.692 | 68.262 | 21,8 | 25,6 |
| 2 | 65.457 | 68.418 | 21,8 | 23,0 |
| 3 | 66.505 | 69.404 | 25,1 | 35,6 |

Trừ nền trung bình 52.737 từ hai lượt 52.779 và 52.695, còn 13.147,7 token cho pane và 15.957,7 cho CLI. CLI cao hơn 21,4% sau trừ nền và 4,3% theo tổng. Hai bên kiểm tra bố cục khác cách. Chưa đo riêng tác động của skill. [Slack](https://slack.engineering/agentic-testing-where-agents-fit-in-the-e2e-testing-stack/) và [ThinkRun](https://github.com/dundas/thinkrun/blob/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/README.md) cũng cho thứ tự khác nhau tùy bài. [Đối chiếu phương pháp](../research_notes/Browser%20tools%20token%20comparison/token_economics.md) giải thích vì sao cần tính cả số lần thành công.

## Harness đã có đường dùng riêng cho mỗi host

[Kiểm kê tại 8e613c9](../research_notes/Browser%20tools%20token%20comparison/fit.md) có 4.490 tệp, gồm 1.946 Markdown và 130 tệp SKILL.md cho 65 tên. [#097](../../../harness-improvements/1123-browser-observe-text-first.md) đã ưu tiên văn bản. Không có bước nào trong lần thử cần sửa quy trình đọc đầu phiên.

| Thành phần | Đề xuất | Khả năng chưa dùng và lý do |
|---|---|---|
| Claude Browser và Claude in Chrome | Giữ pane mặc định. Dùng Chrome khi được yêu cầu | Không tự dùng SSO sẵn có vì cần quyền profile |
| CLI và skill đi kèm | Giữ [đường Antigravity](../../../harness-improvements/1124-agy-browser-playwright-cli.md). Thử tìm tên trước trên trang dài | Chưa cài skill chung. Thiếu hướng dẫn tự tải nhưng tránh ghi đè cấu hình. Bản thử sửa `.gitignore` và thêm hai thư mục skill |
| MCP và các nhóm tùy chọn | Chỉ thử stdio với `--isolated` khi cần | Chưa có tool thường trực hay profile bền vững trên Codex và OpenCode. Chưa đo được lợi ích cả phiên |
| Codex và OpenCode | Codex theo lựa chọn trình duyệt của người dùng. OpenCode chưa có quy tắc riêng | Chưa kiểm tra tự chọn tool trên cả bốn host. Chưa có cơ sở thay đổi mặc định |

Ảnh, trace và snapshot có thể chứa dữ liệu trang. Nên dùng profile riêng, giới hạn nơi lưu và kiểm tra trước khi chia sẻ. Bản thử chỉ dùng dữ liệu nội bộ giả lập. Mọi thay đổi cấu hình thật cần [quyền riêng](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).

## Kết luận

**Borrow.** Thử `find` khi đã biết tên. Nếu có nhiều kết quả hoặc thiếu ngữ cảnh, đọc vùng liên quan rồi kiểm tra lại trạng thái sau thao tác. Để quyết định đổi mặc định, nên chạy lại bài điền form trên cùng model và host Claude, luân phiên ít nhất 10 cặp. So số token thực trên mỗi lượt đúng, kể cả retry và cache. Chỉ đề xuất đổi khi tỷ lệ đúng không giảm và chi phí trung vị giảm ít nhất 10%. Đây là tiêu chí đề xuất cho lần sau.
