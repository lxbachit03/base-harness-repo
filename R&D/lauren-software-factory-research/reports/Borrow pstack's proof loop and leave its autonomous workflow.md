# Mượn vòng kiểm chứng của pstack, không lấy quy trình tự động của nó

**pstack ([`cursor/plugins`](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md), thư mục `pstack`) là bộ quy trình làm việc với AI Agent của Lauren Tan**, gồm 60 skill, 2 agent phụ và 22 kịch bản cho từng loại việc. Bản 0.15.51 dùng giấy phép MIT. Dự án bắt đầu ngày 22/05/2026 và có 179 commit, trong đó 173 của Lauren Tan. Bộ kiểm chứng của nó còn mới: phần tạo skill kiểm chứng hình thức ra ngày 17/10/2026. Chưa có phép đo độc lập nào về lợi ích.

Ngày 26/12/2026, mình chạy hầu hết các tính năng trên bảy bản sao của Harness. **Các phần bắt agent chứng minh kết quả đã tìm ra lỗi thật. Phần điều phối thì tốn token, và tự commit, tự mở PR trái quy tắc của repo.** Khuyến nghị: **Borrow: lấy `statechart` nguyên gốc và năm quy tắc kiểm chứng, không cài cả plugin**.

Bản này thay báo cáo ngày 20/12/2026, vốn chỉ đọc mã nguồn. Đánh giá do Claude Opus 5.6 thực hiện; các agent chạy thử dùng Sonnet 5.6.

## Giá trị của pstack nằm ở văn bản quy trình

Hầu hết pstack là văn bản hướng dẫn. Chỉ hai phần có nhiều mã: `statechart` vẽ và kiểm tra mô hình, `watch-pr` theo dõi PR trên GitHub. Lệnh chính `poteto-mode` chọn kịch bản rồi gọi các skill khác.

Nhóm kiểm chứng dùng chung bốn ý:

1. Chạy sản phẩm thật, không tin lời agent.
2. Cho thấy mỗi phép kiểm tra **có thể thất bại**.
3. Không nới điều kiện để nó đạt.
4. Nói rõ phần chưa chứng minh.

[`create-formal-verification-skill`](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md) tạo một skill riêng cho dự án. Skill đó ghi các tệp mã nó bao phủ và commit lúc kiểm tra. [`maintain-formal-verification-skill`](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-formal-verification-skill/SKILL.md) dựa vào đó để biết phần nào đã cũ khi mã thay đổi.

## Bốn phần tìm ra lỗi thật, nhiều phần chỉ tốn token

[Bảng đầy đủ](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/trial.md) ghi từng tính năng. Đây là các phần đáng chú ý nhất.

| Tính năng | Kết quả khi chạy |
|---|---|
| `interrogate` (agent khác tìm cách bác bỏ bản sửa) | Bắt được một lỗi do chính bản sửa gây ra, mà 16 ca so sánh trước đó bỏ sót. Mất khoảng 5 phút và 160.000 token. |
| `blast-radius` | Phát hiện một thay đổi "đơn giản hóa" cho phép phát hiện viết bằng dấu `*` đi qua mà không được kiểm tra. |
| `create-verification-skill` | Yêu cầu chạy thử một lần trước khi bàn giao đã lộ hai lỗi trong bản nháp. |
| `correct` | Dò 262 commit, tìm ra 4 lần hai thư mục skill của Harness lệch nhau, rồi viết phép kiểm tra bắt được cả 4. |
| `statechart` với TLA+ | Chạy thẳng trên Windows. Kiểm 30.487 trạng thái trong 5 giây và vẽ được sơ đồ nhãn tiếng Việt. Khi bỏ một điều kiện, nó chỉ ra đường lỗi ngắn nhất gồm 4 bước. |
| `statechart` với Lean | Chạy trong Linux với đúng Lean 4.34.1, 22–25 giây mỗi định lý. Chứng minh còn trống bị báo lỗi. Harness dùng Lean 4.36.0, nên nó từ chối. |
| `multi-phase-plan` | Lập kế hoạch tách `harness_check.py`. Bước thử trước đã lộ một cách import không chạy được. |
| `perf-issue`, `hillclimb` | Bản sao của `harness_check.py` nhanh hơn 15–19%, đầu ra giữ nguyên. |
| `arena` | Gộp hai bản nháp của một script 20 dòng, tốn khoảng 250.000 token. |
| `bro`, `in-your-own-words`, `poteto-help` | Gần như không thêm gì so với một câu yêu cầu thường. |

