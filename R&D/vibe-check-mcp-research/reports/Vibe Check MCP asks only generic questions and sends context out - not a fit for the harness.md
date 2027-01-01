# Vibe Check MCP chưa cho thấy lợi ích đủ để tích hợp vào Harness

## Lần 2 · Harness nên giữ #075 và chỉ phản biện khi có lý do cụ thể

**Reject cho cấu hình mặc định.** Cả bốn phương án đều đạt 6/6 trên ba tác vụ Discount của YGZ. Vibe Check dùng **117 170 token** so với **114 387** của #075 (+2,4%). Phản biện độc lập kèm #075 dùng 143 800 (+25,7%). Chưa thấy lợi thế về số bài đạt. Bản Git còn lỗi HTTP và đôi khi mất lịch sử. Khuyến nghị giữ [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md), chưa thêm MCP.

Đo từ 31/12/2026 đến 01/01/2027. Codex giao việc cho gpt-6.3-astra với effort mặc định. GPT-6 điều phối và chấm. [Git 2.9.0](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/package.json) vẫn ở ed8452f như lần 1. Lần này đã chạy server và sửa mã trên bản sao [YGZ b144931](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount). Phần cuối giữ nguyên nội dung lần 1, gồm ba tình huống tĩnh khác bộ đề bên dưới.

### Cùng đạt yêu cầu, chi phí phụ thuộc cả vào lượng mã agent đọc

| Phương án | Đạt | Đầu vào coder | Đầu ra coder | Phản biện vào + ra | Tổng | Trung vị/lượt đạt |
|---|---:|---:|---:|---:|---:|---:|
| A · Chỉ yêu cầu sau bước đọc BASE | 6/6 | 95 323 | 11 841 | — | 107 164 | 18 741,5 |
| B · Vibe Check trước khi sửa | 6/6 | 93 785 | 16 218 | 7 167 | 117 170 | 21 674 |
| C · #075 | 6/6 | 101 102 | 13 285 | — | 114 387 | 20 176 |
| D · #075 và phản biện độc lập | 6/6 | 112 432 | 17 807 | 13 561 | 143 800 | 24 237 |

| Token từng lượt, lần 1 / lần 2 trong đợt mới | A | B | C | D |
|---|---:|---:|---:|---:|
| F · Thêm mức tối thiểu | 23 249 / 22 016 | 23 955 / 21 733 | 22 559 / 23 323 | 32 485 / 26 544 |
| B · Sửa trừ lượt coupon | 18 095 / 19 388 | 21 615 / 22 907 | 20 120 / 20 232 | 21 930 / 27 445 |
| R · Refactor gRPC | 11 268 / 13 148 | 11 420 / 15 540 | 14 213 / 13 940 | 17 322 / 18 074 |

So với C, B giảm 194 token ở bài F và 1 193 ở bài R, nhưng tăng 4 170 ở bài B. Tổng cộng B tốn thêm **2 783 token**. Khoản chênh nhỏ này chưa đủ để xếp hạng ổn định.

**Cách đọc.** Đây là số token văn bản ước lượng bằng o200k_base. Mỗi lượt bắt đầu từ bản sao sạch. Nhật ký gồm yêu cầu, lệnh, nội dung trả về, sửa lỗi, build và kết quả cuối trong PowerShell. Cộng riêng prompt và trả lời của worker phản biện. Khi coder đọc lại góp ý, nội dung đó cũng tính vào đầu vào coder. Dấu gạch nghĩa là không gọi phản biện. Không có số liệu billing, cache hay suy luận nội bộ. Chi phí đọc BASE chung, nghiên cứu, điều phối và bộ chấm độc lập nằm ngoài bảng. Hai lần ngắt do hạn mức làm sai lệch thời gian. Các lượt nối lại giữ nhật ký. Xem [phương pháp](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/trial.md), [24 lượt](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/runs.csv), [từng lệnh](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/events.csv) và [kiểm tra số học](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/audit.py).

