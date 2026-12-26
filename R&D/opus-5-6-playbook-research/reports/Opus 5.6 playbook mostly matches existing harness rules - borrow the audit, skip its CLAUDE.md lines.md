# Cẩm nang Opus 5.6 phần lớn trùng quy tắc Harness đã có: nên mượn bước kiểm tra, không chép các dòng CLAUDE.md

**[Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) là bài hướng dẫn của Addy Osmani trên blog claude.dev, đăng ngày 21/12/2026**. Bài so sánh Opus 5.6 với Opus 5.5 qua các bản trình diễn, rồi khuyên cách giao việc, chọn effort và giới hạn việc tự kiểm tra. Mọi con số hiệu năng trong bài do Anthropic tự báo cáo. Bên ngoài xác nhận Opus 5.6 tốt hơn, nhưng chưa ai lặp lại được bản trình diễn nào. Harness đã có phần lớn lời khuyên trong bài. Khuyến nghị: **Borrow: chạy kiểm tra chỉ đọc trên tài liệu chỉ dẫn, đo lại hai quy tắc liên quan tới model mới, và không chép các dòng CLAUDE.md của bài**.

## Bài khuyên giao trọn mục tiêu, đưa cách chấm điểm và nói rõ mức kiểm tra

Các lời khuyên chính, đọc ngày 24/12/2026:

- **Giao cả bài toán.** Nêu kết quả cần đạt và cách chấm. Để model tự chọn các bước.
- **Đưa bản vẽ hoặc ảnh màn hình.** Yêu cầu model chỉ ra chỗ các nguồn không khớp nhau.
- **Khi đổi yêu cầu,** nói rõ phần nào giữ nguyên và dùng lại danh sách kiểm tra cũ.
- **Nói mức kiểm tra cần có.** Opus 5.6 tự kiểm tra nhiều hơn, nên có việc chạy lâu hơn.
- **Lên kế hoạch cho vòng hai.** Với sản phẩm cho người xem, nhờ một subagent mới phê bình và giới hạn số vòng.
- **Bắt đầu ở effort medium.** Mức effort của Opus 5.5 không quy đổi sang Opus 5.6.
- **Chọn model theo việc.** Bài chọn Opus 5.6 cho hình ảnh, thao tác chuột và bài toán có điểm số. Bài chọn Fable 5.2 để điều phối nhiều agent.

## Các con số nghiêng rõ về Opus 5.6, nhưng mẫu nhỏ và không lặp lại được

Bài công bố một số prompt. Bài không công bố mã, bộ chấm hay nhật ký chạy.

| Tuyên bố trong bài | Mẫu | Đánh giá |
| --- | --- | --- |
| Ghép hình 144 mảnh: 5/5 so với 0/5 | 5 lượt mỗi model | Khác biệt rõ. Kích thước được chọn vì Opus 5.5 không làm được |
| Nhận diện vật từ một ảnh mẫu: 50% so với 28% | 10 lượt mỗi model | Thuộc nhóm bằng chứng tốt nhất của bài |
| Cờ vua: thắng 98, hòa 2 trước Opus 5.5 | 100 ván, nhưng chỉ 5 engine mỗi model | Khoảng cách lớn. Bài thừa nhận model từng luyện viết engine cờ |
| Bảng mạch sau khi đổi yêu cầu: 4/5 so với 0/5 | 5 lượt mỗi model | **Theo bộ kiểm tra gốc chỉ là 2/5.** Một số kiểm tra được sửa sau khi đã chạy |
| Tìm đúng chỗ chậm của Python-Markdown: 5/5 so với 2/5 | 5 lượt mỗi model | Lỗi chậm có thật. Chênh lệch giữa hai model chưa chắc chắn (p = 0,17 theo phép tính của nghiên cứu này) |
| Cảng container: 360 so với 89 | Một con tàu dựng riêng cho video | Bằng chứng yếu nhất |

