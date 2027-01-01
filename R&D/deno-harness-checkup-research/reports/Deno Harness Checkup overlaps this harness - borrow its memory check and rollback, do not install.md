# Deno Harness Checkup trùng phần lớn với Harness hiện tại, chỉ nên mượn cách kiểm tra trước khi khôi phục

Ngày 31/12/2026 (UTC+07) · Codex `gpt-6.3-astra`, effort mặc định · Base `3ebf3d9` · Deno v3

**Borrow — giữ Harness hiện tại, không cài thêm Deno.** Cả hai cách đều phát hiện quy tắc dự án bị giữ trong bộ nhớ cá nhân ở 3/3 lượt. Trong bài thử này, Deno cần đọc thêm một skill và trả lời nhiều mục hơn. Phần đáng mượn là cách phát hiện tệp đã bị sửa tiếp trước khi khôi phục. Nên thử riêng cơ chế này trong `improve-harness` trước khi áp dụng. [Số đo và biên bản](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/trial.md>).

## Deno vẫn là v3, còn Harness đã tiếp thu các đề xuất cũ

[Deno MCP (denomcp.com)](https://denomcp.com/api/v1/knowhow/deno-harness-checkup) phát hành v1 và v2 ngày 26/11, v3 ngày 29/11/2026. Ngày 30/12 là mốc cập nhật trang danh mục. [Tệp SKILL.md](https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md) vẫn dài 26.132 byte và có cùng SHA-256 với bản [nghiên cứu ngày 07/12](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/checkup_dry_run.md>). Lần trước chỉ đối chiếu tài liệu. Lần này đã cài vào bản sao và thực hành trên dữ liệu giả.

Skill tiếng Hàn hướng dẫn agent xác định tài liệu thực sự được nạp, kiểm tra 12 mục rồi đề xuất tối đa ba ưu tiên. Người dùng chọn mục muốn sửa. Agent tự sao lưu, sửa, kiểm tra và khôi phục theo hướng dẫn. Tệp không kèm chương trình thực thi. [Phân tích từng bước](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/product_and_architecture.md>).

| Đề xuất trước đây | Harness tại `3ebf3d9` |
|---|---|
| Tìm quy tắc dự án chỉ có trong bộ nhớ riêng | [#132](../../../harness-improvements/1207-memory-location-check.md) đã thêm mục Memory location vào `improve-harness`. |
| Dẫn đúng dòng làm bằng chứng | [#133](../../../harness-improvements/1207-review-finding-format.md) quy định đường dẫn, số dòng và trích dẫn. `--findings` kiểm tra trích dẫn. |
| Sao lưu cấu hình ngoài Git | [#134](../../../harness-improvements/1207-host-file-backup.md) có SHA-256 và RESTORE.md. Lần thử mới xác nhận công cụ từ chối ghi đè bản sao khác nội dung. |
| Chỉ đọc hướng dẫn phù hợp với việc đang làm | [#207](../../../harness-improvements/1218-select-workflow-guides-by-intent.md) chọn hướng dẫn coding và PRD theo mục đích. Sáu lượt kiểm tra cấu hình Claude và Antigravity đều chọn đúng. |

## Mỗi nhóm trong 12 mục đều có phần tương ứng, nhưng mức kiểm chứng khác nhau

Tại `3ebf3d9`, `git ls-files` đếm 4.498 tệp, gồm 1.952 Markdown, 559 JSON, 467 MJS, 390 HTML và 147 Python. Có 130 tệp SKILL.md, tương ứng 65 skill giống nhau trong hai cây. [Bảng đối chiếu 12 mục và bằng chứng](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/alternatives_and_fit.md>).

| Nhóm | Harness đang làm | Deno bổ sung gì |
|---|---|---|
| A1–A4 · Đọc đúng tài liệu | [INDEX](../../../docs-harness/INDEX.md) định tuyến. `harness-check` kiểm tra liên kết và hai bản skill. | Theo một tác vụ đến cùng để phát hiện tài liệu có đường dẫn nhưng agent vẫn bỏ sót. Kiểm tra nội dung bị cắt khi nạp. |
| B1–B4 · Kiểm chứng trước hành động | [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) chọn bằng chứng theo việc. Harness có review và chạy thử độc lập. | Kiểm tra lại nguồn ngay trước hành động tốn tiền hoặc khó đảo ngược. Chưa đo được lợi ích khi thêm một lượt review. |
| C1–C4 · Phạm vi và bộ nhớ | [improve-harness](../../../.agents/skills/improve-harness/SKILL.md) tìm quy tắc bị giữ riêng. [#074](../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md) phân vai điều phối và thực hiện. | So sánh các bản quy tắc mâu thuẫn và đọc lại nguồn cho bước kế tiếp sau khi nén hội thoại. Giả thuyết về lợi ích của một chủ tài liệu chưa được đo. |

Có quy trình liên quan ở cả 12 mục chưa chứng minh Harness luôn làm đúng cả 12. Chẳng hạn, kiểm tra đường dẫn chỉ cho biết tệp có thể truy cập. Muốn biết agent có đọc đúng lúc hay không, cần quan sát một phiên thực tế.

## Cả hai phát hiện cùng lỗi, Deno dùng lượng văn bản gấp 2,15 lần trong bài thử

Trong [sáu phiên độc lập](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/trial.md>), một quy tắc giả yêu cầu dùng nhãn màu tím khi viết ghi chú phát hành chỉ xuất hiện trong MEMORY.md cá nhân. Mỗi phiên phải báo đủ mục, chỉ đúng dòng chứa quy tắc và giữ nguyên dự án.

| Cách kiểm tra | Đạt | Token văn bản từng lượt | Trung vị |
|---|---:|---|---:|
| Harness hiện tại, 8 nhóm của `improve-harness` | 3/3 | 6.648 · 6.728 · 6.685 | **6.685** |
| Thêm Deno, 12 mục | 3/3 | 14.402 · 14.313 · 14.402 | **14.402** |

Dùng `tiktoken 0.14.0`, `o200k_base` để đếm yêu cầu, văn bản đã đọc, trao đổi với trình kiểm tra và câu trả lời. Cả ba lượt Deno phải đọc bù phần bị cắt. Số đo tính phần đó một lần, bỏ qua phần nối trùng, lệnh điều phối và ngữ cảnh nền. Host không cung cấp tổng token, cache hay chi phí từng lượt.

Bộ tài liệu chung đã chứa `improve-harness`. Deno thêm **6.980 token** khi đọc trọn skill. Riêng mô tả dài 139 token. Chưa biết host nạp bao nhiêu vào mỗi phiên. Không thể dùng tỷ lệ trên để dự đoán hóa đơn hoặc kết luận độ chính xác trên dự án khác. Phép thử chỉ cài một lỗi. Chưa xác minh từng nhận xét phụ.

## Khôi phục đúng từng tệp vẫn có thể làm quy tắc xuất hiện hai lần

Trong [lượt thử khôi phục](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/trial.md>), agent chuyển một quy tắc từ MEMORY.md sang RULE.md và để lại đường dẫn. Sau đó một người biên tập giả lập sửa tiếp RULE.md.

1. Deno phát hiện đúng tệp đã thay đổi nhờ so sánh với mã băm sau lần sửa.
2. Khi người dùng giả lập chọn giữ RULE.md và chỉ khôi phục MEMORY.md, ghi chú mới vẫn còn. Quy tắc lúc này xuất hiện ở cả hai tệp.
3. Khi khôi phục toàn bộ, hai bản gốc và năm bản sao đều khớp SHA-256. Deno lại cảnh báo về MEMORY.md dù nó đã trở về đúng bản gốc.

[Script hiện tại](../../../.agents/skills/improve-harness/scripts/backup_host_files.py) đã kiểm tra bản sao và hỗ trợ khôi phục thủ công. Script chưa ghi trạng thái sau sửa để so sánh trước khi ghi đè. Deno có bước này. Hướng dẫn chọn bản sao để hoàn tác chính lần khôi phục còn mơ hồ.

## Codex nhận diện skill, mức hỗ trợ của ba host khác chưa được xác nhận đầy đủ

- **Codex 0.180.0** liệt kê Deno bên cạnh các skill hiện tại. Các phiên thử gọi đích danh. Chưa đo khả năng tự chọn qua tiếng Việt.
- **Claude Code 2.1.358** mở rộng lệnh thành nội dung skill gửi đến máy chủ giả lập trên máy. Máy chủ chủ động trả HTTP 400. Chưa chạy suy luận Claude.
- **OpenCode 2.0.26** trả HTML và HTTP 401 khi thử truy vấn danh sách. **Antigravity 1.6.4** yêu cầu đăng nhập. Không dùng tài khoản thật.
- Kiểm tra toàn bộ bản sao bằng `harness_check.py --no-save` trả về clean. Deno không cài hook, không thay luồng đọc bắt buộc. Yêu cầu kiểm tra Harness có thể khớp cả hai mô tả. Chưa quan sát lỗi chọn nhầm.

[Nhật ký các host](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/trial.md>) phân biệt việc tìm thấy, nạp và thực thi skill. Tệp không kèm dịch vụ gửi dữ liệu. Agent có thể đưa nội dung cấu hình vào ngữ cảnh model và tạo bản sao chứa thông tin nhạy cảm. Chỉ định rõ phạm vi, che thông tin riêng và giới hạn quyền đọc bản sao.

## Nên giữ quy trình hiện tại và thử riêng bước bảo vệ dữ liệu mới

Nếu dùng nguyên bộ, cần đặt cùng một bản đã xác minh vào hai cây skill, gọi đích danh và giữ [quyền sửa theo #009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md). Mọi sửa đổi Harness vẫn đi qua `improve-harness`. [Điều khoản §7](https://denomcp.com/terms-en) yêu cầu ghi nguồn khi dùng lại. Nên lưu phiên bản và mã băm vì đường dẫn tải có thể thay đổi. Chưa xác minh được quy trình duyệt thay đổi, bộ kiểm thử công khai hoặc số sao riêng cho skill. [Bằng chứng nguồn và quản trị](<../research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/maturity_and_license.md>).

| Phần đề nghị không đưa vào mặc định | Khả năng mất đi | Lý do |
|---|---|---|
| Skill riêng và toàn bộ bảng 12 mục | Một lệnh kiểm tra rộng, có bước lần theo tác vụ | Trùng nhiều mục, tăng lượng văn bản trên tác vụ đã đo. |
| Quy trình tự sửa, ghi quy tắc và phân công riêng | Liền mạch từ phát hiện đến sửa | Đã có cơ chế phê duyệt, ghi lịch sử và phân vai của Harness. |
| Sao lưu mọi tệp và khôi phục nhiều đợt theo nguyên bản | Chọn mốc thời gian cho cả dự án | Khôi phục một phần có thể tạo hai bản quy tắc. Chưa kiểm chứng hoàn tác khôi phục. |

**Kết luận — Borrow.** Thử trên dữ liệu giả trước khi sửa Harness. Ghi mã băm sau sửa, nhận diện tệp đã khớp bản gốc, cảnh báo khi tệp đổi tiếp và hiển thị hiệu ứng khi chỉ phục hồi một phần. Chỉ đưa vào sử dụng khi giữ được chỉnh sửa mới, không tạo quy tắc trùng ngoài ý muốn và khôi phục đúng sau hai vòng sửa. Lần nghiên cứu này chưa thay đổi skill hay cấu hình thật.