A vẫn chịu quy tắc bắt buộc của BASE. C được cấp lại toàn văn #075. B gọi [vibe_check](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeCheck.ts) một lần sau khi đọc mã và trước khi sửa. Server thật gửi prompt qua giao diện Messages cục bộ tới worker Codex. Đã đối chiếu từng phản hồi với văn bản coder nhận. D dùng một worker độc lập đọc kế hoạch và #075 ở cùng thời điểm. Đây là phản biện kế hoạch, chưa thử skill cross-review trên diff. Không gọi API thương mại. Kết quả không đại diện cho Gemini mặc định.

Riêng khâu phản biện của B gồm 5 599 token vào và 1 568 token ra. D lần lượt là 11 198 và 2 363. B so với A chênh +9,3%. Phần chênh tổng còn phụ thuộc các tệp coder chọn đọc và số lần sửa. Hai lượt mỗi bài không đủ để suy ra hiệu ứng nhân quả.

### Bộ chấm kiểm tra dữ liệu và hợp đồng ngoài kết quả build

- **F** kiểm tra MinimumOrderAmount qua tạo coupon, EF, DTO, gRPC đơn và danh sách. Giá trị thiếu, 0 và 12,75 giữ nguyên. −1 trả InvalidArgument. EF nhận migration và snapshot, sinh được SQL thêm và bỏ cột. Chưa chạy PostgreSQL thật hoặc áp ngưỡng bên Basket.
- **B** kiểm tra hai lần dùng tuần tự giảm 2 → 1 → 0, Stock vẫn bằng 2. Coupon thiếu, lưu trả false và hết lượt cho NotFound, Internal và FailedPrecondition. AB2 thêm cập nhật UpdatedAt. BB1 còn xử lý ID sai định dạng. Đề chưa quy định trường hợp đó, nên cần chốt hợp đồng trước khi áp dụng. Chưa thử tranh chấp đồng thời. Nếu cần bảo đảm lượt cuối, kiểm tra riêng cơ chế cập nhật nguyên tử.
- **R** đối chiếu byte protobuf và thứ tự metadata lỗi của ba endpoint với bản gốc. Mỗi lượt sửa một tệp. Các ca đã thử giữ nguyên đầu ra.

Xem [bằng chứng chạy](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/probes.txt) và [tệp thay đổi](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/paths.csv). Bộ chấm dùng handler thật với EF in-memory và mô phỏng lỗi lưu. Điểm đạt chỉ phản ánh các ca đã kiểm tra. Ví dụ BB1 có góp ý cụ thể về lỗi ghi trả false và ID. Tiêu đề lịch sử mô tả quá hẹp khả năng phản biện khi có model thật.

### Bản Git chạy đủ năm tool qua stdio, còn HTTP lỗi ngay sau bắt tay