[Lỗi #1434](https://github.com/cursor/plugins/issues/1434) nói `statechart` hỏng khi mô hình dùng thư viện TLA+ phổ biến. Mình không tái hiện được trên Windows lẫn Linux, kể cả với ví dụ của người báo.

**Chưa chạy được**: các kịch bản theo dõi và gộp PR cần một kho GitHub riêng để thử; chế độ tự lái cần dịch vụ đám mây của Cursor; `make-bot-ui` cần tài khoản Cursor hoặc Grok Bot và Tailscale.

## Bộ này đổi nhanh và gần như do một người viết

- **Phiên bản**: không có thẻ Git hay bản phát hành. Muốn cố định phải ghi mã commit.
- **Số sao**: 27.815 sao thuộc về cả kho plugin của Cursor, không riêng pstack.
- **Lỗi mở đáng lưu ý**: script dọn worktree có thể báo "an toàn" cho một worktree đang dùng, vì nó chỉ tìm phiên chat của Cursor ([#1580](https://github.com/cursor/plugins/issues/1580)). Bản thử của mình cũng cho thấy nó cắt sai đường dẫn có dấu cách.
- **Tải thêm**: lần đầu chạy TLA+, `statechart` tải TLC đã khóa mã băm và tải Java. Có thể bỏ qua bước tải bằng cách trỏ tới Java và TLC có sẵn.
- Không thấy cảnh báo bảo mật công khai hay mã thu thập dữ liệu.

## Khi so trực tiếp, pstack không tìm được nhiều lỗi hơn

Bốn agent rà cùng 120 dòng Python theo sáu cam kết, có ba lỗi cài sẵn. Mỗi nhánh chạy một lần.

| Nhánh | Lỗi tìm được | Điểm riêng |
|---|---|---|
| Không skill | 3/3 | Tự viết phép duyệt trạng thái |
| pstack | 3/3 | Để lại skill dùng lại được cho dự án |
| Skill của Harness | 3/3 | Chứng minh mạnh nhất cho các cam kết đúng |
| agent-formal-verify | 3/3 | Chạy lại được bằng một lệnh |

Mọi lỗi đều được tìm ra khi đọc mã, trước khi chạy công cụ. Bài này quá dễ để xếp hạng khả năng tìm lỗi.

**Khác biệt nằm ở lúc mã thay đổi.** Mình cho nhánh pstack sửa một dấu so sánh rồi kiểm tra lại. TLC vẫn báo đạt, vì mô hình không có đồng hồ. Phép kiểm tra cũ thậm chí in rằng một lỗi đã hết, và điều đó sai. Quy tắc "đọc thay đổi trước khi kết luận" của pstack đã ngăn kết luận sai này. Ca này không kín, vì chính agent đó tạo ra thay đổi.

Các con số về năng suất của Lauren Tan là tự công bố. Cô cũng gọi phần kiểm chứng hình thức là bản beta khi ra mắt ([ghi chú](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/maturity.md)). Lựa chọn gần nhất là [superpowers](https://github.com/obra/superpowers), nhưng bộ đó xoay quanh viết test trước và không có kiểm chứng hình thức. Mình chưa chạy nó.

## Với Harness này, phần kiểm chứng hợp còn phần điều phối thì không

Ngày 26/12/2026 repo có **4.470 tệp** được Git theo dõi và **67 skill**.

| Hạng mục | Kết quả |
|---|---|
| Trùng lặp | Harness đã có [`blast-radius`](../../../.agents/skills/blast-radius/SKILL.md) chuyển từ pstack, và bản của Harness hợp với repo hơn. [`cross-review`](../../../.agents/skills/cross-review/SKILL.md) gần với `interrogate`. Chưa có gì giống `statechart`. |
| Nơi ghi | Nhiều kịch bản tự commit và mở PR. `correct` và `no-prose` sửa `AGENTS.md`. `setup-pstack` ghi một tệp quy tắc cho mọi dự án. Các việc này cần bạn cho phép theo [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md). |
| Đọc đầu phiên | Không có hook, không cản gì. |
| Nền tảng | Chỉ hỗ trợ Cursor và Claude Code. Antigravity bỏ qua một agent. Codex và OpenCode không được nhắc tới. |
| Ngữ cảnh | 836 byte mỗi phiên, vì 59/60 skill chỉ chạy khi gõ lệnh. |
| Windows | `statechart` với TLA+ chạy tốt. Chế độ Lean và script dọn worktree thì không. |
| Quy tắc test | `bug-fix`, `refactoring` và `tdd` muốn viết test, còn [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md) yêu cầu hỏi bạn trước. |

## Đề xuất tích hợp: một công cụ và năm quy tắc

| Lấy | Đặt ở đâu | Bằng chứng từ lần thử |
|---|---|---|
| **1. `statechart`**, giữ nguyên bản gốc | Skill riêng, ghi kèm mã commit | Biến phản ví dụ thành sơ đồ bạn đọc được |
| **2. Ghi commit và tệp được bao phủ, rồi phân loại thay đổi** thành bốn loại: không ảnh hưởng, mô tả cũ, đổi có chủ ý, có thể hỏng | [`formal-verification`](../../../.agents/skills/formal-verification/SKILL.md) | Ngăn được một kết luận sai |
| **3. Mỗi phép kiểm tra phải từng thất bại** | `formal-verification`, `runtime-verification` | Báo cáo Formal đi tới cùng kết luận |
| **4. Chạy lại từng phát hiện của người rà soát**, bỏ phát hiện không tái hiện được | `cross-review` | Bắt được một lỗi mới |
| **5. Chạy thử công thức kiểm tra một lần trước khi bàn giao** | [`runtime-verification`](../../../.agents/skills/runtime-verification/SKILL.md) | Lộ hai lỗi trong bản nháp |
| **6. Kiểm tra mới phải bắt được một lỗi thật trong lịch sử Git** | [`improve-harness`](../../../.agents/skills/improve-harness/SKILL.md) | Tìm ra 4 commit lệch |

Phần mình đề nghị bỏ:

| Phần bỏ | Khả năng mất đi | Lý do |
|---|---|---|
| `poteto-mode` và 22 kịch bản | Một lệnh điều phối mọi loại việc | Tự commit và mở PR; lần sửa lỗi thử tốn khoảng 230.000 token, chưa tính một agent bị dừng giữa chừng |
| `shipping`, `babysit`, `autopilot`, `watch-pr` | Theo dõi và gộp PR tự động | Chưa thử được; trái quy tắc commit |
| `arena`, `swarm` | Nhiều agent làm song song một việc | Đắt so với lợi ích trong các lần thử |
| `no-prose`, `reflect`, `automate-me` | Tự gọn hướng dẫn, tự rút kinh nghiệm | `no-prose` đã xóa nhầm đường dẫn tới hai quy tắc; `harness-retro` và `writing-for-agents` làm tốt hơn |
| `how`, `why`, `teach`, `sharpen` | Giải thích mã và viết lại yêu cầu | Chạy tốt, nhưng đã có `explain-clearly`, `onboarding`, `prompt-leverage` |
| 24 nguyên tắc, skill viết và skill TypeScript | Quy tắc viết và viết mã | Ít thay đổi quyết định; quy tắc viết chỉ dành cho tiếng Anh |
| `ketchup-video`, `make-bot-ui`, `setup-pstack` | Video tóm tắt, trang điều khiển bot, chọn model | Đã có HyperFrames; hai phần còn lại gắn với Cursor |

Nếu bạn muốn dùng trọn bộ, có thể cài plugin riêng cho repo này trong Claude Code. Chi phí mỗi phiên thấp, nhưng mỗi lệnh `poteto-mode` cần kèm câu "không commit, không viết test".

## Hai lỗi của Harness lộ ra trong lúc thử

- **Hook tìm kiếm**: `search_worker_gate.py` chặn nhầm `ls -ltr docs`, nhưng lại cho qua lệnh tìm kiếm bọc trong `bash -c`.
- **`harness_check.py`**: báo liên kết hỏng cho tệp có đường dẫn dài hơn 260 ký tự trên Windows, dù tệp có thật.

Mình chưa sửa lỗi nào trong hai lỗi này. Riêng trong bản sao, một agent đã thử sửa được lỗi thứ hai.

## Kết luận

**Borrow.** pstack mạnh ở chỗ buộc agent chứng minh kết quả và nhận ra bằng chứng đã cũ. Bước tiếp theo là đưa quy tắc 2 và 3 vào `formal-verification`, vì cả hai nghiên cứu cùng chỉ về đó. Sau đó thử `statechart` trên một mô hình bạn thật sự cần xem.

[Sản phẩm](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/product.md) · [Độ trưởng thành](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/maturity.md) · [So sánh và độ phù hợp](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/alternatives-fit.md) · [Kết quả thử](../research_notes/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow/trial.md) · [Ghi chú của bản 20/12](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/sources.md) · [Triển khai runtime verification](../runtime-verification-rollout.md)
