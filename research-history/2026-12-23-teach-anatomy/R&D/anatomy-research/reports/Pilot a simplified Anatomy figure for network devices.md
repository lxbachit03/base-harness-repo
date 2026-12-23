# Thử một hình mô phỏng đơn giản theo Anatomy cho chương Thiết bị mạng

**Pilot cho một hình, Borrow cho nguyên tắc thiết kế.** [Anatomy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md) dùng một vật thể có cơ chế hoạt động để giải thích hệ thống. Nên thử một hình SVG do đội ngũ tự xây dựng trên bản sao chương 14. Chỉ cân nhắc mở rộng nếu hình giúp người học suy luận tốt hơn cách mô tả bằng sơ đồ sẵn có. Chưa có lý do cài bộ công cụ vào SDH.

## Một trạng thái điều khiển cả hình và kết quả

[Quy trình ở bản 1482e84](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L54-L66) bắt đầu từ hành vi thật. Tác giả chọn vật thể, cơ chế, bộ phận, góc chiếu rồi vẽ theo chiều sâu. [Ví dụ bể sóng](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/examples/ripple-tank/model.mjs) tách mô hình khỏi phần hiển thị. Lợi ích cho bài học là khi thay một biến, chuyển động, số đo và lời giải cùng phản ánh một trạng thái. WebGL, 3D, in PDF và xuất bản là các lựa chọn riêng.