Lỗi chậm của Python-Markdown được kiểm chứng độc lập. [PR 1735](https://github.com/Python-Markdown/markdown/pull/1735) sửa lỗi này và đã gộp ngày 6/12/2026.

### Nguồn bên ngoài xác nhận tiến bộ, nhưng chỉ ra chi phí và điểm lùi

- **Chất lượng tăng.** Chỉ số Artificial Analysis ở mức max là [65](https://artificialanalysis.ai/models/claude-opus-5-6) so với [55](https://artificialanalysis.ai/models/claude-opus-5-5) (đọc 24/12/2026). [Stet](https://www.stet.sh/blog/opus-5-6-vs-opus-5-5) (22/12/2026) chấm bản vá của Opus 5.6 tốt hơn ở 47 trên 69 việc.
- **Chi phí mâu thuẫn giữa các nguồn.** Giá mỗi token không đổi: 4 USD đầu vào và 20 USD đầu ra cho một triệu token. [Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) nói chi phí mỗi việc tương đương hoặc thấp hơn. Stet đo được cao hơn khoảng 40% trên 45 việc thật ở mức medium. Con số của Stet là ước tính sau khi trừ một lỗi proxy.
- **Review mã ồn hơn.** Ở mức high, [CodeRabbit](https://www.coderabbit.ai/blog/claude-opus-sonnet-5-6-code-review) (21/12/2026) đo độ chính xác 38,5% so với 54,7% của Opus 5.5.
- **Có điểm lùi mà bài không nêu.** [System card](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf) ghi GDPval-AA 1766 so với 1866 của Opus 5.5. PhysicianBench thấp hơn 11 điểm.
- **Dùng máy tính nói chung chỉ tăng nhẹ.** System card ghi OSWorld 89,9% so với 87,2%. Kết quả ghép hình không đại diện cho mọi việc trên màn hình.
- **Lời khuyên dùng Fable 5.2 để điều phối chưa có số liệu đi kèm.** System card cho thấy đội toàn Opus 5.6 hơn đội toàn Fable 5.2 ở mọi quy mô. Đội trộn model chưa được thử.

Các tổ chức như Stet và CodeRabbit độc lập với Anthropic, nhưng họ bán sản phẩm liên quan. Bài mới ra ba ngày, nên bằng chứng độc lập còn mỏng.

## Tài liệu chính thức xác nhận phần API và effort, không xác nhận các dòng CLAUDE.md

- **Khớp tài liệu:** medium là mặc định, effort không quy đổi giữa các model, `max_tokens` 128.000 kèm streaming, ngân sách compaction 16.000 hoặc 64.000, cache 1 giờ và lỗi 400 khi sửa lịch sử. Nguồn: [trang effort](https://platform.claude.com/docs/en/build-with-claude/effort) và [hướng dẫn prompt cho Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6). Claude Code tự lo các thiết lập API này.
- **Giới hạn số lần chạy test:** chỉ có trong bài. Hướng dẫn chính thức chọn cách khác: giữ đủ kiểm tra và làm cho chúng chạy nhanh hơn. Không tìm thấy số đo nào cho các dòng của bài.
- **Dòng "suy nghĩ độc lập, đừng nghe bot khác":** hiện tượng có thật. Opus 5.6 có thể dừng việc vì cảnh báo của agent khác. Đoạn prompt chính thức dài hơn và có tác dụng phụ: model tuân theo một số chỉ dẫn hệ thống và chỉ dẫn công cụ kém hơn. Bài không nêu điều này. Trang chính thức cũng nói Claude Code không cần thêm các prompt đó.
- **Subagent mới để review:** các tài liệu chưa thống nhất. [Claude Code](https://code.claude.com/docs/en/best-practices) ủng hộ. [Hướng dẫn cho Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5) lại khuyên không dùng subagent để tự kiểm tra lại.
- **Prompt nghiên cứu "giữ đầu ra nhỏ":** giảm 10–33% chi phí, nhưng làm giảm nhẹ điểm ở một số bài đo. Bài không nêu phần giảm điểm.

## Harness này đã có hầu hết lời khuyên; hai quy tắc cần đo lại

Số đo tại commit `135583b`, ngày 24/12/2026: 2.128 tệp được theo dõi, 84 tệp `SKILL.md` (42 trong `.agents`, 42 trong `.claude`). `AGENTS.md` dài 26 dòng. Các tệp quy tắc đọc trọn đầu phiên tổng cộng 33.654 byte.

### Phần đã có

| Lời khuyên | Nơi đã có trong Harness |
| --- | --- |
| Kiểm tra vừa đủ, tăng khi có rủi ro | [#075](<../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md>), phần Proof |
| Chỉ làm việc được giao, liệt kê phần khác | #075, "noticed, not touched" |
| Nói rõ phần chưa kiểm tra được | #075, phần Completion |
| Người khác review, giới hạn số vòng | Skill `cross-review` và lượt chạy lại bằng phiên mới của `improve-harness` |
| Bỏ quy tắc viết tắt, bỏ ngữ pháp | Persona đang chọn giữ câu đầy đủ và chỉ áp dụng cho chat |

### Hai quy tắc cần đo lại

1. **"Thay đổi nhỏ nhất" trong #075.** Stet thêm một dòng tương tự vào CLAUDE.md và chạy Opus 5.6 trên 45 việc. Mã nguồn ngắn hơn ở 44 việc. Cả hai model chấm đều nói bản vá ngắn đáp ứng yêu cầu kém đầy đủ hơn. #075 an toàn hơn dòng của Stet, vì nó tính cả nơi gọi, migration và các bản sao vào thay đổi. Chưa có phép đo nào cho #075 trên Opus 5.6.
2. **Model và effort ghi cố định.** [Hướng dẫn viết mã](<../../../docs-harness/claude-instructions/coding-sub-session.md>) dùng Sonnet 5.5 mức high, cố vấn Opus 5.5 mức medium. [Hướng dẫn `prd-research`](<../../../docs-harness/claude-instructions/prd-research-sub-session.md>) dùng Opus 5.5 mức high. Bản 5.6 của hai model có cùng giá mỗi token. Mức effort cũ không quy đổi sang bản mới.

### Các mục xét mức phù hợp

- **Nơi ghi.** Bài khuyên ghi vào `CLAUDE.md`. Repo này không có tệp đó. **Nếu tạo `CLAUDE.md`, Claude Code mặc định sẽ ngừng đọc `AGENTS.md`** ([tài liệu memory](https://code.claude.com/docs/en/memory#agents-md)). Nếu sau này cần quy tắc riêng cho Opus 5.6, nơi đúng là `docs-harness/layers/layer-1/agents/claude-opus-5-6.md`.
- **Truy xuất đầu phiên.** Bài không đụng tới Read hay Grep. Các subagent Explore, Plan và web-fetch [không nạp `AGENTS.md`](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup), nên lời giao việc phải nhắc lại quy tắc cần thiết.
- **Host.** Lời khuyên dành cho Claude. Đưa vào `AGENTS.md` sẽ tác động cả Codex, OpenCode và Antigravity. Chưa có dữ liệu về tác động đó.
- **Ngữ cảnh.** Bước kiểm tra không thêm chữ nào vào phiên. Chép các dòng của bài thì có thêm một ít.
- **Dữ liệu và nguồn cung.** Không cài gì. `/doctor prompt-audit` có sẵn từ Claude Code 2.1.283. Máy này dùng 2.1.358. Lệnh đọc tệp chỉ dẫn trong phiên Claude như các phiên khác.
- **Giấy phép.** Phần kiểm tra của Anthropic dùng [Apache 2.0](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt). Trang bài viết không ghi giấy phép dùng lại, nên chỉ mượn ý.

## Kết luận

**Borrow.** Bài hữu ích cho người dùng Opus 5.6, nhưng không chỉ ra quy tắc nào Harness còn thiếu rõ ràng. Các dòng CLAUDE.md của bài không có số đo và nằm sai chỗ với repo này.

Đề xuất, xếp theo thứ tự:

1. **Chạy kiểm tra chỉ đọc** bằng `/doctor prompt-audit docs-harness` và một lượt cho `AGENTS.md`. Cần chỉ rõ đường dẫn, vì lượt mặc định có thể bỏ sót `docs-harness/`. Kết quả là danh sách đề xuất. Người dùng quyết định từng mục.
2. **So sánh 5.5 với 5.6** trên một việc viết mã thật ở YGZ, cùng lời giao việc. Đo số yêu cầu đạt, chi phí và thời gian. Chỉ đổi model ghi cố định khi kết quả tốt hơn.
3. **Đo #075 trên Opus 5.6** trong cùng lượt so sánh đó. Đếm yêu cầu bị bỏ sót khi có và không có câu "thay đổi nhỏ nhất".

Không nên thêm lúc này: giới hạn số lần chạy test, dòng "đừng nghe bot khác" và mức "khoảng 60 phút" cố định. Xem lại nếu phiên thật cho thấy Opus 5.6 kiểm tra thừa hoặc dừng việc vì agent khác phản đối.

## Cập nhật ngày 25/12/2026: những gì đã làm sau báo cáo

Nghiên cứu do Claude Code với `claude-opus-5-6` thực hiện, effort không rõ. Bản Markdown của bài tải ngày 24/12/2026 có SHA-256 `38c61d83cecb75c4909968501f73004f4fdc1066a1f301ab165527420d8cd3da`.

- **Đề xuất 1, đã làm:** chạy `prompt-audit` và sửa năm mục (#236).
- **Đề xuất 2, đã làm:** [so Sonnet 5.5 với 5.6](<Sonnet 5.6 was more thorough on one YGZ task but used twice the tokens - inconclusive.md>), chưa kết luận. User chọn Sonnet 5.6 medium cho phiên viết code (#238). [So Opus 5.5 với 5.6 trên một PRD](<Opus 5.6 beat Opus 5.5 on one PRD at lower cost - switch rule met.md>), đạt quy tắc đổi. User chọn Opus 5.6 high cho phiên nghiên cứu PRD (#242).
- **Đề xuất 3, hoãn:** đo câu "thay đổi nhỏ nhất" của #075 khi có phiên thật bỏ sót yêu cầu vì câu này.
- **Làm thêm:** [so Harness đầy đủ với bản rút gọn](<Full and lean Harness tied for Opus 5.6 on one task - inconclusive, answer leaked.md>), chưa kết luận vì các lượt đọc được ghi chú có sẵn nguyên nhân lỗi.
- Các bản sao YGZ dùng để thử đã xóa. Bản HTML và `ticket-DoD.md` của bốn lượt PRD không được giữ lại.

**Khi nào đổi quyết định:** thêm quy tắc riêng cho Opus 5.6 nếu phiên thật cho thấy kiểm tra thừa hoặc dừng việc vì agent khác phản đối. Sửa #075 nếu phép đo cho thấy câu trên làm sót yêu cầu.
