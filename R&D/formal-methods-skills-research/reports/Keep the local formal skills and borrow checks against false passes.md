# Giữ các skill kiểm chứng của Harness, chỉ mượn cách chống "đạt giả"

**Mười bộ skill kiểm chứng hình thức này hướng dẫn agent dùng TLA+, Z3, Lean, Rocq và các công cụ tương tự.** Ngày 26/12/2026, mình cài cả mười bộ cùng công cụ của chúng vào vùng chứa riêng rồi chạy các tính năng chính. Đa số bộ do một người duy trì; bộ nhiều sao nhất, ngoài kho Z3, là `lean4-skills` với 529 sao ([ghi chú](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/maturity.md)). Bằng chứng độc lập duy nhất tìm được không ủng hộ việc cài thêm: [nghiên cứu Specular](https://arxiv.org/abs/2607.25333) ghi nhận agent có skill TLA+ tìm được 29 lỗi, agent thường tìm được 46.

**Nhiều bộ có script báo "đạt" cho thứ chưa đạt.** Với cùng các bẫy, script của Harness chặn được gần hết và chỉ hở một chỗ ở TLA+. Khuyến nghị: **Borrow: giữ nguyên các skill hiện có, thêm ba kiểm tra chống "đạt giả" vào chúng**.

Bản này thay báo cáo ngày 13/12/2026, vốn chỉ đọc mã nguồn. Đánh giá do Claude Opus 5.6 thực hiện; các agent chạy thử dùng Sonnet 5.6.

## Đa số là văn bản hướng dẫn, chỉ một bộ có lớp kiểm tra dày

| Bộ | Nội dung | Giấy phép |
|---|---|---|
| [agent-formal-verify](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md) 0.5.5 (gọi tắt là afv) | 2 skill, hơn 30 script cho TLA+, Lean và Kani | GPL-3.0 |
| [tla-workbenches](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/README.md) 0.1.8 | 2 skill, script chạy TLC và TLAPS | MIT |
| [tlaplus/AgentSkills](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/README.md) | 3 skill dựng và sửa mô hình | MIT |
| [odin-formal](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md) 2.1.5 | 9 quy trình ngắn cho khoảng 17 công cụ | Apache-2.0 |
| [Skill của Z3](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/README.md) | 11 skill, script gọi Z3 | MIT |
| [lean4-skills](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/README.md) 4.12.0 | 12 lệnh, 4 agent, 3 hook | MIT |
| [leanprover/skills](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md) | 9 skill, phần lớn phục vụ người đóng góp cho Lean | Apache-2.0 |
| [rocq-skills](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md) | 11 lệnh, 4 agent, 2 hook | README ghi MIT, tệp giấy phép ghi Apache-2.0 |
| [Coqtail-mcp](https://github.com/park-sunho/Coqtail-mcp/tree/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb) 0.1.0 | Máy chủ MCP bước từng dòng chứng minh | MIT, có phần Apache-2.0 |
| [martinat/dev-skills](https://github.com/martinatgit/dev-skills/tree/f61269128b8caf49f3c3484d0b835ef718304769) | 1 skill và 1 agent trả lời lý thuyết | MIT |

afv làm khác các bộ còn lại. Nó đòi mỗi tính chất phải **từng thất bại trên một lỗi cài sẵn**, và mỗi trạng thái đáng quan tâm phải tới được. Các bộ khác chủ yếu dặn agent tự nhớ làm việc đó.

## Gần như mọi thứ đều chạy, nhưng "đạt" không phải lúc nào cũng là đạt

Mình cài được Lean cùng Mathlib, Rocq, Isabelle, Dafny, F*, Verus, Kani, CBMC, Frama-C, Why3, Apalache, TLAPS, Alloy, Z3 và cvc5. Creusot không cài được, vì máy chủ chứa mã của nó trả về trang chống bot. Mình không vượt qua trang đó. [Bảng đầy đủ](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/trial.md) ghi từng tính năng.

### Cùng một bẫy, script của Harness chặn tốt hơn

Mỗi bẫy là một đầu vào mà công cụ đúng không được phép báo ổn. Mình tự chạy cột bên phải và kiểm lại các dòng có dấu ✓.

| Bẫy | Bộ ngoài | Script của Harness |
|---|---|---|
| Định lý Lean dựa vào tiên đề tự đặt | `lean4-skills` bỏ qua định lý thụt lề hoặc có thuộc tính ✓ | [`audit.py`](../../../.agents/skills/lean-proofs/scripts/audit.py) từ chối cả ba dạng |
| Định lý Rocq dựa vào bổ đề bỏ trống (`Admitted`) | `rocq-skills` ghi "Standard axioms only" ✓ | [`verify.py`](../../../.agents/skills/rocq-proofs/scripts/verify.py) từ chối |
| Tệp Z3 có hai câu hỏi | [`solve.py`](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/solve/SKILL.md) chỉ in câu trả lời đầu | [`run_smt.py`](../../../.agents/skills/z3-constraints/scripts/run_smt.py) báo chưa kết luận |
| Phân tích mã C có lỗi | `static_analysis.py` luôn báo không có lỗi, do đọc nhầm loại tệp ✓ | Không có chức năng này |
| Tính chất TLA+ sai ngay từ đầu | `tla-check` báo lỗi công cụ, không nêu phản ví dụ | [`tlc.py`](../../../.agents/skills/tla-workflows/scripts/tlc.py) báo vi phạm |
| **Mô hình TLA+ rỗng hoặc không khai báo tính chất** | `tla-check` báo đạt | **`tlc.py` cũng trả mã 0**. Nó in số trạng thái nhưng không cảnh báo |

afv bắt được bẫy cuối. Nhưng chính afv cũng in `COMPLETE` cho mã sai. Hàm chia ngân sách trả về tổng thừa 1 với đầu vào `10**17-1` ✓. Mô hình Lean của nó chia chính xác, còn mã thật dùng số thực. afv không bắt buộc so mô hình với mã.

### Trên máy Windows này, hai lớp chặn lệnh không chặn gì

`lean4-skills` và `rocq-skills` cài hook để chặn lệnh nguy hiểm. Trên máy này, **`git reset --hard` vẫn đi qua** ✓. Máy không có `jq`, và lệnh `python3` chỉ là bản giữ chỗ của Microsoft Store. Hook khởi động của cả hai bộ vẫn báo sẵn sàng. Khi có `python3` thật, chúng chặn lại được.

Các script của afv dùng một thư viện chỉ có trên Linux và macOS, nên không chạy trên Windows.

## Phần lớn phụ thuộc một người, và một lệnh cài trỏ tới gói không tồn tại

- **Hoạt động**: `afv` có 2.377 commit trong 87 ngày. `tlaplus`, `leanprover`, `rocq-skills` và `tla-workbenches` không có commit mới từ năm tháng trở lên.
- **Kiểm tra tự động**: chỉ `afv` (24/24), `lean4-skills` (15/15) và `tla-workbenches` (4/4) có CI đạt ở bản đã đọc.
- **Rủi ro cài đặt**: `rocq-skills` bảo người dùng chạy `uvx rocq-mcp`. PyPI không có gói nào tên đó, nên người lạ có thể đăng ký tên này. **Đừng chạy lệnh đó.** Mình đã dùng mã từ [LLM4Rocq/rocq-mcp](https://github.com/LLM4Rocq/rocq-mcp) tại một commit cố định.
- **Tự commit**: `autoprove` và `autoformalize` của Lean và Rocq mặc định tự commit. Lần thử với Lean đã gom luôn một tệp mà người dùng để sẵn trong vùng chờ.
- Chưa thấy cảnh báo bảo mật công khai hay mã thu thập dữ liệu ở bộ nào.

## Kiểm chứng hình thức làm rõ phạm vi, chưa giúp tìm thêm lỗi

Mình giao cùng một việc cho bốn agent: rà 120 dòng Python theo sáu cam kết, trong đó có ba lỗi cài sẵn.

| Nhánh | Lỗi tìm được | Bằng chứng cho ba cam kết đúng |
|---|---|---|
| Không skill | 3/3 | Duyệt 60.999 trạng thái của mã thật |
| **Skill của Harness** | 3/3 | **Chứng minh Lean cho mọi chuỗi lệnh gọi**, cộng đối chiếu 13.109 trạng thái với mã thật |
| afv | 3/3 | TLC trong giới hạn nhỏ, so mô hình với mã trên 3.011 đầu vào |
| pstack | 3/3 | TLC trong giới hạn nhỏ, 7,8 triệu trạng thái |

Cả bốn nhánh đều tìm ra lỗi nhờ đọc mã trước khi chạy công cụ. Bài này quá dễ để xếp hạng khả năng tìm lỗi, và mỗi nhánh chỉ chạy một lần. Chứng minh Lean ở nhánh Harness còn một bước lập luận bằng tay.

Kết quả này cùng hướng với [giai đoạn 12](../research_notes/ygz-agent-comparison/README.md): sáu agent đều đạt điểm tối đa, còn bước rà bằng Z3 làm thời gian trung vị tăng từ 86,3 lên 167,7 giây. Specular tìm được 194 lỗi vì nó đối chiếu mô hình với dấu vết chạy thật. Đó là số do nhóm tác giả công bố.

**Các lựa chọn khác**: giữ nguyên bộ skill hiện có, hoặc chạy afv trong Docker khi có dự án Rust hay Lean.

## Với Harness này, không bộ nào hợp để cài trọn

Ngày 26/12/2026 repo có **4.470 tệp** được Git theo dõi và **67 skill**. Bảy skill sinh ra từ hai nghiên cứu này chỉ chiếm 1.118 byte mô tả mỗi phiên.

| Hạng mục | Kết quả |
|---|---|
| Trùng lặp | Harness đã có TLA+, Z3, Lean và Rocq. Không trùng tên skill nào. |
| Nơi ghi | `lean4` và `rocq` thêm hook cho mọi phiên. afv có thể thêm bài kiểm tra, việc cần bạn cho phép theo [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md). |
| Đọc đầu phiên | Không bộ nào chặn. |
| Nền tảng | Claude Code nạp được cả mười. Codex nạp được bốn plugin đã thử. Antigravity chỉ chấp nhận afv. OpenCode nạp được afv, nhưng skill `setup` của nó biến mất nếu đã có skill cùng tên. |
| Ngữ cảnh | 194–512 token mỗi bộ theo ước tính của Claude Code. Riêng gói martinat là 5.044. |
| Windows | Lớp chặn của Lean và Rocq không tác dụng, afv không chạy. |
| Giấy phép | Không được chép mã afv vào repo vì GPL-3.0. Có thể học ý tưởng. |

## Đề xuất tích hợp: ba kiểm tra nhỏ, đặt vào skill đang có

1. **Cảnh báo mô hình rỗng.** `tlc.py` báo "chưa kết luận" khi cấu hình không có tính chất nào, hoặc khi mô hình không đi được bước nào. Đây là chỗ hở đã thấy ở trên. Hiện [hướng dẫn](../../../.agents/skills/tla-workflows/references/model-checking.md) chỉ dặn agent tự kiểm tra. *Đã làm ngày 2026-12-26, [#251](../../../harness-improvements/1226-flag-vacuous-tlc-runs.md).*
2. **Mỗi tính chất phải từng thất bại.** [Registry](../../../docs-harness/formal-verification/README.md) ghi kèm một thay đổi sai mà phép kiểm tra phải bắt được. Khi afv thử sửa nhỏ mô hình `WorkerAuthority` 120 lần, **36 lần không tính chất nào báo lỗi**. Một phần là bình thường, vì mô hình có nhiều chế độ. Phần còn lại cần xem từng ca. *Đã làm ngày 2026-12-26, [#252](../../../harness-improvements/1226-require-caught-controls.md).*
3. **Khóa câu phát biểu.** Trước khi agent sửa một chứng minh, lưu lại câu định lý rồi so sau khi sửa. `rocq_verify` và afv đều làm vậy. Script của Harness kiểm tra tiên đề nhưng chưa so câu phát biểu. *Đã làm ngày 2026-12-26, [#253](../../../harness-improvements/1226-lock-theorem-statements.md).*

Các phần mình đề nghị bỏ:

| Phần bỏ | Khả năng mất đi | Lý do |
|---|---|---|
| Hook của `lean4-skills`, `rocq-skills` | Chặn lệnh Git nguy hiểm | Không chặn trên máy này; hook của Rocq còn chặn nhầm lệnh vô hại có chữ `push` |
| Script của afv | Chấm trọn gói một lệnh | GPL-3.0, không chạy trên Windows |
| Script của Z3 | Nhật ký lần chạy, phân tích mã C | Có "đạt giả"; script của Harness đã thay thế |
| Các quy trình của `odin-formal` | Hướng dẫn cho Dafny, Kani, CBMC, F*, Isabelle | Chạy được, nhưng có vài chỉ dẫn sai và chưa có dự án nào cần |
| `lean-lsp-mcp`, Coqtail-mcp, rocq-mcp | Xem mục tiêu chứng minh từng bước | Hữu ích khi làm chứng minh dài; hiện chưa có việc như vậy |
| Lệnh và agent tự chứng minh | Chạy dài không cần người | Mặc định tự commit |
| TLAPS | Chứng minh TLA+ cho mọi số bước | Đã chứng minh được một luật của Permission Epoch (31 bước con). Lean và Rocq trong repo đã có kết quả tương đương |

Bạn quyết định từng dòng. Có thể lấy lại dòng nào khi có dự án cần đến.

## Chưa xác định

- Agent đóng gói sẵn của các bộ chưa được chạy trong phiên thật, vì vùng chứa không có tài khoản đăng nhập. Người thử làm theo từng bước bằng tay.
- Chưa đo trên mã sản phẩm lớn hoặc mã lạ.

## Kết luận

**Borrow.** Bộ skill hiện có của Harness đứng vững khi so với mười bộ ngoài. Bài học đáng lấy là một phép kiểm tra chỉ có giá trị khi ta đã thấy nó thất bại. Bước tiếp theo là thêm kiểm tra số 1 qua `improve-harness`, vì chỗ hở này đã tái hiện được và cách sửa nhỏ. Kiểm tra số 2 và 3 có thể làm sau.

[Sản phẩm](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/product.md) · [Độ trưởng thành](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/maturity.md) · [So sánh và độ phù hợp](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/alternatives-fit.md) · [Kết quả thử](../research_notes/Keep%20the%20local%20formal%20skills%20and%20borrow%20checks%20against%20false%20passes/trial.md) · [Thí nghiệm giai đoạn 1–12](../README.md)
