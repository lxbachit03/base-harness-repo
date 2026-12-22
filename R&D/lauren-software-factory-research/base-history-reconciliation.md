# Đề xuất sau #230 · Đối chiếu hai lịch sử trước khi phát hành

Ngày 22/12/2026. [Kế hoạch đang mở](../../docs-harness/plans/active/1222-reconcile-base-histories.md)
lưu trạng thái. Đây là công việc chờ quyết định ngoài đợt Runtime Verification.
Chưa có quyền đổi ID, gộp nhánh, phát hành hoặc nâng cấp Consumer thật.

## Vấn đề đã xác nhận

Tag `2.1.0` trỏ tới `c5ce828`, cũng là tổ tiên chung. Tại thời điểm
đánh giá, `main` tại `a2f9e1d` có 14 commit riêng, còn `origin/main`
tại `b801fa7` có 3 commit riêng. Lệnh `git ls-remote --heads origin refs/heads/main`
xác nhận mốc remote. Các tệp dưới đây nằm trong `harness-improvements/`.
Trong mỗi dòng, hai tệp dùng trùng cả số thứ tự, loại và ngày.

| ID đầy đủ | Bản local ở a2f9e1d | Bản đã công bố ở b801fa7 |
| --- | --- | --- |
| `#212_IMPROVE_HARNESS_1220` | `1220-ygz-blind-verification-trial.md` | `1220-codex-desktop-benchmarks.md` |
| `#213_IMPROVE_HARNESS_1220` | `1220-ygz-checkout-blind-review.md` | `1220-visual-explainer-researcher.md` |
| `#214_IMPROVE_HARNESS_1220` | `1220-ygz-checkout-runtime-verification.md` | `1220-research-history.md` |

Cả hai phía còn sửa `harness-improvements/README.md`. Khi tính cả bản
làm việc, cần rà thêm `README.md` và `docs-harness/INDEX.md`.
Gộp văn bản thành công vẫn có thể khiến người đọc lấy nhầm bằng chứng.

## Quyết định cần có

[Quy tắc định danh](../../docs-harness/templates/README.md#immutable-identity)
yêu cầu giữ nguyên ID hiện có và hỏi chủ repo khi trùng. Đề xuất ưu tiên
giữ các tham chiếu đã công bố. Với ba bản YGZ, trình chủ repo bảng ánh xạ
từ bộ ba (commit, đường dẫn, ID gốc) sang cách tra cứu riêng được chấp thuận.
Một phương án là lưu bản gốc trong hồ sơ lịch sử có chỉ rõ nguồn, rồi tạo
mục tra cứu mới bằng số còn trống khi được duyệt. Cần quyết định rõ vị trí
bản gốc, quy tắc tra cứu và các ngoại lệ trước khi làm. Nếu phải giữ cả sáu
bản trong danh mục hiện hành, cần phê duyệt cách phân biệt chúng trong
schema và checker trước. Không tự đổi ID hoặc thay toàn bộ chuỗi số.

## Kế hoạch chi tiết khi được phép

| Bước | Cách làm và bằng chứng phải giữ | Điều kiện dừng |
| --- | --- | --- |
| 1. Chốt đầu vào | Ghi lại HEAD, trạng thái Git, SHA remote và tổ tiên chung. Kiểm kê tệp chưa commit, tách #219 và handoff cá nhân. Lấy tên, ID, ngày và hash của sáu bản gốc bằng `git show`. | Mốc đã đổi hoặc phạm vi chưa rõ thì lập lại bảng đối chiếu. |
| 2. Phân loại tham chiếu | Tìm theo cả ID đầy đủ, số rút gọn, tên tệp, tiêu đề và liên kết. Gắn mỗi lần xuất hiện với bản gốc theo revision và nội dung. Đánh dấu trích dẫn lịch sử cần giữ nguyên. | Còn tham chiếu mơ hồ thì hỏi chủ repo về đúng mục đó. |
| 3. Duyệt phương án | Trình bảng ánh xạ và danh sách đường dẫn sẽ đổi. Đối chiếu quy tắc định danh, nêu ngoại lệ nếu cần. Chỉ cấp ID mới cho tài nguyên mới tại thời điểm tạo. | Chưa duyệt thì giữ nguyên hai lịch sử. |
| 4. Dựng bản thử | Dùng thư mục tạm riêng, giữ nguyên byte bản gốc và mọi tùy chỉnh ngoài phạm vi. Kiểm tra ba tệp dùng chung và hai cây skill. Không đưa active plan của Base vào Consumer. | Nếu mất nội dung hoặc đổi ý nghĩa tham chiếu thì hủy bản thử và dựng lại từ đầu vào đã chốt. |
| 5. Kiểm chứng | Chạy kiểm tra đầy đủ, đối chiếu Registry với mốc trước sửa, tra ngược cả sáu hồ sơ. Đối chiếu script và thử lại ca đạt, ca sai, dữ liệu cũ. Trên bản sao Consumer, so sánh từng phát hiện, tệp riêng và danh sách đồng bộ. | Còn ID trùng, liên kết sai, bằng chứng cũ bị nhận nhầm, hoặc lỗi mới ở Consumer thì chưa phát hành. |
| 6. Bàn giao | Báo diff, bằng chứng, giới hạn, cách phục hồi và quyết định phát hành. Xác nhận lại SHA ngay trước mọi thao tác Git đã được cho phép. | Commit, tích hợp Git, tag, push và cập nhật Consumer thật cần đúng phạm vi được yêu cầu. |

## Tiêu chí hoàn tất

Sáu kết quả đều tra được theo nguồn gốc. Danh mục mới không có ID đầy đủ
hoặc số thứ tự trùng. Người đọc lấy đúng nghiên cứu khi theo liên kết từ
mỗi phía. Checker, Registry và bản sao Consumer đều có kết quả đã đối chiếu.
Khi đạt, cập nhật kết quả trong active plan theo vòng đời của repo.
