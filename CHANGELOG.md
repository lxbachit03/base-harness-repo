# Lịch sử phát hành Base Harness

## 2.2.0 — 2026-12-22

Bản này bổ sung hai skill, nâng tổng số lên 41. Định dạng JSON của
Harness Check vẫn ở phiên bản 1.

### Thay đổi

- [Runtime Verification](docs-harness/runtime-verification/README.md)
  đối chiếu cấu hình và kết quả thực thi với tiêu chí đã xác định. Dùng
  `check` để đo, `replay` để đánh giá lại bằng chứng đã lưu. Khi cần,
  [giải ticket](docs-harness/tickets/README.md#runtime-evidence-when-solving)
  và [cải tiến Harness](.agents/skills/improve-harness/SKILL.md#3-exercise-the-changed-behavior)
  gọi cùng quy trình. Không bắt buộc tạo Registry hoặc lưu kết quả.
- [Visual Explainer](.agents/skills/visual-explainer/SKILL.md) dựng báo cáo HTML
  khi được yêu cầu. Codex có [hướng dẫn chọn model nghiên cứu](docs-harness/RESEARCHER.md),
  [lịch sử nghiên cứu](research-history/README.md) và
  [phép đo đối chứng](benchmarks/README.md). Cập nhật cách gọi
  [agent-desktop](docs-harness/DESKTOP-CONTROL.md) trên Windows.
- [Bảng tra cứu theo revision](R&D/lauren-software-factory-research/base-history-reconciliation.md)
  giữ #212–#214 cho YGZ. Ba hồ sơ từng mang các số này ở `b801fa7`
  hiện là #232–#234.
- Bản xuất Git giữ LF cho cả hai bản `replay_score.py` để tái hiện
  kết quả #224 và #225 trên Windows. Các mã băm gốc được giữ nguyên.

### Nâng cấp từ 2.1.0

1. Dùng Base sạch từ tag `2.2.0` và
   [công cụ xem trước của bản đích](.agents/skills/harness-retro/LOOP.md#preview-a-sync).
   So sánh với mốc Base thực tế của Consumer và kiểm tra các chỉnh sửa riêng.
2. Giữ nguyên hai thư mục `docs-harness/plans/active/` và
   `docs-harness/plans/completed/`, kể cả README. Giữ các liên kết kế hoạch
   riêng khi gộp INDEX. Chỉ hướng dẫn chung trong `docs-harness/plans/README.md`
   thuộc diện đồng bộ của thư mục kế hoạch.
3. Bảo vệ dữ liệu cá nhân dưới `docs-harness/runtime-verification/local/`
   và `docs-harness/formal-verification/local/`. Không sao chép kho nghiên
   cứu, benchmark hoặc tệp cấu hình Git của Base sang dự án.
4. Sao lưu trước khi ghi. Kiểm tra bằng cùng checker trước và sau nâng cấp,
   đối chiếu các tệp được bảo vệ bằng `--before` và xác nhận hai cây skill
   nếu cài cả hai. Chỉ ghi mốc mới sau khi nghiệm thu.

Đã thử nâng cấp trên Consumer giả lập từ 2.1.0. Mỗi dự án cần đối chiếu
mốc đã cài và các tùy chỉnh của chính mình trước khi áp dụng.

## 2.1.0 — 2026-12-20

Bản này giúp agent chọn đúng hướng dẫn theo nhiệm vụ và đối chiếu yêu cầu
với tài liệu nguồn. Vẫn có 39 skill và định dạng JSON phiên bản 1.

### Thay đổi

- **#202 · Nghiên cứu PRD và xử lý ticket.** [Công cụ PDF](.agents/skills/prd-research/references/pdf-evidence.md)
  kiểm tra SHA-256, trang và trích dẫn. Với báo cáo còn hiệu lực, dùng
  `--ac` để lấy các tiêu chí nghiệm thu cùng câu hỏi liên quan.
  Kiểm tra trực quan các trang có hình, bảng hoặc dấu gạch bỏ.
- **#203–#206 · Truy xuất bằng chứng.** [Top-Down và Bottom-Up](docs/PHILOSOPHY.md)
  hướng dẫn khi nào cần tìm thêm nguồn. Danh sách đầu phiên có thêm
  `REFERENCES` của plan. Khi worker tìm kiếm gặp lỗi, Claude chỉ đề xuất
  phương án phù hợp với quyền và trạng thái hook.
- **#207–#208 · Đầu phiên.** [Harness Check](.agents/skills/harness-check/references/json-output.md)
  hỗ trợ `--intent coding` và `--intent prd-research`. Có thể dùng cả hai.
  Hướng dẫn trò chuyện được trả ngay tại bước 3, gồm cả quy tắc kế thừa.
- **#209 · Điều hướng hai chiều.** Kiểm tra nhanh và đầy đủ có thêm
  `guide-routes` cho [hướng dẫn dùng chung không có ID](docs-harness/templates/README.md#routing-and-proof).
  Kiểm tra liên kết tới hook không kích hoạt hook.
- **#210–#211 · Khởi tạo và tài liệu.** [Scaffold mới](.agents/skills/init-harness-repo/SKILL.md)
  tách hướng dẫn dùng chung khỏi `layers/layer-1/agents/`. Chỉ chọn
  hướng dẫn riêng khớp model và mức effort hiện tại. Tài liệu đã cập nhật
  cách đọc lịch sử, đối chiếu nguồn và xử lý sai lệch.

### Nâng cấp từ 2.0.0

1. Dùng tag `2.1.0` làm nguồn. [Xem trước đồng bộ](.agents/skills/harness-retro/LOOP.md#preview-a-sync)
   dựa trên mốc đã cài của Consumer. Sao lưu trước khi ghi, giữ tùy chỉnh
   cục bộ, ticket, cấu hình host và dữ liệu kiểm chứng cá nhân.
2. Đồng bộ công cụ và hướng dẫn cùng phiên bản. Kiểm tra lại các liên kết
   hai chiều sau khi gộp. Các bản cài cũ có thể xuất hiện cảnh báo mới
   nếu chỉ cập nhật checker. Với JSON, đọc cả `note` của bước 3 và
   `path` khi cần tra cứu thủ công.
3. Đối chiếu kết quả kiểm tra trước và sau bằng cùng checker. Chỉ cập
   nhật `docs-harness/.base-revision` khi đã kiểm tra xong phạm vi nâng cấp.

Chỉ bước kiểm chứng PDF bằng Python cần `pypdf` và `pdfplumber`.
MarkItDown là tùy chọn. Giữ bản PDF gốc để kiểm tra bố cục và ngữ nghĩa.

## 2.0.0 — 2026-12-16

Mốc phát hành đầu tiên, tại commit `dee69db`. Bao gồm quy trình ticket
và DoD, quản lý kiến thức Domain, lập kế hoạch đồng bộ Consumer,
kiểm tra Harness dạng JSON và Registry kết nối TLA+, Z3, Lean và Rocq.
