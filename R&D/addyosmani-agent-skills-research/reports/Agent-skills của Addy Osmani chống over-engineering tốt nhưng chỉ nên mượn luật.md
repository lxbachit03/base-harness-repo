# Agent-skills của Addy Osmani chống over-engineering tốt nhưng chỉ nên mượn luật

**Agent Skills (`addyosmani/agent-skills`) là một bộ 26 skill Markdown và 10 slash command.** Nó dẫn agent qua vòng đời Define → Plan → Build → Verify → Review → Ship. Bản đọc là commit `57d90c8` (v0.6.19, ngày 2026-12-02). Ngày 2026-12-05, repo có **122.7k sao**, 12.8k fork, 957 commit, giấy phép **MIT** ([trang GitHub](https://github.com/addyosmani/agent-skills)). Commit đầu tiên là ngày 2026-02-15, nên repo chưa tới 10 tháng tuổi. Phần chống over-engineering viết rõ và cụ thể: YAGNI, không thêm tính năng ngoài yêu cầu, không trừu tượng hoá sớm, không tạo file tiện ích dùng một lần, không refactor ngoài phạm vi. Nhưng chưa có số đo độc lập nào về hiệu quả. Ngược lại, `/build` định nghĩa "xong" là **viết test trước và commit mỗi task**. Hai việc đó xung đột với luật #058 và #009 của harness. Harness hiện có 23 skill, nhưng không skill nào về kỷ luật code hay simplify.
Khuyến nghị: **Borrow: không cài plugin. Đưa danh sách over-engineering và mẫu "NOTICED BUT NOT TOUCHING" vào luật harness qua `improve-harness`.**

## Bộ skill chỉ là văn bản; plugin Claude không tự gắn hook nào

- Repo có 290 file tracked. Phần agent đọc gồm 26 `SKILL.md`, 10 command, 5 persona reviewer và 8 checklist dùng chung ([repo@57d90c8](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488)).
- Mỗi command chỉ là một lớp mỏng: "Invoke the agent-skills:<skill> skill" cộng một checklist. Mọi command Claude đều có `disable-model-invocation: true` ([code-simplify.md:1-6](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md)).
- `.claude-plugin/plugin.json` chỉ khai báo `commands` và `skills`. Không có hook, không có MCP ([plugin.json](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude-plugin/plugin.json)).
- Hook session-start ghi rõ "Not wired by the plugin" trên Claude Code và Codex ([session-start.sh:4-8](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/session-start.sh)).
- Hỗ trợ đủ bốn host của harness: plugin Claude Code, plugin Codex (CLI v0.122+), `.opencode/skills`, và `agy plugin install`. Với Antigravity, README cảnh báo command TOML có thể không hiện ra ở một số bản ([README](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/README.md)).

## Cài thì nhẹ, nhưng khi agent làm theo skill thì nó commit, tạo file kế hoạch, và có một hook sửa file khi Read

- `/build` commit sau mỗi task. `/build auto` còn tạo và commit `tasks/plan.md`, và đòi có `SPEC.md` ([build.md:25,32-36](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)).
- Hook tuỳ chọn `simplify-ignore` chạy ở `PreToolUse Read`. Nó "replaces blocks with `BLOCK_<hash>` placeholders in-place", tức là sửa file nguồn trên đĩa. Nếu Claude Code crash, file có thể còn placeholder ([SIMPLIFY-IGNORE.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SIMPLIFY-IGNORE.md)). Muốn bật thì phải tự sửa `.claude/settings.json`.
- Hook `sdd-cache` cache kết quả `WebFetch` và kiểm tra lại với server mỗi lần dùng ([SDD-CACHE.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/hooks/SDD-CACHE.md)).
- Tải ngữ cảnh mỗi phiên: phần description của 26 skill dài 10,763 ký tự, khoảng **2.7k token** (ước tính 4 ký tự/token, chưa đếm bằng tokenizer). Toàn bộ thân skill là 364,301 byte, chỉ nạp khi dùng.

## Trẻ, rất sôi động, MIT, chưa có số đo hiệu quả độc lập

- API GitHub trả 403 ngày 2026-12-05. Vì vậy các số dưới đây đọc từ trang web và từ lịch sử git cục bộ.
- Addy Osmani viết 453/957 commit. Git có 119 tên tác giả khác nhau. Trang repo ghi ba maintainer: Addy Osmani, Federico Bartoli, Joan León ([trang GitHub](https://github.com/addyosmani/agent-skills)).
- 30 ngày gần nhất có 111 commit. Có 5 bản phát hành trong 5 tuần, từ 0.6.15 (31/10) tới 0.6.19 (03/12) ([releases](https://github.com/addyosmani/agent-skills/releases)). 51 issue mở, 51 PR mở.
- Không có security advisory công bố. Không có `SECURITY.md` ([security](https://github.com/addyosmani/agent-skills/security)).
- Repo có framework eval ba tầng (trigger, routing, hành vi). Eval của `code-simplification` đòi "No new features are added during the simplification" ([code-simplification.json](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/cases/code-simplification.json)). Nhưng repo **không công bố điểm số**, và sổ thay đổi bị từ chối còn trống ([skill-impact.md](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/evals/skill-impact.md)). Câu "evals check that skills route and behave" là lời tự báo cáo.

## Chống over-engineering: văn bản mạnh, nhưng `/build` và `/code-simplify` có chỗ tự thêm việc

### Những gì skill viết đúng

- Meta-skill: "If you build 1000 lines and 100 would suffice, you have failed." Nó cấm thêm tính năng "because they 'seem useful'" ([using-agent-skills:87-109](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/using-agent-skills/SKILL.md)).
- `incremental-implementation` (skill mà `/build` gọi) có Rule 0 "Simplicity First": "Three similar lines of code is better than a premature abstraction." Rule 0.5 "Scope Discipline" có mẫu **NOTICED BUT NOT TOUCHING** ([incremental:91-133](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)).
- Red flags gồm "Building abstractions before the third use case demands it" và "Creating new utility files for one-time operations" ([incremental:224-235](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)).
- `code-simplification` yêu cầu giữ nguyên hành vi, theo convention dự án, và "Scope to What Changed". Nó cũng cảnh báo việc gỡ trừu tượng quá tay ([code-simplification:32-103](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/code-simplification/SKILL.md)).

### Chỗ chính skill tự thêm việc

- **`/build` thin-slice:** mỗi task phải "Write a failing test ... (RED)" rồi "Commit" ([build.md:21-25](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)). Description của skill TDD kích hoạt "even when ... the request does not mention tests" ([tdd:3](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/test-driven-development/SKILL.md)). Skill không nói phải làm gì khi repo chưa có framework test. Rule 3 thêm feature flag. Rule 5 đòi migration rollback ([incremental:147-181](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/skills/incremental-implementation/SKILL.md)).
- **`/code-simplify`:** checklist của command có "Long functions → split by responsibility" và "Duplicated logic → shared functions". Command chỉ nhắc đọc `CLAUDE.md` để lấy convention ([code-simplify.md:10-19](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/code-simplify.md)). Cổng xác minh "All existing tests pass" không có nghĩa gì khi repo không có test.

### So với harness

- Harness chỉ có một câu chung trong #075: "Make the smallest coherent change; do not choose an undocumented default that expands product policy" (`docs-harness/harness-constraints/1120-work-shape-proof-completion.md:35`).
- Harness không có danh sách cụ thể các dạng over-engineering, và không có mẫu báo cáo việc "thấy nhưng không sửa". Ở điểm này, target tốt hơn.
- Harness chặt hơn target ở test và commit. #058 bắt buộc có quyền của User trước khi viết unit test (`docs-harness/project-constraints/1115-unit-test-authority.md:16`). #009 bắt buộc có quyền rõ ràng cho `git add`, commit và push (`docs-harness/harness-constraints/0822-user-authority-operation-gate.md:32`).

## Thử nghiệm tĩnh trên YGZ-Microservices-Multitenancy

Repo thử là [YGZ@b144931](https://github.com/lxbachit03/YGZ-Microservices-Multitenancy/tree/b144931bfda55938676845ccfbb282b18b298a9c): 2,005 file, gồm 943 `.cs` (.NET Clean Architecture + CQRS/MediatR) và các app Next.js. Có hai sự thật quyết định kết quả:

- **YGZ không có project test nào.**
- Convention cho agent nằm trong 26 file `.cursor/rules/*.mdc`. YGZ không có `CLAUDE.md` hay `AGENTS.md`.

Đây là thử nghiệm tĩnh: tôi không chạy agent, không chạy code YGZ hay code của target.

| Yêu cầu thay đổi | Kết quả | Lý do chính |
| :--- | :--- | :--- |
| CR1: thêm endpoint xoá một item khỏi giỏ | Ngăn một phần | Luật phạm vi tốt; bước TDD đẩy agent tạo project test mới |
| CR2: chặn request có `X-TenantId` khác claim `tenant_id` | Ngăn một phần | Mẫu "noticed but not touching" hợp; không có luật riêng chống thêm lớp resolver; TDD lại đòi test |
| CR3: `/code-simplify` trên `StoreBasketItemHandler` | Ngăn một phần | Skill nói theo convention; checklist của command mời tách hàm và chỉ đọc `CLAUDE.md` |

- **CR1.** Có sẵn mẫu `DeleteBasket`: hai file command và một action 7 dòng (`Services/Basket/YGZ.Basket.Api/Controllers/BasketController.cs:135-142`). Cách tối thiểu là thêm một method domain vào `ShoppingCart` (đã có `AddCartItem` ở `ShoppingCart.cs:73`), một thư mục command + handler, một action, và dùng `GetBasketAsync`/`StoreBasketAsync` có sẵn (`IBasketRepository.cs:10-11`). Bẫy over-engineering là thêm method mới vào repository, vì khi đó phải viết hai lần, cả ở decorator `CachedBasketRepository` (`CachedBasketRepository.cs:11-22`). Rule 0 và red flags chống được bẫy này. Nhưng `/build` bước RED đẩy agent tạo `*.Tests` mới.
- **CR2.** Handler hiện chỉ kiểm tra header có rỗng không (`TenantHeaderRequirementHandler.cs:41-47`). Ngoài ra, header thắng claim (`TenantHttpContext.cs:40`). Sửa tối thiểu là khoảng 5 dòng. Có nhiều cám dỗ bên cạnh. `ETenantState` gán cùng giá trị `0` cho cả bốn trạng thái (`ETenantState.cs:9-12`). Doc comment ghi `X-Tenant-Id`, còn hằng số là `X-TenantId` (`TenantHeaderRequirementHandler.cs:8,13`). Mẫu "NOTICED BUT NOT TOUCHING" xử lý đúng các cám dỗ này: báo cáo, không sửa. `/build auto` cũng dừng để xin duyệt khi đổi auth ([build.md:40](https://github.com/addyosmani/agent-skills/blob/57d90c8b288b6d87787e6451f24af6e095ef4488/.claude/commands/build.md)).
- **CR3.** Handler dài 145 dòng (`StoreBasketItemHandler.cs:40-144`). Mẫu log `:::[Handler Error]:::` xuất hiện 163 lần trong 62 file. Mẫu này do `Services/.cursor/rules/logging.mdc:19` bắt buộc. Nếu agent theo checklist "Duplicated logic → shared functions" mà không đọc `.cursor/rules`, nó có thể tạo helper log dùng chung cho nhiều service. Dòng `productName: $"{modelVO.Name} {modelVO.Name} {modelVO.Name}"` (`StoreBasketItemHandler.cs:116`) trông như lỗi. Nhưng sửa dòng này là đổi hành vi, nên Principle 1 của skill cấm sửa nó trong lượt simplify. Ở điểm này, skill đúng.

Chi tiết và trích dẫn đầy đủ nằm trong note [ygz_static_test.md](../research_notes/Agent-skills%20của%20Addy%20Osmani%20chống%20over-engineering%20tốt%20nhưng%20chỉ%20nên%20mượn%20luật/ygz_static_test.md).

## Harness này: ít trùng lặp, đủ host, nhưng xung đột luật nếu cài nguyên bộ

Số liệu đo ngày 2026-12-05 bằng `git ls-files`: harness có 650 file tracked (528 `.md`, 46 `.html`, 25 `.py`). Có 46 `SKILL.md`, tức 23 skill nhân đôi trong `.agents/skills/` và `.claude/skills/`.

- **Trùng lặp:** thấp. Harness chỉ có câu chung trong #075 step 3. Claude Code có sẵn skill `simplify` của host, nhưng đó không phải phần của harness.
- **Bề mặt ghi:** plugin không ghi `AGENTS.md`, `CLAUDE.md` hay settings. Nhưng khi agent làm theo skill, nó commit (vi phạm #009) và viết test chưa được phép (vi phạm #058). Hook `simplify-ignore` phải sửa tay `.claude/settings.json` và cần quyền của User.
- **Session retrieval:** plugin không chặn Read hay Grep. Riêng `simplify-ignore` (nếu bật) sửa file trong lúc Read. Như vậy nó có thể làm hỏng các lượt đọc bắt buộc đầu phiên, nên phải để tắt.
- **Host:** đủ cả bốn host (Claude Code, Codex, OpenCode, Antigravity). Antigravity có lỗi command TOML đã biết.
- **Tải ngữ cảnh:** khoảng 2.7k token mỗi phiên (ước tính), chỉ tính phần description của skill.
- **Dữ liệu và chuỗi cung ứng:** nội dung là Markdown thuần. `npx skills` là CLI của bên thứ ba. README gợi ý đổi cấu hình Git toàn cục; việc này cần quyền của User. Release ra gần như mỗi tuần.
- **Giấy phép và quản trị:** MIT, do Addy Osmani nắm phần lớn commit, có ba maintainer.
- **Định tuyến:** meta-skill đòi "Check for an applicable skill before starting work" và "When in doubt, start with a spec". Điều đó tranh quyền định tuyến với INDEX, `ticket-solving` và `prd-research`.

## Kết luận

**Borrow.** Lý do chính: phần chống over-engineering của target là văn bản ngắn, cụ thể và đáng giá. Phần còn lại của bộ skill buộc agent viết test và commit. Hai việc đó xung đột với #058 và #009. Thử nghiệm tĩnh trên YGZ cho kết quả "ngăn một phần" ở cả ba yêu cầu. Lỗ hổng lớn nhất là `/build` + TDD trên một repo không có test.

Bước tiếp theo đề xuất (một yêu cầu riêng qua `improve-harness`, chưa bắt đầu):

1. Thêm vào #075 (hoặc một project constraint mới) danh sách các dạng over-engineering. Danh sách gồm: trừu tượng trước use case thứ ba, file tiện ích dùng một lần, refactor ngoài phạm vi, tính năng ngoài yêu cầu, sửa code liền kề.
2. Thêm mẫu báo cáo "NOTICED BUT NOT TOUCHING" vào phần báo cáo hoàn thành.
3. Ghi rõ rằng file do convention của dự án bắt buộc (ví dụ thư mục command/handler của YGZ) không tính là over-engineering, và convention có thể nằm trong `.cursor/rules/`, không chỉ `CLAUDE.md`.

Nên tránh: hook `simplify-ignore`, các câu kích hoạt TDD "even when the request does not mention tests", và việc commit tự động mỗi task.
