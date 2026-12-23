# Mượn cách ghi nhận bằng chứng học tập của /teach

**Borrow.** [AI Hero](https://www.aihero.dev/skills-teach) mô tả cách dạy một chủ đề qua nhiều phiên. Phần có giá trị nhất cho SDH là quyết định câu hỏi kế tiếp từ một lần người học tự giải thích được. Giữ trình tạo bài hiện tại. Không chạy trình cài đặt.

## Một mục tiêu và một bằng chứng có thể thay đổi buổi sau

Bài của Matt Pocock cập nhật ngày 24/08/2026. Bản [teach ngày khảo sát](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md) thuộc commit `6634aff`. Skill lấy thư mục đang đứng làm nơi học. Nó dùng `MISSION.md` cho mục tiêu, `RESOURCES.md` cho nguồn, `NOTES.md` cho sở thích, thư mục cho bài HTML, tài liệu tra cứu và tài sản. Khi thiếu mục tiêu, nó phỏng vấn người học. Khi đổi mục tiêu cần xác nhận. [Quy tắc nguồn](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md#L91-L112) yêu cầu mở URL trong phiên và phân bổ vị trí đáp án đúng. Đây là hướng dẫn cho agent, chưa chứng minh giao diện sẽ tự thực thi.

[Định dạng bản ghi](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/LEARNING-RECORD-FORMAT.md) cho phép một đoạn ngắn. Người học có thể tự khai kiến thức trước đó. Bằng chứng là trường tùy chọn. Vì vậy SDH cần tách “tự khai”, “làm được với gợi ý” và “tự áp dụng được”. Một lần mở đáp án không đủ để chuyển trạng thái. Khi phát hiện hiểu sai, liên kết bản thay thế với bản cũ.

## Cài nguyên skill có thể tạo hai nơi quản lý cùng một bài

[Lesson Path](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md) đã có sáu góc nhìn, hai mức câu hỏi, kế hoạch bảy ngày và nguồn cho từng điểm chấm. [Trang HTML](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L218-L225) giữ trạng thái trong trình duyệt. [Điều kiện xem lời giải](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L391-L405) cho phép mở sau khi đạt hoặc thử hai lần. Trang tự chấm ở môi trường hỗ trợ Claude. Trên Brave độc lập, người học tự đối chiếu. Agent ở phiên mới chưa có cầu nối tự động đến dữ liệu này.

Chạy teach tại root có thể tạo `lessons/` cạnh `Lessons/`. Windows thường coi hai tên là cùng đường dẫn. Tệp HTML viết tay cũng có thể lệch dữ liệu khi build lại. Đề xuất phân quyền như sau.

| Nhu cầu | Nơi nên phụ trách | Điều kiện |
|---|---|---|
| Mục tiêu chung | README khóa học | Hỏi lại khi đổi mục tiêu cá nhân |
| Nội dung đúng | Nguồn của chương và `lesson-data.json` | Mở lại nguồn trước khi bổ sung. Không tự mở rộng phạm vi chấm |
| Cách dạy | `MENTOR.md` và hướng dẫn chương | Đọc trước khi hỏi |
| Tra cứu | `technical-terms.md` | Tránh thêm glossary HTML song song |
| Tiến độ | Tóm tắt do người học giữ hoặc hồ sơ riêng có đồng ý | Mặc định chỉ trả trong chat. Không ghi lịch sử cá nhân vào Git hay BASE |

[SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/BALE.json) giới hạn dữ liệu riêng và có quy tắc riêng cho luyện tiếng Anh. Giữ bài luyện CEFR ngắn tách khỏi khóa dài. Không gửi lịch sử khi tìm tài liệu bên ngoài. Không tự đặt lịch.

## Quy mô cộng đồng chưa đo được hiệu quả của gia sư

Ngày 23/12/2026, [API của cả kho](https://api.github.com/repos/mattpocock/skills) ghi nhận 355.283 sao, tạo 03/02/2026. [Đóng góp](https://api.github.com/repos/mattpocock/skills/contributors?per_page=100) tập trung ở Matt Pocock. [Bản phát hành](https://api.github.com/repos/mattpocock/skills/releases?per_page=100) v1.3.2 ngày 29/10 có trước [thay đổi teach](https://api.github.com/repos/mattpocock/skills/commits?path=skills/productivity/teach&per_page=100) tháng 12. Khi đối chiếu phải dùng commit ghi ở đầu. [MIT](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/LICENSE) yêu cầu giữ thông báo khi sao chép phần đáng kể. Không suy rộng giấy phép này cho mọi tài liệu ngoài kho.

[Thí nghiệm của Roediger và Karpicke](https://journals.sagepub.com/doi/full/10.1111/j.1467-9280.2006.01693.x) thấy lợi thế của tự nhớ lại khi kiểm tra trễ với đoạn văn. Điều đó ủng hộ việc kiểm tra lại sau một khoảng nghỉ. Chưa có bằng chứng từ nghiên cứu này về hiệu quả của chính skill, khả năng chấm của model hay lịch ôn tối ưu cho SDH.

## Khoảng trống nằm ở bước nối phiên

Đo ngày 23/12/2026 bằng `git ls-files` tại BaleSBH `4355a6a` và SDH `6d3a287`. Hai nơi có 42 và 41 skill chính. [Bản SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/SKILL.md) thiếu hướng dẫn học tiếp tương đương bản BaleSBH dù [mentor mạng](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/MENTOR.md) và [mentor hệ thống](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/system-design/MENTOR.md) đã có. [INDEX của SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/INDEX.md#L86) đã yêu cầu đọc mentor. Bổ sung bước chọn câu tiếp theo sau khi đọc mentor nếu triển khai. Không chép đè hai bản.

[README](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/README.md) nêu Claude Code và Codex. Với OpenCode và Antigravity, cần thử riêng cách gọi thủ công và cờ tắt kích hoạt tự động. Không thấy hook trong thư mục teach buộc đổi bước đọc đầu phiên. Chỉ đọc bản tóm tắt liên quan sau khi chọn khóa. Không đưa cả lịch sử vào context chung. Chưa đo token thực. Lệnh cài trên trang dùng phiên bản động của trình cài, có thể thay đổi thư mục skill. Phương án mượn không cần cài.

## Kết luận và bài thử đề xuất

Chọn [chương 14](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/02-physical-and-data-link/01-network-devices/README.md). Buổi đầu yêu cầu giải thích vì sao Wi-Fi vẫn nối mà máy in nội bộ hoạt động khi mất Internet. Hỏi lại điều kiện mạng và chức năng nào còn chạy. Sau phản hồi, đưa một tình huống khác. Nếu người học đồng ý, dùng tóm tắt tối thiểu như sau.

> Mục tiêu phân biệt chuyển tiếp nội bộ với định tuyến. Đã giải thích được cùng LAN sau gợi ý. Chưa tự giải thích được đích khác mạng. Buổi sau đổi sang máy chủ ở mạng khác và hỏi thiết bị nào chọn đường.

Sau 48 giờ và ngày thứ bảy, yêu cầu tự giải bài mới trước khi xem hình. Chấm riêng ba điểm gồm phạm vi mạng, vai trò thiết bị và lý do chọn đường. Xem là đủ để chuyển bài khi đạt cả ba không gợi ý ở tình huống mới. Thử thêm một phiên không có bản ghi và một bản bị thay thế. Nếu mentor suy diễn tiến độ hoặc ghi khi chưa được phép, dừng lưu và trở lại tóm tắt trong chat. Đây là tiêu chí đề xuất, chưa có kết quả người học.