Quy mô nhỏ nhất trong hướng dẫn vẫn đặt mục tiêu 40–80 bộ phận. Đây là quy chuẩn thẩm mỹ của tác giả. [Phân tích tổng hợp về chi tiết gây phân tâm](https://link.springer.com/article/10.1007/s10648-020-09522-4) cho thấy chi tiết hấp dẫn nhưng không liên quan có thể làm giảm kết quả học. Nghiên cứu không đánh giá Anatomy. Vì vậy hãy loại từng chi tiết không giúp trả lời câu hỏi. Đặc biệt, vẽ ba hộp cứng cho ba chức năng có thể khiến người học hiểu sai thiết bị tích hợp.

## Có thể tách hoàn toàn bài học khỏi công cụ xuất bản

[Khả năng tương thích](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SKILL.md#L1-L14) do dự án công bố gồm Claude Code, Codex, OpenCode và Antigravity. Kit dùng Node.js từ 20.10 và cần Chrome hoặc Chromium cho các kiểm tra. [Mã chụp ảnh](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/capture.mjs#L75-L95) có đường dẫn Chrome trên Windows. Chưa thử Brave, Windows hay từng host. HTML độc lập có thể chứa JavaScript. Không đưa HTML từ ngoài vào dữ liệu bài học.

[Phạm vi tin cậy](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/SECURITY.md) yêu cầu chỉ dùng công cụ duyệt với trang đáng tin. [Mã xuất bản](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/scripts/publish.mjs#L273-L309) có thể gọi GitHub và đọc thông tin phiên trước khi dừng ở bước chạy thử gửi bài. Khi gửi thật, nội dung prompt có thể xuất hiện trong pull request. Đây là nhánh tùy chọn. Không dùng nhánh này, kể cả chạy thử. Không cài CLI, thêm hook, đổi thiết lập agent hoặc tải tài sản mạng trong pilot.

## Dự án có kiểm tra kỹ thuật, hiệu quả sư phạm vẫn cần đo

Ngày 23/12/2026, [GitHub API](https://api.github.com/repos/wheresryan22/anatomy) ghi nhận 32.587 sao, tạo 08/10/2026. [Danh sách đóng góp](https://api.github.com/repos/wheresryan22/anatomy/contributors?per_page=100) có 12 tài khoản. [Bản v1.1.0](https://api.github.com/repos/wheresryan22/anatomy/releases?per_page=100) ngày 12/10 đi trước commit khảo sát ngày 18/10. [CI tại nguồn](https://github.com/wheresryan22/anatomy/actions/runs/39162856310) thành công. Chính sách hỗ trợ chỉ bao gồm đầu nhánh main. [MIT](https://github.com/wheresryan22/anatomy/blob/1482e8469b0a9e0d8cc18ea2740a01423d29ae80/LICENSE) yêu cầu giữ thông báo nếu dùng lại phần đáng kể. Cần kiểm tra riêng quyền của từng hình ngoài kho. Không dựa vào số sao để đánh giá độ chính xác.

## Cả hai trình tạo bài đều giới hạn loại hình

Ngày 23/12/2026, BaleSBH có 42 skill chính và SDH có 41. Kiểm kê dữ liệu SDH cho thấy 4 trong 372 câu Level 1 có trường `visual`. Đây là thống kê trường JSON, không đo hình ở README hay chất lượng giảng dạy. [Bộ kiểm tra BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/scripts/build_page.py#L107-L118) và [SDH](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/.agents/skills/lesson-path/scripts/build_page.py#L106-L117) chỉ chấp nhận `flow`, `compare`, `simulate` và `packet-journey`. [BaleSBH](https://github.com/lxbachit03/bale-sb-harness/blob/4355a6a6b49945fa31765501ec8d4357e3c94d05/.agents/skills/lesson-path/SKILL.md) dùng thêm Visual Explainer. SDH có trình tạo riêng. Thêm một nhãn `anatomy` vào JSON sẽ bị từ chối.

Giữ quy trình đọc đầu phiên hiện có. Tên và mô tả skill ngoài có thể cạnh tranh với Visual Explainer khi gọi tự động. Một hình được chọn khi soạn bài tránh thêm mô tả vào mọi phiên. Chưa đo token thực. Dùng `flow` nếu chỉ cần thứ tự, `compare` cho khác biệt vai trò và `simulate` cho lựa chọn rời rạc. Giữ `packet-journey` ở [mô hình năm lớp](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/01-network-fundamentals/05-five-layer-model/README.md). Chỉ đầu tư hình không gian khi quan hệ giữa các bộ phận cần được quan sát.

## Thử thay đúng một điều kiện ở một thiết bị

[Chương 14](https://github.com/lxbachit03/self-development-harness/blob/6d3a2878787bf73a90ce5ce2c5757b0617c439bc/Lessons/computer-networking/02-physical-and-data-link/01-network-devices/README.md) dạy phân biệt thiết bị với chức năng. Giả định laptop đã kết nối Wi-Fi, máy in có dây cùng LAN, các địa chỉ đã biết và không có luật chặn. Hộp gia đình tích hợp AP, switch và router. So sánh hai đích khi đường WAN hoạt động rồi ngắt riêng WAN. Câu hỏi trước khi mở lời giải là “Nếu vẫn in được thì điều đó chứng minh phần nào còn hoạt động? Có đủ để kết luận Internet còn hoạt động không?”

1. **Đối chứng.** Một bản `simulate` dùng cùng câu hỏi, nguồn và lời giải. Học viên chọn đích nội bộ hoặc ngoài mạng.
2. **Hình thử.** Bản nháp SVG nội bộ cho phép nhìn bên trong một hộp theo chức năng. Đèn WAN, đường đi và dòng giải thích lấy cùng trạng thái. Dừng ở điểm khác đầu tiên. Phân biệt mô hình chức năng với cấu tạo phần cứng thật.
3. **Giới hạn.** Một ngày tạo bản nháp tách biệt sau khi được phép. Không thay schema, chỉnh HTML sinh ra, lưu dữ liệu người học, dùng WebGL hay phát hành. Cho xem đáp án đúng thời điểm như bản đối chứng. Nếu cần thêm loại hình, cần xin quyết định riêng về validator, renderer và hai bản skill.
4. **Kiểm tra kỹ thuật.** Cả bốn tổ hợp đích và WAN phải khớp lời giải, có nguồn, dùng được bằng bàn phím, màn hình hẹp, offline, giảm chuyển động và bản chữ. Kiểm tra tạm dừng, lùi bước và chạy lại nếu có chuyển động. Không đạt một tiêu chí thì quay lại `simulate`.
5. **Đo học tập.** Sau 48 giờ, dùng hai tình huống mới tương đương, đổi thứ tự giữa người học nếu có thể. Chấm theo ba tiêu chí phạm vi, chức năng và lý do. Chỉ mở rộng khi bản hình hơn đối chứng ít nhất một điểm trên ba, không tăng hiểu nhầm “mỗi chức năng cần một hộp”. Nếu chỉ có một người, kết quả chỉ định hướng lần thử sau. Tránh kết luận nhân quả vì có hiệu ứng học trước.

## Kết luận

Mượn cách đồng bộ hình và lời giải, thử một hình tách biệt. Nếu sơ đồ hiện có cho kết quả ngang bằng thì giữ sơ đồ. Nếu hình có lợi thế, bước tiếp theo là thiết kế bộ hiển thị cục bộ nhận dữ liệu đã kiểm tra. Chưa thực hiện pilot.
