# Dùng `find` trên Calculator giảm 92,4% số token đầu ra của Agent Desktop

**30/12/2026 · Codex `gpt-6.3-astra` · điều phối `medium`, các phiên nghiên cứu và lượt Codex đo riêng `max` theo nhật ký host.** Trên Windows, một phép tính trên Calculator với [Agent Desktop 1.4.1](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1) (`e00ed7a`) trả về trung vị **19.325 token JSON** khi đọc lại cây sau mỗi lần bấm. Khi biết tên nút và dùng `find`, trung vị còn **1.464 token**. Cả hai cách đều cho kết quả đúng trong 9/9 lượt. **Khuyến nghị thử nghiệm (Pilot).** Thử 1.4.1 riêng, giữ [bản 1.3.1 của BASE](../../../.agents/skills/desktop-control/setup/README.md) đến khi xác minh được tiêu điểm cửa sổ mà không tăng quyền.

## Đọc cây giao diện chiếm 96,6% số token đầu ra trong nhóm dùng `snapshot`

[Thử nghiệm](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/trial.md) lặp ba phép tính `7 + 5`, `9 × 4` và `8 − 3` ba lần cho mỗi cách. Nhóm đầu chạy `snapshot --window-id <id> -i --compact` lúc bắt đầu và sau mỗi lần bấm. Nhóm sau dùng [`find --name`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/commands/observation.mdx#find) trong cùng cửa sổ, đối chiếu chính xác tên từng nút tại máy rồi đọc kết quả qua `Display is`. Mỗi lượt bấm `C`, số, phép toán, số, dấu bằng và kiểm tra kết quả hiển thị.

[Phép đo](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/token-cost-vs-claude-tools.md) và [số liệu từng lượt](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/measurements.csv) dùng [`tiktoken` 0.14.0](https://pypi.org/project/tiktoken/0.14.0/) với `o200k_base` trên văn bản trả về. **Các dòng có phạm vi khác nhau, không cộng lại.** Phép đo chỉ xét việc dùng công cụ.

| Dữ liệu trả về trên 1.4.1 | Token | Phạm vi |
| --- | ---: | --- |
| 54 snapshot | 167.625 | Tổng 9 lượt, trung bình 3.104 mỗi lần |
| 45 phản hồi `click` | 5.940 | Tổng 9 lượt, trung bình 132 mỗi lần |
| 6 snapshot và 5 lần bấm | **19.325** | Trung vị một phép tính, từ 17.980 đến 20.574 |
| 6 lần `find` và 5 lần bấm | **1.464** | Trung vị một phép tính, từ 1.424 đến 2.320 |
| Bản ghi rút gọn từ nhóm `find` | 135 | Trung vị, từ 129 đến 145. Đã lọc JSON tại máy |
| Hai hướng dẫn `desktop` và `platform` | 8.328 | JSON đọc một lần khi dùng trên Codex, tăng 68,0% so với 4.958 token ở 1.3.1 |
| Danh sách 75 công cụ MCP | 9.477 | Toàn bộ phản hồi `tools/list` trên đường truyền |

**Mức giảm 92,4%** so sánh hai trung vị JSON thô. Bản ghi 135 token giữ tên nút, `ref`, cờ cắt ngắn, trạng thái gửi, khả năng thử lại, cửa sổ và kết quả. Khi chưa biết tên nút, nên đọc cây trước. Nếu nhãn bị lọc mất, [bỏ `-i`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/snapshots-and-refs.mdx) để kiểm tra. [`ok: true`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/json-output.mdx) chưa đủ để kết luận thao tác thành công.

Nhóm `snapshot` chạy trước nhóm `find`, lịch sử tích lũy dần. Thời gian trung vị lần lượt là 5,089 và 4,959 giây, chưa gồm đếm token. Chưa thể kết luận cách nào nhanh hơn hay suy rộng mức giảm sang ứng dụng khác.

[CLI](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/README.md) không tự chạy mô hình. Host quyết định phần nào được đưa vào ngữ cảnh. [MCP](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/mcp/call.rs) thường trả cùng JSON ở hai dạng. [Antigravity](https://antigravity.google/docs/mcp.md) mặc định nạp định nghĩa khi cần. Do đó 9.477 token chưa phải chi phí cố định mỗi phiên.

**Một lượt Codex độc lập** tính `7 + 5` bằng 1.4.1, từ kiểm tra CLI và đọc hướng dẫn đến xác minh và trả lời. Host ghi 175.596 token đầu vào, gồm 169.433 token đọc từ bộ nhớ đệm và 6.163 token chưa lưu đệm, cùng 964 token đầu ra. Tổng **176.560** tính cả ngữ cảnh được đọc lại qua nhiều lần gọi mô hình. Không thể quy toàn bộ số này cho Agent Desktop.

## Bản mới thay đổi bước kiểm tra tiêu điểm mà BASE đang dùng

Ngày 30/12, [BASE](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/alternatives-and-fit.md) tại `37548a1` có 4.485 tệp Git theo dõi, gồm 130 tệp `SKILL.md` ở hai cây. [Quy trình hiện hành](../../../docs-harness/DESKTOP-CONTROL.md) dùng CLI trên Codex và terminal Claude Code có Code Mode. Antigravity giữ MCP `--headed` [theo quyết định của người dùng](../../../harness-improvements/1207-desktop-control-routing.md). OpenCode chưa có quy trình riêng. [So sánh Calculator trước đây](../../../benchmarks/agent-desktop-vs-codex-computer-use/README.md) thiếu số đo token của cả hai công cụ.

[Bản 1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/crates/core/src/commands/focus_window.rs) cho phép gọi `focus-window` ở chế độ headless. [Bản 1.4.1](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/focus_window.rs) đòi quyền đổi tiêu điểm ngay khi gọi `focus-window`, kể cả khi cửa sổ đã ở trước. Đề xuất chỉ đọc `id` và [`is_focused`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/system/window_info.rs) qua `list-windows --app <tên>` khi cần xác minh. Dừng nếu bị từ chối.

[Bản thử cài riêng](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/trial.md) chạy được CLI, MCP qua stdio và các lệnh khởi tạo, đọc phiên bản của thư viện C. Đã chép năm skill vào cả hai cây của bản sao BASE. Chưa thử trực tiếp trên Claude Code, Antigravity hoặc OpenCode ở lần đo này. [Trình cài](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/lib/windows-bin.js) có thể sửa tệp gọi lệnh npm ở thư mục cha. CLI không đặt hook chặn bước đọc đầu phiên. Dùng [thư mục trạng thái riêng](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/configuration.mdx) để bảo vệ dữ liệu giao diện. [Khóa thao tác Windows](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/interaction_lease/directory.rs) vẫn nằm trong `ProgramData`.

[Vercel Labs](https://api.github.com/repos/vercel-labs/agent-desktop) mở dự án ngày 19/02/2026 UTC, có 29.760 sao ngày 30/12. [Giấy phép](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/LICENSE) là Apache-2.0. [Hai tài khoản](https://registry.npmjs.org/agent-desktop) duy trì gói npm. [Kiểm tra nguồn phát hành](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/maturity-license-risk.md) xác nhận chứng thực npm và GitHub. Các tệp EXE và DLL Windows chưa có chữ ký Authenticode nhúng. Nếu [Windows chặn](https://github.com/vercel-labs/agent-desktop/issues/691), giữ nguyên chính sách máy. Chờ bản vá trước khi thử trên Linux do [phụ thuộc D-Bus](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/linux/Cargo.toml#L15) khớp [cảnh báo RustSec](https://rustsec.org/advisories/RUSTSEC-2026-0740.html).

## Chỉ đề xuất nâng cấp sau khi kiểm chứng kết quả và chi phí

Giữ nguyên [gói gốc](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/product-architecture.md). [Hướng dẫn nhúng](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/skills.mdx) có sẵn nên chưa cần bản sao tự kích hoạt. Chưa thêm MCP vào các host khác vì quy trình hiện tại đã dùng CLI hoặc chưa được kiểm chứng. [Thư viện C](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/ffi/index.mdx) dành cho gọi trong tiến trình và [máy ảo cục bộ](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/sandboxes/index.mdx) cần macOS. Hai tính năng này không phục vụ nhiệm vụ Windows vừa đo.

**Đề xuất thử trong một tuần.** Luân phiên hai cách đọc trên cùng ứng dụng, 10 cặp mỗi phép tính [theo quy trình BASE](../../../benchmarks/agent-desktop-vs-codex-computer-use/README.md). Kiểm tra thêm khi cửa sổ đích ở trước và khi bị che. Chỉ đề nghị đổi bản ghim qua `improve-harness` nếu mọi kết quả đều đúng, không nhầm cửa sổ, không tự tăng quyền và trung vị token đầu ra giảm trên từng bài.

---

<details>
<summary>Lưu trữ nghiên cứu và thử nghiệm Claude Code ngày 06/12/2026</summary>

Phần dưới giữ kết luận của nghiên cứu cũ. Cấu hình BASE, ước lượng theo ký tự và nhận định về Antigravity ở đây không đại diện cho lần đo ngày 30/12. Tên tệp cũ được giữ để các liên kết trong BASE tiếp tục hoạt động.

### agent-desktop điều khiển app Windows tốt ở chế độ headless, nhưng Harness nên mượn pattern chứ không cài

**agent-desktop (`vercel-labs/agent-desktop`) là một CLI viết bằng Rust. Nó đọc app desktop qua cây accessibility của hệ điều hành (UI Automation trên Windows) và thao tác theo ref, không theo toạ độ pixel.** Bản đọc là npm `agent-desktop@1.4.0` = tag `v1.4.0` = commit `43d839c` (2026-11-30); HEAD `0cb38a8` (2026-12-04) đi trước 47 commit. Ngày 2026-12-06, repo có 28.279 sao, 52 release, license Apache-2.0, và 62.077 lượt tải npm trong tuần 2026-11-29..12-05 ([GitHub API](https://api.github.com/repos/vercel-labs/agent-desktop), [npm downloads](https://api.npmjs.org/downloads/point/last-week/agent-desktop)). Nghiên cứu này chỉ đọc nguồn: không cài, không chạy code của target, không sửa cấu hình MCP.

Khuyến nghị: **Borrow: không cài vào Harness; mượn ba pattern (refusal là điểm dừng, disposition delivery/retry, quan sát bằng text trước ảnh) vào hướng dẫn dùng tool khi User yêu cầu qua `improve-harness`. Riêng entry MCP `--headed` toàn cục của Antigravity trên máy này, User nên tự quyết gỡ hoặc chuyển về headless.**

Ghi chú tiếng Anh nằm ở [research_notes/](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/). Quy ước token: **token ≈ ký tự / 4**, là quy tắc ước lượng, không phải đếm bằng tokenizer. Mỗi số mang một nhãn: **[measured]** có người chạy và đếm; **[counted]** đếm ký tự từ nguồn hoặc docs rồi chia 4; **[estimate]** nghiên cứu này tự suy ra; **[docs]** số Anthropic công bố; **[self-reported]** vendor tự nói.

## Vòng lặp observe → act → verify dựa trên ref theo snapshot và envelope JSON

- `snapshot` trả ref dạng `@<snapshot_id>:eN`. Ref trần `@eN` bị từ chối. Một hành động (`click`, `set-value`, `toggle`…) nhận ref; `snapshot`, `get` hoặc `wait` kiểm lại kết quả ([json-output.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/json-output.mdx)).
- Mọi lệnh in một envelope JSON (contract 2.7): `version`, `ok`, `command`, `data` hoặc `error`. Hành động theo ref có thêm `disposition.delivery` và `disposition.retry` (`safe`/`unsafe`). Trường này cho agent biết thử lại có thể làm hành động chạy hai lần hay không.
- Một binary phục vụ ba tầng: CLI, MCP qua stdio (`agent-desktop mcp`), và thư viện C FFI. MCP biến mỗi lệnh lá thành một tool `desktop_<path>`: **75 tool**, đếm từ [src/cli/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/cli/mod.rs) và [src/mcp/catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/catalog.rs) (61 lệnh cấp đầu, 5 nhóm có 19 lệnh lá; giống nhau ở v1.3.1, v1.4.0 và HEAD).
- Cờ toàn cục (`--headed`, `--session`, `--trace`…) cố định theo tiến trình MCP. Tool call không đổi được chúng ([src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs), [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)). Kết quả tool chứa envelope hai lần: một khối text và `structuredContent` ([src/mcp/call.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/call.rs)).
- Skill đi kèm binary, in bằng `skills get desktop|platform|windows|…`; tên `agent-desktop-windows` cũng là alias hợp lệ ([skills.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/crates/core/src/commands/skills.rs)).

## Trên Windows, headless là mặc định và ranh giới headed đổi theo từng bản

- Yêu cầu: Windows 10 1809+ hoặc Server 2019+, x64/ARM64, chạy trong desktop tương tác của user đang đăng nhập. Không hỗ trợ Session 0, Server Core, secure desktop, desktop bị khoá, phiên của user khác ([windows.mdx v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)).
- UIPI: tiến trình Medium đọc được app Administrator nhưng input bị chặn (`PERM_DENIED`, `E_ACCESSDENIED`). Phiên elevated cần `AGENT_DESKTOP_HOME` riêng.
- Headless không bao giờ lấy foreground của user. Lệnh cần input thật trả `POLICY_DENIED` nếu thiếu `--headed`. v1.4.0 chuyển thêm `focus-window`, `clipboard-set`, `clipboard-clear`, `press` không scope, `expand` trên combo box/menu, và `restore` cửa sổ đang minimize sang nhóm cần headed. Ở [v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/apps/docs/content/docs/platforms/windows.mdx), các lệnh này còn chạy headless.
- HEAD còn đổi tiếp: PR [#804](https://github.com/vercel-labs/agent-desktop/pull/804) cho `type` headless ghi vào ô Edit/RichEdit gốc; PR [#786](https://github.com/vercel-labs/agent-desktop/pull/786) thêm chẩn đoán khi không liệt kê được cửa sổ (window station, desktop, session). Cả hai chưa có trong release ngày 2026-12-06.
- Binary chưa ký số. Smart App Control trên Windows 11 cài sạch chặn nó; issue [#691](https://github.com/vercel-labs/agent-desktop/issues/691) (mở từ 2026-11-15) ghi nhận đúng việc này.
- Bản thân trang docs Windows ghi rằng hành vi Windows "was not run for these docs".

## Gói npm kèm sẵn binary, và postinstall ghi ra ngoài thư mục package

- `agent-desktop@1.4.0` có 26 file, 32.805.038 byte, kèm sẵn `agent-desktop-win32-x64.exe` (4.177.920 B) và bản ARM64, mỗi file có `.sha256` ([unpkg](https://unpkg.com/agent-desktop@1.4.0/?meta)). npm hiển thị attestation.
- `postinstall.js` kiểm hash binary đi kèm. Khớp thì nó link bin và in lời mời `npx skills add …`. Không khớp thì nó dùng curl tải tarball và `checksums.txt` từ GitHub releases ([postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js)).
- Trên Windows, `lib/windows-bin.js` đi qua mọi thư mục cha và viết lại shim `agent-desktop.cmd`/`.ps1` để gọi thẳng exe ([windows-bin.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/lib/windows-bin.js)).
- Binary không có HTTP client nào trong [Cargo.lock](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/Cargo.lock). Đường ra mạng duy nhất ngoài postinstall là skill tuỳ chọn `jev-desktop`: mỗi lượt nó gửi role, tên, giá trị (tối đa 60 ký tự), state và tiêu đề cửa sổ tới `api.typesafe.ai` ([jev-desktop SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/jev-desktop/SKILL.md)).

## Dự án phổ biến, phát hành nhanh, nhưng một người viết phần lớn code

- Tạo 2026-02-19; v1.0.0 ngày 2026-10-27; sáu release từ 2026-10-30 đến 2026-12-01 ([releases](https://github.com/vercel-labs/agent-desktop/releases)).
- 420 commit ở HEAD; lahfir viết 308 (~73%), ctate 22, còn lại phần lớn là bot ([contributors API](https://api.github.com/repos/vercel-labs/agent-desktop/contributors)).
- 161 issue (27 mở), 620 PR, 0 security advisory công khai.
- CI có job `test-windows` trên `windows-latest` và `windows-11-arm`, workflow probe Windows riêng, và workflow supply-chain: action pin theo SHA, kiểm dependency Cargo, quét secret, `zizmor` ([.github/workflows](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/.github/workflows)). Release có Sigstore build provenance ([release.yml](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/.github/workflows/release.yml)).
- PR mở đáng theo dõi: [#587](https://github.com/vercel-labs/agent-desktop/pull/587) MCP chỉ đọc, [#746](https://github.com/vercel-labs/agent-desktop/pull/746) MCP gọn + bật headed theo từng call, [#741](https://github.com/vercel-labs/agent-desktop/pull/741) snapshot tăng dần.

## Nghiên cứu agy đúng phần lớn: 27/37 claim đúng, 4 sai, 2 đã đổi, 4 không kiểm được

Bảng đầy đủ ở [claim-audit-agy-study.md](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/claim-audit-agy-study.md). Nghiên cứu cũ ([agent-desktop-windows-research.md](../../agent-desktop-windows-research.md), agy, 2026-11-22, v1.3.1) giữ nguyên.

Claim sai:
1. **#5**: "`AMBIGUOUS_TARGET` thì chụp snapshot mới". Skill v1.3.1 nói snapshot lại hai phần tử giống hệt vẫn bị từ chối; phải chọn control khác ([SKILL.md v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop/SKILL.md)). Với `STALE_REF` thì đúng.
2. **#8**: "`disposition.delivery` có ba giá trị". Ba giá trị chỉ là lúc thành công; lỗi có `delivery_uncertain`, skill v1.4.0 thêm `unknown` ([json-output.mdx v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/apps/docs/content/docs/json-output.mdx)).
3. **#21**: "`mouse-*` cần `--headed`". `mouse-down`, `mouse-up` (và `key-down`, `key-up`) bị từ chối ở mọi chế độ.
4. **#22**: danh sách lệnh cần headed thiếu `press --app` tới app không ở foreground và mọi thao tác dismiss/action notification (đã có ở v1.3.1).

Claim đã đổi: **#18** `restore` cửa sổ minimize giờ cần `--headed` (v1.4.0); **#19** `type` headless vào ô Edit gốc (HEAD, chưa release).

Không kiểm được: #30 (gói npm tránh được Mark-of-the-Web: docs không nói, và postinstall có thể tải bằng curl), #33 (đường dẫn config Antigravity), #36 (UI "75 tools enabled" của Antigravity), #37 (tiến trình MCP chạy trên `WinSta0\Default`).

Phần thử nghiệm local §3.2 và §4 không chạy lại. Nguồn giải thích được bốn trên năm quan sát: lỗi `EnumWindows` trong `exebox` khớp với yêu cầu desktop tương tác và issue [#562](https://github.com/vercel-labs/agent-desktop/issues/562) (cùng lỗi trong sandbox Codex); `close-app CalculatorApp.exe` khớp [#555](https://github.com/vercel-labs/agent-desktop/issues/555); `--surface menu` hỏng trên WinUI 3 khớp docs; lỗi lặp ký tự khi `type` khớp PR [#348](https://github.com/vercel-labs/agent-desktop/pull/348) (`--interval-ms`) và các bản sửa sau. Số ref (114, 19/20, 44) không có nguồn nào kiểm được.

## Mỗi bước rẻ hơn screenshot, nhưng MCP đầy đủ tốn ~10,6k token trước khi làm gì

| Mục | Con số | Nhãn | Nguồn |
| :-- | :-- | :-- | :-- |
| agent-desktop: `tools/list` 75 tool | ~42.450 ký tự ≈ **10,6k token** (±15%) | [estimate] dựng lại tĩnh từ nguồn | [catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/catalog.rs) |
| agent-desktop: `instructions` của MCP | 1.108 ký tự ≈ 277 token | [counted] | [mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs) |
| agent-desktop: skill `desktop` / `windows` | 16.091 / 8.299 ký tự ≈ 4,0k / 2,1k token | [counted] | [skills/](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/skills) |
| agent-desktop: MCP trong Claude Code (tool bị defer) | ~1k token cho 75 tên tới khi ToolSearch | [estimate] | quan sát trong phiên này |
| agent-desktop: snapshot khung | 333 ký tự ≈ 83 token | [counted] | [json-output.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/json-output.mdx) |
| agent-desktop: mỗi ref trong snapshot | ~110 ký tự ≈ 28 token | [counted] | json-output.mdx |
| agent-desktop: envelope `click` / `wait` / lỗi | 491 / 214 / 465 ký tự ≈ 122 / 53 / 116 token | [counted] | json-output.mdx |
| agent-desktop: Start menu 114 ref (số ref của agy) | ~12.500 ký tự ≈ 3,1k token | [estimate] | 114 × 110 |
| agent-desktop: MCP gửi envelope hai lần | ×1 tới ×2 tuỳ client | [counted] từ nguồn; client xử lý ra sao chưa xác định | [call.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/call.rs) |
| Claude computer use: toolset | ~4.500 token (~4.590 trên Sonnet 5) | [docs] | [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| Claude computer use: mỗi screenshot | 1.000–1.800 token; 1024×768 = 1.036; 1280×720 = 1.196 | [docs] / [estimate] theo công thức ⌈w/28⌉×⌈h/28⌉ | [vision](https://platform.claude.com/docs/en/build-with-claude/vision) |
| Claude computer use: 1920×1080 | 1.560 (chuẩn) / 2.691 (high-res) | [docs] | vision |
| Browser có sẵn của Claude: ~20 định nghĩa tool | ~4,5k token | [estimate], chưa đo; phiên Playwright CLI đo trực tiếp | phiên này |
| Browser có sẵn của Claude: task form 5 bước | ~13,1k token trung bình 3 lần | [measured], 2026-11-23 | [Browser tools token comparison](../../browser-tools-research/reports/Browser_tools_token_comparison.md) |
| Browser có sẵn của Claude: screenshot `scale: 0.5` / `read_page` không lọc | ~160 / tới ~12,5k token | [estimate] của nghiên cứu đó | như trên |

Nhận định:
- Một bước desktop (quan sát + hành động + kiểm lại) với snapshot có scope tốn khoảng 0,5–1,5k token; computer use tốn khoảng 2–3,6k (hai screenshot cộng hành động) [estimate]. Lợi thế này mất đi khi snapshot không scope (100+ ref) hoặc client giữ cả hai bản envelope.
- Phần đáng kể là tải cố định: ~10,6k token của MCP đầy đủ bằng khoảng bảy screenshot. Host nạp hết tool MCP ngay từ đầu sẽ trả số này ở mọi phiên có cấu hình, kể cả phiên không đụng tới desktop. Claude Code defer tool MCP nên gần như tránh được.
- Vendor tự nói skill `jev-desktop` giữ "a 150-element JSON tree" ngoài context [self-reported]; cách làm đó lại gửi nội dung UI ra máy chủ ngoài.

## Phương án thay thế: computer use cho host Claude, Windows-MCP rộng quyền hơn, còn lại chưa đủ chín

| Phương án | Cách làm | Sao / license / push cuối (2026-12-06) | Với Harness |
| :-- | :-- | :-- | :-- |
| Claude computer use | Screenshot + click | Sản phẩm Anthropic | Có sẵn trên host Claude; cấp quyền theo app; mỗi ảnh 1.000–1.800 token [docs] |
| agent-desktop | Cây UIA, ref | 28.279 / Apache-2.0 / 2026-12-04 | Hẹp: chỉ đọc và điều khiển UI; headless mặc định |
| [CursorTouch/Windows-MCP](https://github.com/CursorTouch/Windows-MCP) | UIA + screenshot, Python `uvx` | 12.542 / MIT / 2026-12-05 | ~21 tool, có `PowerShell`, `FileSystem`, `Registry`; telemetry PostHog bật mặc định; "2M+ users" [self-reported] |
| [microsoft/UFO](https://github.com/microsoft/UFO) | Framework agent nhiều tầng | 10.268 / MIT / 2026-10-30 | Là cả một agent, không phải tool cho Claude/Codex |
| [mediar-ai/terminator](https://github.com/mediar-ai/terminator) | a11y + DOM + pixel | 1.676 / MIT / 2026-06-02 | Sáu tháng không push; MCP qua `npx …@latest` không ghim bản |
| pywinauto MCP | Wrapper pywinauto | 0 sao | Repo một tác giả, chưa dùng được |

## Với Harness này: không có nhu cầu desktop được theo dõi, và mọi đường cài đều ghi cấu hình

Số đo ngày 2026-12-06 tại commit `d1a2d93`:
- Repo có 844 file được track (680 `.md`, 46 `.html`, 42 `.yaml`, 35 `.py`). Có 64 `SKILL.md`: 32 trong `.claude/skills/`, 32 bản sao trong `.agents/skills/`.
- Không skill nào được track lái app desktop. Gần nhất là bộ `utilizing-tools-*` (claude, codex, opencode, agy, orca-ade). Skill `computer-use` (qua `orca computer`) và `anthropic-skills:computer-use` có trong phiên nhưng không nằm trong repo.
- Repo không track cấu hình MCP nào (`.mcp.json` không có; chỉ có `.claude/settings.json`).
- Máy này đang có `agent-desktop` 1.3.1 cài global, và `mcp_config.json` toàn cục của Antigravity có entry `agent-desktop` với `args: ["mcp", "--headed"]` [đọc local, chỉ đọc].

| Kiểm tra | Kết quả |
| :-- | :-- |
| Trùng lặp | Không skill nào trong repo làm việc này. Claude computer use đã phủ host Claude. agent-desktop là lựa chọn duy nhất chạy được trên nhiều host. |
| Bề mặt ghi | Postinstall viết lại shim npm ở thư mục cha; `npx skills add` ghi file skill; entry MCP là cấu hình host. Cả ba cần User cho phép theo [0822-user-authority-operation-gate.md](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md). |
| Session retrieval | Không ảnh hưởng: không thêm hook, không chặn Read/Grep. |
| Host | Claude Code: chạy được dưới dạng CLI hoặc MCP defer. Codex: hỏng trong sandbox ([#562](https://github.com/vercel-labs/agent-desktop/issues/562)), v1.4.0 chưa sửa. Antigravity: CLI hỏng trong `exebox`, MCP chạy được (theo agy). OpenCode: chưa xác định. |
| Tải context | ~10,6k token nếu nạp cả 75 tool [estimate]; ~1k nếu defer [estimate]; skill 4,0k + 2,1k khi đọc [counted]. |
| Dữ liệu và supply chain | Binary không gọi mạng; `jev-desktop` gửi nội dung UI ra ngoài. Exe chưa ký; có provenance và attestation; sáu release trong năm tuần. |
| License và quản trị | Apache-2.0; thuộc `vercel-labs`; một maintainer viết ~73% commit. |

## Entry MCP `--headed` toàn cục là rủi ro đang chạy trên máy này

- `--headed` áp cho cả tiến trình MCP. Mọi phiên Antigravity, ở mọi project, có chuột và phím thật trên desktop của User, cộng `desktop_launch` chạy bất kỳ chương trình nào trên PATH. Vendor bảo coi server này "like a shell for the signed-in user" ([guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)).
- Chính sách làm headless an toàn (từ chối, không leo thang) bị tắt cho cả tiến trình. Skill của vendor nói không thêm `--headed` nếu User không yêu cầu và "Never retry a refusal headed".
- Entry đang chạy bản 1.3.1, chưa có bảng headed chặt hơn của v1.4.0.
- Trên host nạp hết tool, entry này thêm ~10,6k token [estimate] vào mọi phiên.
- Trên Codex và Antigravity, chỉ tiến trình MCP do host khởi động mới tới được `WinSta0\Default`. Vì vậy người dùng bị đẩy về đúng kiểu entry toàn cục này. PR [#587](https://github.com/vercel-labs/agent-desktop/pull/587) và [#746](https://github.com/vercel-labs/agent-desktop/pull/746) sẽ thu hẹp rủi ro, nhưng chưa merge.

## Pilot ngày 2026-12-06: CLI chạy được từ `claude` trong terminal, và Code Mode giữ JSON ngoài context

User cho phép chạy pilot sau khi đọc báo cáo. Điều kiện chạy:
- `agent-desktop` 1.3.1, bản đã cài sẵn; không cài hay nâng cấp gì.
- `claude -p` 2.1.337, model `claude-haiku-5-5`.
- Chỉ headless, chỉ thao tác Calculator.
- Mỗi cấu hình chạy một lần, trong một thư mục trống ngoài repo.

Chi tiết và số liệu nằm ở [pilot-code-mode-cli.md](../research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/pilot-code-mode-cli.md). Mọi số dưới đây là **[measured]**.

- **CLI tới được desktop.** Lệnh `Bash` của `claude` trong terminal chạy đủ 9 lệnh `agent-desktop`, lệnh nào cũng `ok: true`. Calculator tính 7 + 5 = 12, sau đó được đóng; không lệnh nào bị từ chối. Lỗi `exebox` mà agy gặp đến từ sandbox của Antigravity, không xảy ra với shell của Claude Code trên máy này.
- **Cùng một task, Code Mode tắt và bật:**

  | | Tắt | Bật |
  | :--- | ---: | ---: |
  | Context tăng trong task | +15,6k token | +5,5k token (−65%) |
  | Cache read cả lượt | 241k | 125k (−48%) |
  | Chi phí | $0,0087 | $0,0088 |

  Trong Code Mode, JSON của snapshot nằm lại trong REPL. Task này ngắn nên chi phí bằng nhau; task dài hơn sẽ tiết kiệm nhiều hơn.
- **Phần nạp cố định của 75 tool MCP**, đo bằng file `--mcp-config` tạm, server chạy headless:
  - Code Mode tắt: **+1,9k token**.
  - Code Mode bật: **+0,5k token**.
  - Không chế độ nào phải trả ~10,6k token, vì Claude Code hoãn nạp định nghĩa tool. Con số 10,6k chỉ áp dụng cho host nạp hết tool ngay từ đầu, như entry của Antigravity.
- **Tiêu chí pilot:**
  - Không có lệnh headed: đạt.
  - Dưới 1,5k token mỗi lệnh: đạt khi Code Mode bật (~0,6k), không đạt khi tắt (~1,7k).
  - Không ghi file ngoài thư mục state: chưa kiểm.
- Trong lúc pilot chạy, máy có ba tiến trình `agent-desktop mcp --headed` do Antigravity khởi động (ngày 5–6/12). Pilot không đụng tới chúng.

## Kết luận

**Verdict: Borrow.** agent-desktop thiết kế tốt và rẻ hơn screenshot ở mỗi bước. Harness hiện không có nhu cầu desktop nào được theo dõi. Mỗi đường cài đều ghi cấu hình ngoài `improve-harness`. Ranh giới headed đổi theo từng bản. Bản MCP lại buộc chọn headed cho cả tiến trình.

Ba pattern nên mượn, khi User yêu cầu qua `improve-harness`, vào hướng dẫn dùng tool (ví dụ `utilizing-tools-claude` và các bản cho host khác):
1. **Refusal là điểm dừng.** Khi tool từ chối vì chính sách, agent báo User; không thử lại với quyền cao hơn ("Never retry a refusal headed").
2. **Disposition trước khi thử lại.** Sau mỗi hành động có tác dụng phụ, kiểm lại trạng thái; nếu không chắc hành động đã tới, không lặp lại hành động không idempotent.
3. **Quan sát bằng text trước ảnh, có scope.** Đọc cây hoặc text có giới hạn trước, chỉ chụp ảnh khi cần nhìn layout. Nghiên cứu browser trước đã đo được lợi ích này cho pane.

Bước tiếp theo đề xuất:
1. **User tự quyết** entry trong `C:\Users\<USER>\.gemini\config\mcp_config.json`: gỡ, hoặc đổi `args` về `["mcp"]` (headless). Nghiên cứu này không sửa nó.
2. Pilot đã chạy ngày 2026-12-06 (mục trên): CLI chạy được từ `claude` trong terminal bật Code Mode, chỉ headless, khoảng 0,6k token mỗi lệnh. Nếu sau này có task desktop Windows thật, dùng đúng dạng đó: CLI chứ không MCP; ghim bản 1.4.x; không cài skill bằng `npx skills add`; không bật `jev-desktop`; đưa vào Harness qua `improve-harness`.

Chưa kiểm: ngoài pilot với Calculator, mọi kích thước output lấy từ ví dụ trong docs; chưa đo task gọi qua MCP; `tools/list` là bản dựng lại tĩnh; tải cố định của browser có sẵn của Claude chỉ là ước tính; chưa kiểm OpenCode; chưa xác minh checksum hay attestation của release.

</details>
