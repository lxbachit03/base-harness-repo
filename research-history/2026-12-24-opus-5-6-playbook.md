# Cẩm nang dùng Opus 5.6 của claude.dev

[Danh mục](README.md) · [Báo cáo](<../R&D/opus-5-6-playbook-research/reports/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines.md>) · Ghi chú: [bằng chứng](<../R&D/opus-5-6-playbook-research/research_notes/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines/claims_vs_evidence.md>), [đối chiếu tài liệu](<../R&D/opus-5-6-playbook-research/research_notes/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines/advice_vs_docs.md>), [mức phù hợp](<../R&D/opus-5-6-playbook-research/research_notes/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines/harness_fit.md>)

- **Ngày:** 24/12/2026. **Loại:** Deep Research · R&D.
- **Câu hỏi:** Harness nên lấy gì từ bài viết, và ở dạng nào?
- **Đối tượng:** [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), Addy Osmani, 21/12/2026. Bản Markdown tải ngày 24/12/2026 có SHA-256 `38c61d83cecb75c4909968501f73004f4fdc1066a1f301ab165527420d8cd3da`. Harness đo tại `135583b`.

| Vai trò | Công cụ | Model ID | Effort |
| --- | --- | --- | --- |
| Điều phối, đo Harness, kiểm tra nguồn, viết báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Bằng chứng cho các con số | Subagent Claude Code | không rõ, yêu cầu `opus` | không rõ |
| Đối chiếu tài liệu chính thức | Subagent Claude Code | không rõ, yêu cầu `opus` | không rõ |

## Kết quả

**Borrow.** Harness đã có phần lớn lời khuyên. Không chép các dòng CLAUDE.md của bài. Tạo `CLAUDE.md` còn làm Claude Code mặc định ngừng đọc `AGENTS.md`. Đề xuất chạy `/doctor prompt-audit` chỉ đọc, so sánh model 5.5 với 5.6, và đo lại câu "thay đổi nhỏ nhất" của #075 trên Opus 5.6. Lúc viết báo cáo, chưa làm bước nào trong số này.

**Bổ sung cùng ngày:** đã so Sonnet 5.5 với 5.6 trên một tác vụ YGZ: hai lượt 5.5 high, hai lượt 5.6 high và hai lượt 5.6 medium. Cả sáu lượt đạt mọi tiêu chí. Sonnet 5.6 làm kỹ hơn nhưng dùng 2,0 lần token ở high và 1,68 lần ở medium, nên kết quả là **chưa kết luận** theo quy tắc đã định. Sau đó User chọn đổi phiên viết code sang Sonnet 5.6 medium (#238). Xem [kết quả so sánh](<../R&D/opus-5-6-playbook-research/reports/Sonnet 5.6 was more thorough on one YGZ task but used twice the tokens - inconclusive.md>).

**Bổ sung ngày 25/12/2026:** đã so Opus 5.5 high với Opus 5.6 high trên một PRD, mỗi model hai lượt. Opus 5.6 đạt 16,75/17 điểm trung bình, Opus 5.5 đạt 15,5/17. Chi phí ước tính của 5.6 bằng 0,88 lần. Kết quả **đạt quy tắc đổi** đã định trước, nhưng mẫu nhỏ và đề do Opus 5.6 viết. Cùng ngày, User chọn đổi phiên nghiên cứu PRD sang Opus 5.6 high (#242). Xem [kết quả so sánh](<../R&D/opus-5-6-playbook-research/reports/Opus 5.6 beat Opus 5.5 on one PRD at lower cost - switch rule met.md>).

**Kết thúc ngày 25/12/2026** theo quyết định của User:

- Đã chạy `prompt-audit` và sửa năm mục (#236).
- Đã so model: phiên viết code dùng Sonnet 5.6 medium (#238), phiên nghiên cứu PRD dùng Opus 5.6 high (#242).
- Hoãn phép đo câu "thay đổi nhỏ nhất" của #075 trên Opus 5.6. Làm khi có phiên thật bỏ sót yêu cầu vì câu này.
- Đã xóa các bản sao YGZ dùng để thử. Bộ đề, bản diff, báo cáo Markdown và bản chấm vẫn nằm trong [thư mục R&D](../R&D/opus-5-6-playbook-research/). Bản HTML và `ticket-DoD.md` của bốn lượt PRD không được giữ lại.

**Bổ sung sau khi kết thúc, ngày 25/12/2026:** User muốn biết Harness có giới hạn Opus 5.6 không. Đã so Harness đầy đủ với bản rút gọn trên một việc sửa lỗi YGZ, mỗi nhóm hai lượt Opus 5.6 high. Điểm trung bình 13,25 và 13,5 trên 15, chi phí gần bằng nhau, nên kết quả là **chưa kết luận**. Cả bốn lượt đã đọc ghi chú cũ có sẵn nguyên nhân lỗi, nên phép thử không đo được khả năng tự tìm nguyên nhân. Bản đầy đủ sửa ít dòng hơn khoảng một nửa, và không thấy #075 làm sót yêu cầu. Xem [kết quả](<../R&D/opus-5-6-playbook-research/reports/Full and lean Harness tied for Opus 5.6 on one task - inconclusive, answer leaked.md>).

## Phương pháp và kiểm tra

- Đọc toàn văn bài bằng trình duyệt. Tài liệu và mã nguồn chỉ được đọc, không cài và không chạy.
- Điều phối viên mở lại nguồn gốc của các điểm chính: bài ra mắt, system card, Stet, CodeRabbit, PR 1735, tài liệu memory, sub-agents, prompt cho Opus 5.6 và mã nguồn của prompt-audit tại `719bc4d`.
- Các số liệu khác trong hai ghi chú web dựa vào subagent, gồm Artificial Analysis, Zapier, Arena, Hacker News và các issue GitHub.
- Các giá trị p do subagent tính bằng Fisher exact test hai phía.

## Bằng chứng trái chiều và giới hạn

- Chi phí: Anthropic nói tương đương hoặc thấp hơn. Stet đo cao hơn khoảng 40% trên 45 việc.
- Mức tự kiểm tra: Anthropic nói nhiều hơn. Một số người dùng GitHub báo model bỏ qua kiểm tra. Các báo cáo này không có đối chứng.
- Bài mới ra ba ngày. Chưa tìm thấy ai lặp lại các bản trình diễn.
- Harness được đọc theo tệp chỉ định. Không tìm kiếm toàn repo, vì worker tìm kiếm cần đăng nhập Claude CLI.
- Lúc viết báo cáo, chưa chạy `prompt-audit` và chưa đo Opus 5.6 trên việc của Harness. Hai việc này được làm sau đó, xem phần Kết quả.

## Điều kiện đổi quyết định

- Thêm quy tắc riêng cho Opus 5.6 nếu phiên thật cho thấy kiểm tra thừa hoặc dừng việc vì agent khác phản đối.
- Đổi model ghi cố định nếu bản 5.6 đạt nhiều yêu cầu hơn với chi phí chấp nhận được.
- Sửa #075 nếu phép đo cho thấy câu "thay đổi nhỏ nhất" làm sót yêu cầu.

Để kiểm chứng lại, mở các liên kết trong báo cáo và ghi chú. Bảng xếp hạng và tài liệu trực tuyến có thể thay đổi.