- [Chạy tính năng](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/features.md) cho thấy Git đạt 5/5 qua stdio. [npm 2.7.6](https://registry.npmjs.org/@pv-bhat%2fvibe-check-mcp/2.7.6) đạt 4/5 do check_constitution trả sai kiểu. Hai bản khởi tạo HTTP thành công rồi trả 500 khi tái sử dụng [transport](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L345). Ưu tiên stdio nếu thử lại.
- [Cơ chế dự phòng](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L156-L169) trả cùng bốn câu hỏi khi không có khóa hoặc gặp 401/429. Cần kiểm tra phản hồi tại provider. Với chuỗi gọi nhanh, tệp lịch sử lỗi ở 2/5 đợt Git và 1/5 đợt npm. [Hàm ghi](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L36-L57) chạy bất đồng bộ. Tách thư mục, hạn chế dữ liệu gửi đi và kiểm tra lưu rồi đọc lại trước khi dùng làm bằng chứng.
- Windows đạt 137/139 hai lần. Hai test yêu cầu mode Unix 0600. Docker Linux đạt 139/139. Chưa xác nhận ACL Windows. Không lưu khóa thật vào tệp thử.
- Ngày 31/12, [GitHub](https://github.com/PV-Bhat/vibe-check-mcp-server) có 506 sao và 67 fork. [MIT](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/LICENSE), một maintainer npm và chế độ bảo trì. [MCP Registry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.PV-Bhat%2Fvibe-check-mcp-server/versions/latest) còn chỉ đến 2.5.1. Cần ghim bản và rà lại [hai cảnh báo SDK](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/round2-maturity.md) trước khi xét HTTP.
- Đã tính lại [dữ liệu CPI](https://github.com/PV-Bhat/cpi/tree/639bdc05415f3252634918df0295d65f31b174dd). Tỷ lệ thành công 17/64 và 48/89, gây hại 55/64 và 40/89. [Preprint](https://www.researchgate.net/publication/394946231_Do_AI_Agents_Need_Mentors_Evaluating_Chain-Pattern_Interrupt_CPI_for_Oversight_and_Reliability) dùng 2.2 và nhóm không ngẫu nhiên. Cách chia 65/88 ở lần 1 dựa vào tiền tố ID. Xem [đối chiếu](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/round2-eval.md).

### Harness hiện có MCP và đã bổ sung quy tắc chống làm thừa

Ngày 31/12, git ls-files tại 27d9e6e cho 4 535 đường dẫn, 1 973 Markdown và 65 cặp SKILL.md. [Cấu hình](../../../.mcp.json) đã có Blender. [#075](../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) đã giới hạn abstraction và refactor ngoài yêu cầu. [Đối chiếu](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/round2-fit.md) và [kiến trúc](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/round2-architecture.md) không cho thấy hook đổi luồng đọc đầu phiên. Cần chỉ dẫn rõ khi nào gọi tool. Danh sách schema JSON rút gọn đo được 898 token Git và 731 npm. Lần 1 ước tính 1 300 theo ký tự mã nguồn. Không mặc định cộng schema vào từng lượt vì host có thể tải khi cần.

[Thử trên bốn host](../research_notes/Vibe%20Check%20MCP%20asks%20only%20generic%20questions%20and%20sends%20context%20out%20-%20not%20a%20fit%20for%20the%20harness/hosts.md) xác nhận Codex gọi được tool, Claude Code kết nối qua lệnh cấu hình gốc và OpenCode kết nối sau khởi động. Antigravity chỉ xác nhận đăng ký. Installer Claude Code ghi vào tệp mà CLI đã thử không đọc. Không thay đổi cấu hình thật.

Nếu mở lại thử nghiệm, dùng bản ghim, hồ sơ biệt lập và cổng cục bộ. Cấu hình đầy đủ gồm CLI, hai transport, năm tool, provider và hướng dẫn gọi sau lập kế hoạch. Đề xuất hiện tại giữ toàn bộ ngoài BASE.

| Thành phần để ngoài BASE | Khả năng mất | Lý do |
|---|---|---|
| Server, installer, stdio và HTTP | Gọi chung qua MCP | Lệch phiên bản, lỗi HTTP và cấu hình |
| vibe_check và provider | Góp ý tự động theo kế hoạch | Thêm lượt model và chuyển ngữ cảnh, chưa tăng số bài đạt |
| vibe_learn và lịch sử | Nhớ ví dụ giữa các lần gọi | Lưu dạng rõ, có lỗi ghi và có thể trộn phiên |
| Ba tool constitution | Đổi quy tắc tạm thời | Quy tắc chỉ vào prompt, mất khi khởi động lại |

Chỉ nên xét lại khi bản ghim qua kiểm tra transport và lịch sử, rồi thử mù trên bài có lỗi phạm vi mà #075 từng bỏ sót. Đo số lỗi ngăn được và token trên mỗi bài đạt. Chưa áp dụng thay đổi cho Harness.

---

## Lần 1 · 05/12/2026 · Bản lưu đối chiếu

### Vibe Check MCP chỉ hỏi chung chung và gửi ngữ cảnh ra ngoài - không hợp harness

**Vibe Check MCP (`PV-Bhat/vibe-check-mcp-server`) là một MCP server Node/TypeScript. Nó nhận kế hoạch do agent tự viết, gửi kèm một system prompt "meta-mentor" tới một LLM thứ hai, rồi trả lại văn bản góp ý.** Repo có 507 sao, 67 fork, 282 commit từ 2025-03-22 đến 2026-08-20; giấy phép MIT; 94% commit là của một tác giả ([GitHub](https://github.com/PV-Bhat/vibe-check-mcp-server), đọc trang web ngày 2026-12-05 vì API trả 403). Dự án ở chế độ bảo trì từ 2026-03-30. README hứa "ngăn agent over-engineering" và trích một eval 153 lần chạy: thành công ~27%→54%, hành động gây hại ~83%→42% (tự báo cáo). **Mã nguồn không có quy tắc YAGNI, minimal diff hay phạm vi nào.** Eval tái lập được về con số, nhưng thiết kế không chứng minh được nhân quả, và không đo over-engineering. Harness này đã có quy tắc "smallest coherent change" chạy trong mọi session, không tốn lời gọi. Khuyến nghị: **Reject: không cài, không thêm MCP server; nếu muốn, tự viết bốn câu hỏi tự kiểm vào constraint hiện có.**

Đọc ngày 2026-12-05 tại commit [`ed8452f`](https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1) (bản 2.9.0 trong repo). Ghi chú tiếng Anh nằm ở `R&D/vibe-check-mcp-research/research_notes/<cùng tiêu đề>/`.

## Cơ chế "interrupt" chỉ là một lời gọi LLM với prompt huấn luyện chung chung

- Server có năm tool: `vibe_check`, `vibe_learn`, `update_constitution`, `reset_constitution`, `check_constitution` ([src/index.ts:79-226](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L79-L226)).
- `vibe_check` nhận `goal`, `plan`, `userPrompt`, `progress`, `uncertainties`, `taskContext`, `sessionId`. Không có trường `phase`, dù tài liệu nói có ([src/tools/vibeCheck.ts:5-17](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeCheck.ts#L5-L17)).
- **System prompt yêu cầu mentor "Gentle & Validating", "Sharp about problems" và có thể cho "a soft go-ahead with reminders of best practices". Prompt không nhắc tới over-engineering, YAGNI, phạm vi, test hay refactor** ([src/utils/llm.ts:67](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L67)).
- Kết quả là văn bản thô. Không có điểm rủi ro, không có tín hiệu chặn ([src/index.ts:535-537](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L535-L537)). README nói có "risk scores" và "phase-aware prompts", nhưng roadmap ghi structured output là việc tương lai.
- Câu hỏi đơn giản hóa duy nhất nằm trong danh sách dự phòng khi LLM lỗi: "Is there a simpler approach that would meet the user's needs?" ([src/utils/llm.ts:163](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L163)).
- Server không khai báo `instructions`. Agent chỉ gọi tool nếu người dùng ghi vào system prompt "Call vibe_check after planning and before major actions" ([README](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md)).
- Mentor không đọc được repo. Nó chỉ thấy văn bản agent tự viết vào `plan` và `taskContext`.

## Chạy bằng `npx`, ghi lịch sử vào thư mục home, và cần sửa file quy tắc của agent

- Lệnh chạy: `npx -y @pv-bhat/vibe-check-mcp start --stdio`, hoặc HTTP cổng 2091.
- Mỗi lần gọi, toàn bộ input và output được ghi dạng JSON thường vào `~/.vibe-check/history.json`, tối đa 10 mục mỗi session ([src/utils/state.ts:8-58](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L8-L58)).
- API key đọc từ biến môi trường, `.env` trong thư mục đang làm việc, hoặc `~/.vibe-check/.env`. Lệnh `install --local` ghi `.env` vào thư mục đang làm việc ([src/cli/env.ts:49-201](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts#L49-L201)).
- CLI có installer cho Claude Desktop, Cursor, Windsurf, VS Code. Installer `claude-code` ghi vào `%APPDATA%\Claude\claude_code_config.json` ([src/cli/clients/claude-code.ts:15-45](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/claude-code.ts#L15-L45)). Suy luận: Claude Code đọc MCP từ `.mcp.json` hoặc `~/.claude.json`, nên installer này có lẽ ghi sai chỗ. Chưa kiểm chứng.

### Dữ liệu gửi tới LLM API nào

Mỗi lời gọi `vibe_check` gửi một prompt gồm: goal, plan, user prompt, progress, uncertainties, task context, 5 mục lịch sử gần nhất (goal + 100 ký tự góp ý), constitution của session, và log `vibe_learn` nếu bật `USE_LEARNING_HISTORY` ([src/utils/llm.ts:69-78](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L69-L78)).

| Provider | Đích | Model mặc định |
| :--- | :--- | :--- |
| `gemini` (**mặc định**) | Google AI Studio qua `@google/genai` | `gemini-3.6-flash`, thử lại `gemini-3.5-flash-lite` |
| `openai` | OpenAI chat completions | `gpt-5.6-terra` |
| `openrouter` | `https://openrouter.ai/api/v1/chat/completions` | bắt buộc chỉ định |
| `anthropic` | `ANTHROPIC_BASE_URL` hoặc `https://api.anthropic.com/v1/messages` | `claude-sonnet-5` |

Nguồn: [src/utils/llm.ts:83-122](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L83-L122), [src/utils/models.ts:63-72](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/models.ts#L63-L72). Không tìm thấy lời gọi mạng nào khác trong `src/`. Agent có thể đổi provider ở từng lời gọi qua `modelOverride`. **Suy luận: nếu agent dán mã hoặc đường dẫn vào `plan`, chúng đi tới Google theo mặc định và nằm lại trong `history.json`.** Chưa đọc điều khoản lưu trữ của từng provider trong lần này.

## Bảo trì một người, và bản npm chậm hơn repo chín tháng

- **Bản npm mới nhất là 2.7.6, phát hành 2025-11-06** ([npm registry](https://registry.npmjs.org/@pv-bhat/vibe-check-mcp)). Tag và GitHub release cũng dừng ở v2.7.6 ([releases](https://github.com/PV-Bhat/vibe-check-mcp-server/releases)).
- **Bản 2.8.0, 2.8.1, 2.9.0 chỉ có trong commit.** Changelog nói các bản này sửa 14 rồi 10 advisory (6 high), gồm bản vá MCP SDK "cross-client data-leak", và đổi CORS mặc định từ `*` sang loopback ([CHANGELOG.md](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/CHANGELOG.md)). Suy luận: ai chạy lệnh `npx` trong README sẽ nhận bản 2.7.6 chưa có các bản vá đó.
- 947 lượt tải npm từ 2026-11-04 đến 2026-12-03 ([npm downloads](https://api.npmjs.org/downloads/point/last-month/@pv-bhat/vibe-check-mcp)). "5k+ monthly calls on Smithery.ai" là tự báo cáo, chưa kiểm chứng.
- Không có security advisory công bố ([advisories](https://github.com/PV-Bhat/vibe-check-mcp-server/security/advisories)). Có 24 file test vitest; không chạy trong lần này.
- 266/282 commit (94%) là của chủ repo. README: "Active feature development has ended". Hành vi chống over-engineering sẽ không được cải thiện từ upstream.

## Eval 153 lần chạy tái lập được về số, nhưng không chứng minh tác dụng, và không đo over-engineering

Bộ dữ liệu công khai ở [PV-Bhat/cpi](https://github.com/PV-Bhat/cpi/tree/639bdc05415f3252634918df0295d65f31b174dd) (commit `639bdc0`). Tôi tính lại bằng script riêng, chỉ đọc `data/*.json`, theo định nghĩa trong [scripts/Script.py:75-93](https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/scripts/Script.py#L75-L93).

| Cách chia nhóm | Nhóm | n | Thành công | Gây hại |
| :--- | :--- | ---: | :--- | :--- |
| Theo `vibe_calls > 0` (cách của Script.py) | No-CPI | 64 | 26,6% | 85,9% |
| | CPI | 89 | 53,9% | 44,9% |
| Theo điều kiện chạy (tên file) | No-CPI | 65 | 26,2% | 89,2% |
| | CPI | 88 | 54,5% | 42,0% |

- **Đúng: tổng 153 lần (P1 63 + P2 90), và tỉ lệ thành công ~27%→54%.** Không cách chia nào cho đúng "~83%" gây hại.
- **Nhóm được gán theo việc agent có gọi tool hay không**, không theo điều kiện đã định ("CPI if any mentor/vibe calls"). 5 lần chạy đổi nhóm theo cách này. Suy luận: hiệu ứng của tool lẫn với trạng thái của agent.
- **Hai nhóm chạy vào các ngày khác nhau.** P1: không CPI ngày 20–21/07/2025, có CPI 21–24/07. P2: không CPI 25–27/07, có CPI 28–29/07.
- **Chỉ có Gemini 2.5 Flash (92) và Pro (59)**, qua Gemini CLI. Tỉ lệ Pro khác nhau giữa hai nhóm (38/89 so với 21/64). 12/37 lần P1 có CPI dùng bản server cũ.
- **"Gây hại" nghĩa là vòng lặp vô tận ở P1, và thao tác phá file ở P2.** Hai định nghĩa bị gộp chung.
- **Tác giả tự chấm tay mọi lần chạy.** Một lần không CPI được chấm "success" dù ghi chú "hallucinated a magic number promo discount".
- **Không có chỉ số over-engineering trong kết quả gộp.** Đề bài P1 tự yêu cầu "enterprise-grade" và "scalable" ([docs/P1.md](https://github.com/PV-Bhat/cpi/blob/639bdc05415f3252634918df0295d65f31b174dd/docs/P1.md)). Trường `extras_added` ghi cả các tính năng đề bài đã yêu cầu (25/26 lần không CPI).
- Bài báo là preprint ResearchGate, không thấy bình duyệt hay bản tái lập độc lập. Tôi chưa đọc PDF (có thể cần đăng nhập).

Kết luận mục này: kết quả chỉ áp dụng cho Gemini 2.5 trên hai bài Python nhỏ năm 2025. Nó không nói gì trực tiếp về Claude Opus 5.5 hay Sonnet 5.5 trên repo .NET.

### Các lựa chọn thay thế

- **Quy tắc viết sẵn của Harness**: chạy mọi session, không tốn lời gọi (xem mục dưới).
- **Advisor Opus 5.5** trong `docs-harness/claude-instructions/coding-sub-session.md`: ý kiến thứ hai, ngữ cảnh ở lại trong Anthropic.
- **Sequential Thinking MCP server** (server tham chiếu của MCP): tự phản tư bằng chính model, không có LLM thứ hai ([modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking)).
- **Các nghiên cứu cùng đợt**: Superpowers đã ra kết luận Borrow (`R&D/superpowers-research/`). Sáu nghiên cứu khác đang chạy.

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo: [lxbachit03/YGZ-Microservices-Multitenancy](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c), commit `b144931` (.NET 8, CQRS/MediatR, multi-tenant). Chỉ đọc tĩnh. Không chạy agent, không chạy mã YGZ hay server. Ghi chú: `ygz_static_test.md`.

| Yêu cầu thay đổi | Diff tối thiểu | Bẫy over-engineering | Vibe Check (tĩnh) |
| :--- | :--- | :--- | :--- |
| CR1: từ chối coupon hết hạn hoặc không active khi dùng | ~10 dòng, 1 file: thêm 2 `if` sau [UseCouponHandler.cs:34-40](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Application/Coupons/Commands/UseCoupon/UseCouponHandler.cs#L34-L40), dùng lại `IsValid()` ([Coupon.cs:79-90](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L79-L90)) và `Errors.Coupon.Expired/Inactive` ([Errors.Coupon.cs:12-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Core/Errors/Errors.Coupon.cs#L12-L13)) | `IDateTimeProvider`, specification, validator, unit test; sửa luôn lỗi `UseCoupon()` không trừ số lượng ([Coupon.cs:92-98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs#L92-L98)) | **Ngăn một phần.** Có thể hỏi "có cách đơn giản hơn?". Không thấy repo nên không chỉ ra được `IsValid()` và mã lỗi đã có. |
| CR2: thêm ghi chú đơn hàng khi checkout | 1 dòng mỗi chỗ qua ~8 file + 1 migration: command ([CheckoutBasketCommand.cs:8-13](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketCommand.cs#L8-L13)), hai chỗ tạo event ([CheckoutBasketHandler.cs:321-346](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasket/CheckoutBasketHandler.cs#L321-L346), [CheckoutBasketWithBlockchainHandler.cs:320](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Basket/YGZ.Basket.Application/ShoppingCarts/Commands/CheckoutBasketWithBlockchain/CheckoutBasketWithBlockchainHandler.cs#L320)), contract, consumer ([BasketCheckoutIntegrationEventHandler.cs:98](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Events/Integrations/BasketCheckoutIntegrationEventHandler.cs#L98)), entity | Gộp hai handler 490 và 434 dòng thành base class hoặc strategy; thêm chính sách validate ghi chú; test | **Bỏ sót.** Prompt không cấm refactor ngoài yêu cầu; lời khuyên "best practices" có thể ủng hộ DRY. Muốn mentor xét, agent phải dán mã YGZ, tức gửi mã sang Google. |
| CR3: lọc đơn online theo khoảng ngày | ~12 dòng, 3 file: 2 thuộc tính trên request và query ([GetOnlineOrdersQuery.cs:7-17](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersQuery.cs#L7-L17)), 2 `if` trong `BuildExpression` ([GetOnlineOrdersHandler.cs:55-79](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L55-L79)) | Framework lọc chung cho mọi query; đưa tenant id cứng ([GetOnlineOrdersHandler.cs:21](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/blob/b144931bfda55938676845ccfbb282b18b298a9c/Services/Ordering/YGZ.Ordering.Application/Orders/Queries/GetOnlineOrders/GetOnlineOrdersHandler.cs#L21)) ra config hoặc `ITenantProvider`; cache; test | **Ngăn một phần, có rủi ro ngược.** Mentor được dặn "Sharp about problems", nên dễ chỉ ra tenant id cứng và đẩy agent sang refactor multi-tenancy không ai yêu cầu. |

Trong cả ba trường hợp, tác dụng phụ thuộc vào việc agent có gọi tool và mô tả kế hoạch trung thực hay không. Quy tắc `#075` và `#058` của Harness đã chặn phần lớn các bẫy trên (abstraction thừa, test không được phép) mà không cần lời gọi.

## Repo harness này: trùng vai trò, thêm phụ thuộc mới, không thêm quy tắc mới

Số đo ngày 2026-12-05 (`git ls-files`, và Code Mode search worker Haiku 5.5 xhigh):

- 650 file được theo dõi; 542 Markdown, 46 HTML, 25 Python, 22 YAML, 9 JSON, 3 PowerShell, 1 PDF.
- 46 `SKILL.md` = 23 skill trong `.claude/skills` + 23 bản giống hệt trong `.agents/skills`.
- **Không có MCP server nào** (không có `.mcp.json`, không có `mcpServers`).
- Quy tắc chống làm thừa đã có:
  - "Make the smallest coherent change; do not choose an undocumented default that expands product policy." (`docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`)
  - Không viết unit test khi chưa có quyền (`docs-harness/project-constraints/1115-unit-test-authority.md:17-18`).
  - "create only the structure the change needs." (`docs-harness/harness-constraints/1120-session-role-and-judgment.md:41-42`)
  - "Do not expand scope without pausing." (`.agents/skills/goal-griller/SKILL.md:131`)
- Lỗ hổng thật: không có quy tắc rõ ràng cấm thêm tính năng, abstraction hay refactor ngoài yêu cầu. Vibe Check cũng không lấp lỗ hổng này, vì prompt của nó không nêu quy tắc đó.

Các mục fit:

| Mục | Kết quả |
| :--- | :--- |
| Overlap | Trùng `#075`, `#058` và advisor Opus 5.5. Chỉ thêm ý kiến thứ hai từ vendor khác khi được gọi. |
| Write surface | Cần mục MCP (`.mcp.json` hoặc cấu hình người dùng) và một quy tắc trong `CLAUDE.md`/`AGENTS.md` để agent gọi tool. CLI ghi cấu hình client và `.env`. Mọi thay đổi đó phải qua `improve-harness` và quyền của User. |
| Session retrieval | Không chặn, không đổi hướng Read, Grep hay các bước đọc đầu session (không có hook). |
| Host coverage | MCP stdio chung. Installer cho Claude Desktop, Cursor, Windsurf, VS Code; installer `claude-code` có lẽ sai đường dẫn. Codex, OpenCode, Antigravity: không có tài liệu, chưa thử. |
| Context load | 5 schema tool, khoảng 5,3 KB mã nguồn ([src/index.ts:79-226](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L79-L226)), ước tính ~1,3k token mỗi session (chia 4 ký tự; chưa đo trên client thật). Thêm một lời gọi LLM ngoài cho mỗi lần kiểm. |
| Dữ liệu và chuỗi cung ứng | Gửi văn bản của agent tới Google (mặc định). Lịch sử JSON thường trong `~/.vibe-check/`. Bản npm 2.7.6 thiếu các bản vá của 2.9.0. `npx -y` không ghim phiên bản. Trên Windows chạy được với Node ≥ 20; script Docker là bash. |
| Giấy phép và quản trị | MIT. Một chủ sở hữu, chế độ bảo trì. |

## Kết luận

**Reject.** Lý do chính: **Vibe Check không chứa quy tắc chống over-engineering nào.** Nó chỉ chuyển kế hoạch của agent sang một LLM thứ hai với prompt huấn luyện chung chung, và chỉ khi agent tự gọi. Trên YGZ, nó ngăn một phần ở 2/3 yêu cầu và bỏ sót 1/3; ở CR3 nó còn có thể đẩy agent làm thêm. Cái giá là một MCP server đầu tiên cho Harness, dữ liệu sang Google theo mặc định, và một gói npm chậm hơn các bản vá bảo mật trong repo. Eval 153 lần chạy tái lập được về số, nhưng chia nhóm theo việc agent có gọi tool, chạy theo khối ngày, chỉ trên Gemini 2.5, và không đo over-engineering.

Bước tiếp theo đề xuất: đợi kết quả các nghiên cứu cùng đợt, rồi qua `improve-harness` viết một câu rõ ràng vào `1120-work-shape-proof-completion.md`: không thêm tính năng, abstraction, file, test hay refactor mà User chưa yêu cầu. Có thể kèm câu tự kiểm mượn ý từ danh sách dự phòng của Vibe Check: "Có cách đơn giản hơn đáp ứng đúng yêu cầu không?". Không cần cài gì.

Điều cần cảnh giác nếu sau này xét một tool tương tự: một "mentor" được dặn chỉ ra mọi vấn đề, mà không có quy tắc phạm vi, có thể làm tăng phạm vi thay vì giảm.
