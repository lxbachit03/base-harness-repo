# teach dạy tiếp được chỉ từ các tệp đã lưu: nên giữ trọn bộ `matt-teach`

**teach (`mattpocock/skills`) là một skill biến thư mục hiện tại thành lớp học riêng cho một người, kéo dài nhiều buổi**. Ngày 26/12/2026 repo chứa nó có 357.531 sao ([GitHub API](https://api.github.com/repos/mattpocock/skills)). Skill ra đời ngày 27/5/2026, sửa gần nhất ngày 14/12/2026 ([lịch sử](https://github.com/mattpocock/skills/commits/688f28b/skills/productivity/teach)), giấy phép MIT, do một người duy trì. Harness đã có bản gốc này dưới tên `matt-teach` từ hồ sơ #245, nên câu hỏi là nên giữ nó ở dạng nào.
Khuyến nghị: **Adopt: giữ trọn bộ `matt-teach` như hiện nay; bạn quyết định có thêm ba quy tắc nhỏ hay không**.

## Trí nhớ của khóa học nằm trong tệp, không nằm trong cuộc trò chuyện

Skill chỉ gồm một `SKILL.md` và ba tệp mẫu, không có script ([thư mục](https://github.com/mattpocock/skills/tree/688f28b/skills/productivity/teach)). Khi dạy, agent tạo các tệp sau trong thư mục học:

| Tệp | Dùng để |
| :--- | :--- |
| `MISSION.md` | Ghi lý do học và kết quả muốn đạt |
| `RESOURCES.md` | Danh sách nguồn đáng tin |
| `learning-records/` | Ghi điều người học đã hiểu hoặc hay nhầm |
| `lessons/`, `reference/`, `assets/` | Bài học HTML, bảng tra nhanh, thành phần dùng lại |
| `NOTES.md` | Sở thích của người học và việc cho buổi sau |

## Hai buổi học thật đều chạy, và buổi hai nối đúng chỗ buổi một dừng

Tôi cài skill bằng `npx skills@1.12.2` cho Claude Code, Codex, OpenCode và Antigravity. Phần chạy chỉ thử trên Claude Code, theo lựa chọn của bạn. Chủ đề là giảm chi phí khi Claude Code mất bộ nhớ đệm (cache). **Tôi đóng vai người học**, nên kết quả chưa nói gì về việc bạn học tốt hơn.

| Phần | Kết quả | Bằng chứng |
| :--- | :--- | :--- |
| Hỏi mục tiêu trước khi dạy | Chạy | Lượt đầu chỉ hỏi, chưa ghi tệp nào |
| Bài 1 | Chạy, khoảng 3,6 phút | 6 câu hỏi và một phần mô phỏng đều phản hồi trong Chrome; 21 đường dẫn đều mở được |
| Dạy tiếp bằng agent hoàn toàn mới | Chạy, khoảng 3,2 phút | Agent tự dựng lại mục tiêu, điều đã biết và nội dung hai câu sai |
| Ghi nhận tiến bộ | Chạy | Đánh dấu bản ghi cũ hết hiệu lực, thêm bản ghi về lỗi hay nhầm |
| Dùng lại thành phần | Chạy | Bài 2 dùng lại `style.css` và `quiz.js` |
| Mở trên máy, không cần mạng | Chạy | Bài 1 không gọi máy chủ nào |

Hai lỗi nặng được báo ở upstream không lặp lại trong lần thử này: đáp án luôn ở vị trí đầu ([#985](https://github.com/mattpocock/skills/issues/985)) và câu hỏi không bấm được ([#1058](https://github.com/mattpocock/skills/issues/1058)). Đáp án nằm ở vị trí 1, 2, 3 lần lượt là 2, 3, 1 lần ở bài 1 và 3, 2, 3 lần ở bài 2. Hai bài là quá ít để nói lỗi đã hết.

### Ba điểm yếu thấy khi chạy

1. **Skill không yêu cầu ôn câu sai.** Agent buổi hai tự chọn làm việc này. Agent khác có thể bỏ qua.
2. **Câu hỏi dễ đoán.** Ở bài 1, bốn trong sáu câu chỉ có hai lựa chọn.
3. **Không có lịch ôn và không có điểm kết thúc.** Tài liệu của tác giả cũng nói vậy ([docs](https://github.com/mattpocock/skills/blob/688f28b/docs/productivity/teach.md)).

## Dự án khỏe nhưng không có bài kiểm tra nào cho chất lượng dạy

- **Kiểm tra tự động chỉ xem phần đầu của `SKILL.md`** ([check.yml](https://github.com/mattpocock/skills/blob/688f28b/.github/workflows/check.yml)).
- **Rủi ro chính là nội dung web.** Skill phải đọc trang bên ngoài, nên Snyk cảnh báo mức trung bình về chỉ dẫn độc cài trong trang ([Snyk](https://skills.sh/mattpocock/skills/teach/security/snyk)).
- **Cài qua chợ plugin chính thức của Claude sẽ nhận bản cũ** từ ngày 9/10/2026 ([marketplace](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json)). Bản trong Harness mới hơn.

## Phương pháp học có bằng chứng, nhưng chưa ai đo riêng teach

- **Tự nhớ lại giúp nhớ lâu hơn đọc lại** ([Roediger và Karpicke](https://doi.org/10.1111/j.1467-9280.2006.01693.x)). Tự viết câu trả lời có lợi hơn chọn đáp án ([Rowland](https://doi.org/10.1037/a0037559)).
- **Học giãn cách có tác dụng** ([Cepeda và cộng sự](https://doi.org/10.1111/j.1467-9280.2008.02209.x)), nhưng teach chỉ nhắc như lời khuyên.
- **Hai lựa chọn khác có lịch ôn thật** là [agent-tutor](https://github.com/Mohamed-El-Sharqawy/agent-tutor) và [learn-skill](https://github.com/pvpanov/learn-skill). Tôi mới đọc, chưa chạy; cả hai nhỏ hơn teach nhiều.

## Trong Harness, `matt-teach` và `lesson-path` làm hai việc khác nhau

| Mục | Kết quả |
| :--- | :--- |
| Trùng lặp | `lesson-path` biến một nguồn thành khóa học lưu trong `Lessons/` cho nhiều người. `matt-teach` dạy một người qua nhiều buổi. Nên giữ cả hai |
| Nơi ghi tệp | Chỉ thư mục học. Bản Harness có thêm quy tắc dùng thư mục ngoài repo Harness |
| Khởi động phiên | Không chặn hay đổi bước nào |
| Bốn host | Cài được cả bốn; mới chạy trên Claude Code. Claude Code và Codex có cờ chỉ cho người dùng tự gọi. Antigravity: chưa xác định |
| Ngữ cảnh | Mô tả 61 ký tự; nội dung 1.570 từ chỉ nạp khi gọi. Harness có 67 skill |
| Dữ liệu | Không gửi gì đi, ngoài các trang web nó đọc |
| Giấy phép | MIT |

## Tích hợp: không bỏ phần nào; ba quy tắc thêm là tùy bạn

Bản trong Harness giữ đủ nội dung của upstream. Không có phần nào cần bỏ.

| Quy tắc có thể thêm | Lý do |
| :--- | :--- |
| Buổi sau mở đầu bằng câu đã sai | Agent đã làm tốt khi tự chọn; ghi ra để lần nào cũng làm |
| Mỗi bài có ít nhất một câu tự viết đáp án | Câu hai lựa chọn dễ đoán |
| Ghi ngày ôn tiếp theo vào `NOTES.md` | Skill nhắc học giãn cách nhưng không có lịch |

## Kết luận

**Adopt, giữ nguyên trọn bộ.** Khả năng mạnh nhất, dạy tiếp từ tệp, đã được chứng minh bằng một agent không biết gì về buổi trước. Bước tiếp theo là bạn học thử một chủ đề thật. Xem lại kết luận nếu bạn nhớ ít hơn so với hỏi thẳng trong chat, hoặc câu hỏi lại hỏng.
