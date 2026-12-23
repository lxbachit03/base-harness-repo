# Dạy tiếp qua nhiều phiên và minh họa cơ chế trong SDH

**Nên kết hợp có chọn lọc.** Ưu tiên mượn cách chọn câu hỏi của [AI Hero /teach](https://www.aihero.dev/skills-teach). Dùng [Anatomy](https://github.com/wheresryan22/anatomy) làm tài liệu thiết kế cho một thử nghiệm hình tương tác. Giữ `lesson-path` điều phối và Visual Explainer trình bày. Chưa cài đặt hay thay đổi khóa học.

## Câu hỏi và kết quả ngày 23/12/2026

Deep Research và R&D qua BaleSBH. Hai nguồn bổ sung gì cho cách tạo bài, dạy và học tiếp trong SDH? Phần nào nên giữ ngoài hệ thống?

| Đối tượng | Báo cáo tiếng Việt | Ghi chú tiếng Anh |
|---|---|---|
| AI Hero /teach | [Borrow cách ghi bằng chứng](2026-12-23-teach-anatomy/R&D/teach-research/reports/Borrow%20evidence%20based%20learning%20records%20from%20teach.md) | [Cơ chế](2026-12-23-teach-anatomy/R&D/teach-research/research_notes/Borrow%20evidence%20based%20learning%20records%20from%20teach/product.md) · [Độ trưởng thành](2026-12-23-teach-anatomy/R&D/teach-research/research_notes/Borrow%20evidence%20based%20learning%20records%20from%20teach/maturity.md) · [Độ phù hợp](2026-12-23-teach-anatomy/R&D/teach-research/research_notes/Borrow%20evidence%20based%20learning%20records%20from%20teach/fit.md) |
| Anatomy | [Pilot hình đơn giản](2026-12-23-teach-anatomy/R&D/anatomy-research/reports/Pilot%20a%20simplified%20Anatomy%20figure%20for%20network%20devices.md) | [Cơ chế](2026-12-23-teach-anatomy/R&D/anatomy-research/research_notes/Pilot%20a%20simplified%20Anatomy%20figure%20for%20network%20devices/product.md) · [Độ trưởng thành](2026-12-23-teach-anatomy/R&D/anatomy-research/research_notes/Pilot%20a%20simplified%20Anatomy%20figure%20for%20network%20devices/maturity.md) · [Độ phù hợp](2026-12-23-teach-anatomy/R&D/anatomy-research/research_notes/Pilot%20a%20simplified%20Anatomy%20figure%20for%20network%20devices/fit.md) |

## Phân công và khả năng tái kiểm tra

Cấu hình người dùng chọn cho lượt này là `gpt-6.3-astra`, effort `high`. Codex chấp nhận ba lệnh giao việc với đúng cấu hình đó. Mỗi worker đối chiếu hai đối tượng theo cùng một câu hỏi.

| Lượt | Model ID | Effort | Công việc |
|---|---|---|---|
| 1 | `gpt-6.3-astra` | high | Đối chiếu bài viết với mã, đầu vào, đầu ra và tác động |
| 2 | `gpt-6.3-astra` | high | Lịch sử, kiểm tra, quản trị, giấy phép và phụ thuộc |
| 3 | `gpt-6.3-astra` | high | Phương án thay thế, tương thích với BaleSBH và SDH |
| Điều phối Codex | GPT-6, ID biến thể không rõ | Mặc định phiên, không rõ mức | Đo cục bộ, kiểm tra chéo, tổng hợp và quyết định |

Không có telemetry độc lập cho backend, token hay chi phí. Không coi các lượt là benchmark. Cấu hình mặc định trong BASE giữ nguyên.

Đọc web, GitHub API và bản sao nông ở thư mục tạm. Đối chiếu [teach](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/teach/SKILL.md) và [Anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md) theo commit trong URL. Chỉ đọc mã ngoài. Không cài, build, chạy ví dụ, xuất bản hay thu thập dữ liệu học viên. Thống kê API có thể đổi. Một số liên kết GitHub nội bộ cần quyền truy cập.

## Kiểm kê cho thấy nên thử trên một chương

Ngày 23/12/2026, chạy `git ls-files` tại [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md) và [SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/docs-harness/INDEX.md). Đếm đuôi tệp và chỉ tính skill chính theo mẫu `.agents/skills/*/SKILL.md`.

| Repo | Mục Git | Markdown | Python | JSON | Skill chính | SKILL.md gồm mirror |
|---|---:|---:|---:|---:|---:|---:|
| BaleSBH 4355a6a | 1.171 | 701 | 88 | 60 | 42 | 84 |
| SDH 6d3a287 | 1.056 | 743 | 61 | 67 | 41 | 82 |

Để đo lại, lấy các tệp `Lessons/*/lesson-data.json` ở mọi độ sâu qua Git, đọc JSON và đếm từng `level1[].visual.kind` theo khóa. Số tệp gồm cả tổng quan. Không đồng nhất với số chương. Không tính biểu đồ tự sinh hoặc hình ngoài trường đó.

| Khóa | Tệp dữ liệu | Câu Level 1 | Có visual |
|---|---:|---:|---:|
| [Computer Networking](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/README.md) | 52 | 312 | 4 gồm hai simulate, một compare và một packet-journey |
| [System Design](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/system-design/README.md) | 10 | 60 | 0 |

## Một buổi học nên diễn ra thế nào

1. **Chọn bài.** Người học chỉ định chương thì theo chương đó. Nếu yêu cầu học tiếp, đọc [mentor](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/MENTOR.md), hướng dẫn chương và bằng chứng gần nhất do người học cung cấp. Thiếu bằng chứng thì hỏi một câu chẩn đoán.
2. **Dự đoán.** Ở [chương 14](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/02-physical-and-data-link/01-network-devices/README.md), giả sử Wi-Fi và LAN vẫn hoạt động. Nếu rút riêng đường WAN, laptop còn in được tới máy in cùng LAN không? Điều gì thay đổi khi máy in ở mạng khác chỉ tới được qua WAN?
3. **Phản hồi.** Cho người học giải thích trước. Nếu nhầm, hỏi “Đích nào buộc dữ liệu rời mạng nội bộ?” Sau đó mới cho xem đường đi. Với HTML, giữ [điều kiện mở lời giải](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/assets/lesson-page.html#L391-L405). Cho phép đọc bằng chữ mà không cần chạy hiệu ứng.
4. **Kiểm tra khả năng áp dụng.** Đổi máy in thành máy chủ nội bộ và dịch vụ bên ngoài. Yêu cầu chỉ ra chức năng nào chuyển tiếp và điều kiện nào thay đổi. Tách câu trả lời độc lập khỏi câu trả lời sau gợi ý.
5. **Chuyển phiên.** Nếu người học muốn mang kết quả sang phiên khác, cung cấp tóm tắt tối thiểu trong chat để họ giữ. Không đưa câu trả lời cá nhân vào kho nghiên cứu. Phiên sau dùng tình huống mới trước khi nhắc đáp án.

Trong [System Design](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/system-design/MENTOR.md), dùng cách hỏi lại sau một khoảng nghỉ để phân biệt xác thực và phân quyền. Sơ đồ request và bảng chủ thể, hành động, tài nguyên phù hợp hơn một máy 3D vì mục tiêu là lý giải quyết định.

## Điều gì có thể thay đổi kết luận

[Thí nghiệm về tự nhớ lại](https://journals.sagepub.com/doi/full/10.1111/j.1467-9280.2006.01693.x) hỗ trợ kiểm tra trễ. [Nghiên cứu về chi tiết gây phân tâm](https://link.springer.com/article/10.1007/s10648-020-09522-4) cảnh báo việc thêm hình không liên quan. Cả hai đều chưa đánh giá hai skill trên SDH.

Tách thử nghiệm. Trước hết giữ nguyên hình và thử nối phiên. Sau đó giữ cùng quy tắc mentor, câu hỏi và thời lượng khi so sánh hai cách trình bày. Nếu thay cả hai cùng lúc sẽ khó xác định nguồn lợi ích. Bỏ phần ghi nếu không giúp chọn bài hoặc không bảo vệ được dữ liệu. Bỏ hình mới nếu không hơn `simulate` theo tiêu chí trong báo cáo. Kết luận dựa trên kiểm tra tĩnh, chưa có thử nghiệm người học, đo hiệu năng hoặc xác minh chéo bốn host.
