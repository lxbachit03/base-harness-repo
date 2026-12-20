# Nên áp dụng vòng kiểm chứng của Lauren Tan vào từng ticket của Harness

**Khuyến nghị mượn có chọn lọc (Borrow).** Giữ [triết lý kiểm chứng tất định](../../../docs/PHILOSOPHY.md) của Base Harness 2.1.0. Học cách Lauren Tan nối **một hành vi người dùng cần** với **một phép kiểm tra có thể chạy lại**. Dùng luồng đã có trong `onboarding` và mục `Validation` của ticket. Đáng thử nhất là làm cho Agent phát hiện được một bản vá sai dù lệnh chạy thành công và các con số nhìn có vẻ nhất quán.

Đối chiếu ngày 20/12/2026 tại [Base 2.1.0](../../../CHANGELOG.md), commit `c5ce828`. Đây là đề xuất nghiên cứu. Chưa thay đổi quy trình, cài plugin hoặc áp dụng vào Consumer Repo.

## Bài đăng kết thúc tranh luận khớp nhất với đoạn Facebook

[Tweet gốc của Lauren Tan, @poteto](https://x.com/poteto/status/2130046873268334977) đăng lúc **04:08 ngày 08/12/2026 giờ Việt Nam**, tức 21:08 UTC ngày 07/12. [Dữ liệu nhúng của X](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2Fpoteto%2Fstatus%2F2130046873268334977&omit_script=true&dnt=true) xác nhận tài khoản, ngày và mở đầu. [Hot Toast](https://allahabadi.dev/hot-toast/2026-12-09/skip-software-factory-use-checks-you-own/) và [bản lưu của luồng thảo luận](https://teapawt.org/poteto/status/2130046873268334977) có đủ bảy nhóm kỹ thuật. Bản lưu thứ hai đôi khi không mở được.

[Đoạn giới thiệu Facebook](https://www.facebook.com/share/p/1MMh4jbChJ/) nhắc tới lời cuối về một thuật ngữ đã mất nghĩa và lời mời chuyển sang kỹ thuật cụ thể. Hai dấu hiệu đó giúp phân biệt bài này với [câu trả lời Gergely Orosz trước đó](https://x.com/poteto/status/2130043464859476063). Chưa đọc được toàn văn Facebook để xác nhận tác giả gắn đúng URL nào.

Trong [bài nói tại AI Engineer ngày 11/11](https://ai.engineer/code/2026/talks/lauren-tan), Lauren mô tả hai việc làm trước khi tăng mức tự động hóa.

1. **Ngăn lỗi từ thiết kế.** Nhóm của cô phân vùng mã Electron theo tiến trình, rồi chặn import sai chiều. Khi Agent lặp lại lỗi, nhóm xem lại API và cấu trúc mã trước khi thêm lời nhắc.
2. **Cho Agent thấy hậu quả của thay đổi.** Nhóm nối cách người dùng gọi một tính năng với công cụ điều khiển ứng dụng. Agent chạy luồng thật, quan sát tác dụng phụ và cung cấp bằng chứng đủ ngắn để người khác xem lại.

Ở [trao đổi sau đó](https://x.com/poteto/status/2130306877506679129) và [buổi nói chuyện với Matt Palmer, từ phút 18:53](https://www.youtube.com/watch?v=7_kbBlaCQ9k&t=1133s), Lauren giải thích thêm về tự động hóa bằng lịch và sự kiện. Khi Agent còn phụ thuộc vào người tìm lỗi hộ, tăng số lượt chạy sẽ tăng việc phải rà soát. Vẫn có thể [dùng chung các phép kiểm tra](https://x.com/poteto/status/2130101150418346219) trong khi mỗi người chọn cách làm riêng.

## Base đã kiểm tra tốt cấu trúc và quyền, còn từng dự án quyết định cách chứng minh hành vi

Ngày 20/12, `git ls-files` đếm **1.435 tệp** được Git theo dõi, gồm 954 Markdown và 92 Python. [Harness Check](../../../.agents/skills/harness-check/scripts/harness_check.py) trả `clean`, 211 ID và **39 skill** với 300 tệp giống nhau ở mỗi cây. [Hồ sơ đối chiếu](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/fit.md) ghi phạm vi và giới hạn của số đo.

| Nhóm của Lauren | Base đã có | Điều nên áp dụng |
| --- | --- | --- |
| 1. Cấu trúc mã | [Thiết kế module](../../../.agents/skills/matt-codebase-design/SKILL.md) và [blast-radius](../../../.agents/skills/blast-radius/SKILL.md) giúp tìm giả định có thể vỡ. | Khi một lỗi lặp lại, cân nhắc đổi API để không biểu diễn được trạng thái sai. Với checkout, tách dữ liệu mà `Pending` và `Confirmed` được phép trả về. |
| 2. Phân tích tĩnh | Base kiểm tra liên kết, cấu trúc, metadata và hai bản skill. | Trong từng Consumer, tìm lệnh build, lint hoặc kiểm tra phụ thuộc hiện có. Chọn một chiều phụ thuộc đã được dự án xác nhận. Kiểm tra có phát hiện được ví dụ vi phạm hay không. |
| 3. Kiểm tra hành vi | [Chẩn đoán lỗi](../../../.agents/skills/matt-diagnosing-bugs/SKILL.md) đã hướng dẫn tái hiện. [YGZ](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md) đã so kết quả C# với phép tính độc lập. | Chọn đầu vào phân biệt được cách làm đúng và sai. Kiểm tra cả kết quả trả về lẫn trạng thái bị thay đổi. |
| 4. Formal Methods | [Registry](../../../docs-harness/formal-verification/README.md#registered-scope) lưu sáu kết quả [PASS](../../../docs-harness/formal-verification/evidence.json) về quyền và quy trình Worker. | Chọn Z3 cho tổ hợp điều kiện, TLA+ cho thứ tự sự kiện, Lean hoặc Rocq cho định lý phù hợp. Chạy lại phản ví dụ trên mã thật nếu kết luận về sản phẩm. |
| 5. Hành vi lúc chạy | [Onboarding](../../../docs-harness/onboarding/README.md) có đầu vào, từng bước, kết quả API và dữ liệu. [YGZ Checkout](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md) có chương trình quan sát riêng. | Nối một luồng đã biết với cách chạy an toàn, dữ liệu tạm, thời điểm đọc kết quả và cách dọn dữ liệu. Giữ bằng chứng sau khi dọn. |
| 6. Vòng phản hồi | [Chấm replay](../../../.agents/skills/improve-harness/references/replay-scoring.md) dùng cùng tiêu chí cho nhiều nền tảng. [CI #181](../../../harness-improvements/1214-formal-verification-ci-pilot.md) dừng ở đánh giá. | Trả về sai lệch nhỏ nhất có thể tái hiện. Cho Agent sửa trong phạm vi được phép rồi chạy lại đúng trường hợp đó cùng kiểm tra hồi quy liên quan. |
| 7. Phán đoán của Agent | [Top-Down và Bottom-Up](../../../docs/PHILOSOPHY.md) định hướng tra cứu. [Quyền thao tác](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) và [DoD](../../../docs-harness/tickets/README.md#ticket-dod-items-awaiting-the-user) giữ phần người dùng quyết định. | Đo hiệu quả của hướng dẫn tùy chọn khi thay model. Giữ nguyên quyền, yêu cầu nghiệp vụ và quyết định của người dùng. |

Lauren [nhắc đến khó khăn khi giữ mô hình đồng bộ với mã](https://x.com/poteto/status/2130051332526489634). Base đã có [cách ghi và đối chiếu đầu vào](../../../harness-improvements/1216-record-formal-evidence.md). Giới hạn vẫn quan trọng. [TLC duyệt một thể hiện hữu hạn](https://lamport.azurewebsites.net/tla/model-popup.html). Một [chứng minh Lean](https://lean-lang.org/doc/reference/latest/Axioms/) phụ thuộc phát biểu và giả thiết. Dữ liệu chưa đổi không bảo đảm ta đã mô hình hóa đúng yêu cầu.

## Hai ví dụ YGZ cho thấy cần chọn đúng điều để quan sát

### Coupon có thể sai một xu dù tổng các dòng khớp giỏ

Mình đọc lại [kết quả thô](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/results.json) và [cách chấm](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/score.py) của giai đoạn 12. [Bản đối chứng cố ý sai](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/control.patch) làm tròn từng dòng độc lập. Nó đạt 1.752/2.354 ca, còn **602 ca sai**.

| Nếu chỉ dùng phép kiểm tra này | Số ca sai phát hiện | Số ca sai bỏ sót |
| --- | ---: | ---: |
| Đối chiếu tiền giảm, tiền phải trả và giá trị coupon ở cấp giỏ | 8 | 594 |
| Kiểm tra tổng các dòng khớp với giỏ | 595 | 7 |
| Đối chiếu số tiền từng dòng với phân bổ tính độc lập | 602 | 0 |

Mỗi hàng dùng cùng 602 ca. Các nhóm lỗi có thể trùng nhau. Ở ca `near_half`, tính lại bằng phân số cho kết quả chính xác `123456755747756497.499999999997` xu. Theo [chính sách của thí nghiệm](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md), phải làm tròn xuống. Giỏ và tổng các dòng đều cao hơn một xu. Vì cả hai cùng sai, phép so tổng vẫn đạt.

Phép kiểm tra cuối cũng có giới hạn. Trên bản nền khác, nó bỏ sót 4 trong 1.722 ca sai. Giữ các điều kiện độc lập khi chúng bảo vệ những yêu cầu khác nhau. [Phép tính và đường dẫn dữ liệu](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/observations.md) cho phép kiểm tra lại kết luận này.

### Checkout thất bại có thể có hoặc không có lượt coupon để hoàn

Trong [15 quan sát đã lưu](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/evidence/observed.json), 14 yêu cầu trả HTTP 202. Sau đó 8 đơn được xác nhận và 6 đơn thất bại. Một yêu cầu trả 400 trước khi được nhận. Trong 6 lần thất bại, 4 trường hợp ghi `released`, còn `raceB` và `expired` ghi `none`.

Vì vậy, một kiểm tra yêu cầu mọi lần `Failed` đều có `released` sẽ báo nhầm. Hãy kiểm tra giao dịch này có từng giữ lượt hay chưa. Với ca `unknown`, cần xem cả thời điểm Ordering chưa trả lời. Lúc đó giỏ vẫn `Pending` và lượt vẫn `held`. Chỉ xem kết quả cuối `Confirmed` sẽ bỏ qua rủi ro hoàn lượt quá sớm.

Mình tính lại từ bằng chứng cũ, chưa chạy lại C# hoặc bộ giải. [Thử nghiệm ban đầu](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md) gọi controller C#, PostgreSQL, Marten và MassTransit trong bộ nhớ. Muốn kết luận về gateway, RabbitMQ hoặc nhà cung cấp thật, cần kiểm tra riêng trong môi trường được phép.

## Khoảng trống cụ thể nằm giữa tiêu chí nghiệm thu và bằng chứng chạy

[`$ticket-solving`](../../../.agents/skills/ticket-solving/SKILL.md#solve) đã yêu cầu đối chiếu tiêu chí nghiệm thu (AC) với hành vi. [Checker](../../../.agents/skills/harness-check/scripts/harness_check.py) kiểm tra hai mục `Acceptance Criteria` và `Validation` có nội dung, kiểm tra DoD và nêu các ô chưa đánh dấu để xem xét. Nó không thực thi lệnh trong ticket hay xác nhận kết quả nghiệp vụ.

Chạy `--ticket docs-harness/tickets/completed/TBD-code-graph-pilot-ygz --check-resolution` trả `clean` cùng hai thông báo. [Ticket cũ](../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket.md#acceptance-criteria) còn một mục 15–20 câu hỏi. Đợt đầu dừng ở 5 câu. [U4](../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket-DoD.md) minh họa lựa chọn mặc định. [#192](../../../harness-improvements/1216-ticket-lifecycle-and-dod.md) ghi rõ chủ đích này. Chuyển mọi ô trống thành lỗi sẽ làm mất quyết định về phạm vi.

**Nên thử một ví dụ trong chính mục [Validation](../../../docs-harness/templates/ticket.md#validation).** Dưới đây là cách đọc [AC2 của thử nghiệm Checkout](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/ticket.md) cho riêng nhánh `merge`.

| Điều người rà soát cần biết | Ví dụ từ hồ sơ cũ |
| --- | --- |
| Nguồn và đầu vào | YGZ `b144931` cùng bốn bản vá theo [hướng dẫn tái hiện](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md). Hai sản phẩm A đã tạm giữ. Khách thêm ba A và một dòng C khi đang chờ. |
| Kỳ vọng | Khi tạo đơn bị từ chối chắc chắn, hoàn hai A đúng một lần. Giữ B và C. |
| Cách quan sát | [Chương trình C#](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/Observe.cs) ghi trạng thái API, giỏ và cache. Muốn đo lại, chạy quy trình `capture.py` rồi `verify.py` trên bản sao đủ điều kiện. |
| Quan sát đã lưu | Hàng `merge` chuyển từ `202 Pending` sang `200 Failed`. Giỏ và cache đều có A × 5, B × 1, C × 4. |
| Kết luận và giới hạn | Bằng chứng hỗ trợ nhánh gộp giỏ trên bản vá đó. Chưa đủ để kết luận về mọi nhánh AC2 hay bản mã hiện tại. |

Lưu cách kiểm tra dùng lại ở [luồng onboarding](../../../docs-harness/onboarding/README.md). Ticket lưu kết quả, nguồn, phiên bản mã, các thay đổi chưa commit có liên quan và giới hạn. Nếu thiếu công cụ hoặc đầu vào đã đổi, ghi rõ điều chưa xác minh và phép kiểm tra cần chạy lại. Một quyết định miễn kiểm tra cần được ghi riêng.

## Các nghiên cứu cho kết quả khác nhau tùy phép đo

- [Mehta, tháng 9/2026](https://arxiv.org/pdf/2608.28795v2#page=13) ghi nhận 166/192 ứng dụng web khởi động được khi Agent thiếu công cụ kiểm tra. Khi có phép kiểm tra khởi động, kết quả là 191/192. [Trung vị token](https://arxiv.org/pdf/2608.28795v2#page=15) tương ứng là 262 nghìn và 214 nghìn. Ứng dụng vẫn có thể lỗi ở lần gọi API đầu tiên.
- [Evaluating AGENTS.md](https://arxiv.org/html/2602.11988v3) ghi nhận chi phí suy luận trung bình tăng 20% và 23% trên hai bộ bài khi thêm tệp ngữ cảnh do model tạo. Nghiên cứu chưa cho thấy mức cải thiện có ý nghĩa thống kê về tỷ lệ giải được bài.
- [SkillsBench](https://arxiv.org/html/2602.12670v4) ghi nhận skill được tuyển chọn nâng tỷ lệ hoàn thành từ 33,9% lên 50,5%. [SWE-Skills-Bench](https://arxiv.org/html/2603.15401v2) đo tỷ lệ phép kiểm tra đạt, từ 76,6% lên 76,9%. Hai thước đo có mẫu số khác nhau. [Ghi chú nghiên cứu](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/evidence.md) tách phạm vi từng bài.

Con số 11.000 PR trong một tháng và tỷ lệ hoàn tác khoảng 0,5% là [kết quả Lauren tự báo cáo cho một giai đoạn](https://ai.engineer/code/2026/talks/lauren-tan). Tỷ lệ hoàn tác không bao gồm hết lỗi sửa trong bản vá tiếp theo. Với Harness, nên đo số lỗi tái hiện đúng, số báo nhầm và chi phí cho mỗi ticket có kết luận đúng.

## Có thể thử ngay trong cấu trúc hiện có khi được duyệt

Mình đã đọc [pstack 0.15.51](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/.cursor-plugin/plugin.json) tại `aa9d1df`. Plugin của Lauren có [giấy phép MIT](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/LICENSE). Base từng [chuyển một phần blast-radius](../../../harness-improvements/1205-restore-blast-radius-skill.md). Lần này có thể mượn ý tưởng từ [cách tạo bản đồ tính năng](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/create-verification-skill/SKILL.md) và [cách phát hiện hướng dẫn đã cũ](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/maintain-verification-skill/SKILL.md).

| Ưu tiên đề xuất | Thay đổi nhỏ nhất đáng thử | Điều kiện để tiếp tục |
| --- | --- | --- |
| 1. Đo tác dụng của cách tra cứu theo luồng | Với cùng một yêu cầu, cho một nhóm dùng Base hiện tại, nhóm kia có thêm một đường dẫn theo tên tính năng tới dữ liệu mẫu, lệnh đã rà soát và kết quả cần đối chiếu. Giữ nguyên quyền và công cụ. | Agent tìm được bằng chứng đúng, tái hiện được lỗi và tránh báo nhầm. |
| 2. Tận dụng bằng chứng cũ | Nếu bước 1 có ích, thử đối chiếu đường dẫn, phiên bản đầu vào và AC của riêng những quan sát có cấu trúc. Tái sử dụng Registry cho yêu cầu đã đăng ký. | Phát hiện bằng chứng sai phiên bản, thiếu hoặc gán nhầm AC. Ticket cũ vẫn đọc được. Không thực thi lệnh lấy từ Markdown. |
| 3. Loại lỗi lặp lại ở nguồn | Với lỗi gặp lại, ưu tiên sửa API hoặc tái sử dụng kiểm tra tĩnh của dự án. Nếu chỉ còn chỉ dẫn cho Agent, thử bỏ riêng chỉ dẫn đó và chấm lại. | Phép kiểm tra bắt được lỗi cũ, chấp nhận trường hợp đúng và không cản quyền của người dùng. |

**Cách thử bước 1.** Dành tối đa một buổi trên các bản sao YGZ biệt lập. Đề xuất ban đầu là hai bản vá ẩn nhãn, một bản đối chứng sai và một bản đã đạt bộ chấm. Mỗi nhánh đọc từng bản vá trong một phiên mới, xáo thứ tự. Giữ kín đáp án, cùng model, công cụ, thời hạn và quyền. Chỉ nhóm thử nghiệm có thêm chỉ dẫn tra cứu ngắn. Dùng [bộ chấm hiện tại](../../../.agents/skills/improve-harness/references/replay-scoring.md) với dữ liệu do người rà soát đối chiếu. Công cụ coi trích dẫn là nhãn nên phải xem bằng chứng gốc.

**Ví dụ về đường dẫn cho nhóm thử nghiệm.** Khi cần kiểm tra “chia tiền giảm cho từng dòng”, mở [cách gọi bộ quan sát](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md#local-observation). Từ bản sao đã chuẩn bị, dùng `python -I trial.py probe` cho [giỏ mẫu](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/public.json). So sánh số xu của từng dòng với kết quả tính riêng từ AC. Kiểm tra cả thứ tự phân bổ khi phần dư bằng nhau. Dẫn bản ghi tương ứng trong `scratch/` và nêu điều chưa thử.

[Lệnh này](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/trial.py) cần mã Shared, .NET, `local.json` và nguồn NuGet cục bộ như trong thí nghiệm. Nó biên dịch mã C# trong thư mục tạm và ghi đầu ra. Không chạy trực tiếp từ thư mục báo cáo. Cả hai nhóm đều có cùng bộ quan sát và tài liệu công khai. Giữ [bộ chấm kín](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/score.py) cùng kết quả cũ ngoài tầm đọc của Agent.

- Với bản sai, yêu cầu đầu vào tái hiện được, kỳ vọng tính độc lập và quan sát từ C#. Với bản đạt, kiểm tra từng báo lỗi bằng cách tái hiện. Lỗi mới có bằng chứng phải được xem xét.
- Giữ mọi lượt lỗi hoặc hết giờ. Ghi Agent có mở, sử dụng hướng dẫn hay không, thời gian tới kết luận đúng và token cả phiên nếu đo được.
- Chỉ mở rộng khi nhóm có hướng dẫn phát hiện thêm lỗi đúng mà không tăng báo nhầm, hoặc cùng độ chính xác với chi phí đo được thấp hơn. Nếu chưa có lợi ích đo được, thiếu dữ liệu hoặc lộ đáp án, giữ nguyên Base. Cần lặp lại trên lỗi chưa từng dùng trước khi đưa vào mặc định.

Đây là phép thử cách tra cứu. [Giai đoạn 13](../../formal-methods-skills-research/ROADMAP.md) so sánh hiệu quả của Formal Methods và vẫn tạm dừng. Ở [giai đoạn 12](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md), cả sáu bản nháp đều đạt 2.354 ca. Trung vị rà soát tăng từ 86,3 lên 167,7 giây khi thêm SMT. Lượt đó có thêm phản ví dụ nhưng không đo được lợi ích sửa thêm lỗi.

### Giữ việc dùng chung công cụ tách khỏi cấu hình cá nhân

- Dùng lệnh dự án chạy được từ terminal. [Bộ chấm](../../../.agents/skills/improve-harness/references/replay-scoring.md) nhận kết quả từ Claude Code, Codex, OpenCode và Antigravity nếu cùng định dạng. Trình chạy tự động đi kèm dùng Claude CLI. Chưa thử trực tiếp bốn nền tảng.
- Giữ thông tin theo luồng trong thư mục con của `docs-harness/onboarding/` và theo ticket trong workspace riêng. [Kế hoạch đồng bộ](../../../.agents/skills/harness-retro/scripts/sync_guard.py) bảo vệ các bản ghi dự án này. [Registry cá nhân](../../../docs-harness/formal-verification/README.md#consumer-setup) vẫn nằm ở `docs-harness/formal-verification/local/` khi đã khởi tạo. Không gửi dữ liệu thật ra ngoài.
- Phương án trên không thêm tệp bắt buộc đầu phiên. [Đo lại trên Windows](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/observations.md) cho 24.505–37.327 ký tự khi mô phỏng ba cấu hình tra cứu. Đây là số ký tự, chưa quy đổi thành token. [#146](../../../harness-improvements/1210-proof-rules-from-100x-in-075.md) cho thấy một hướng dẫn có thể trùng với hành vi sẵn có hoặc không được đọc. Chỉ thử thu gọn từng chỉ dẫn tùy chọn sau đánh giá. Giữ [#009](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) và [#058](../../../docs-harness/project-constraints/1115-unit-test-authority.md) khi cân nhắc ý tưởng từ [no-prose](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/no-prose/SKILL.md).

## Kết luận

**Borrow.** Nên thử trên một ticket có cả bản đúng và bản sai trước khi tạo thêm skill, thay đổi checker hay tích hợp CI. Kết quả đáng giữ là Agent chỉ ra được hành vi sai, tái hiện được nó và cho người dùng đủ bằng chứng để quyết định.

[Ghi chú nguồn](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/sources.md) · [Nghiên cứu thực nghiệm](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/evidence.md) · [Đối chiếu Harness](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/fit.md) · [Số đo và cách tính](../research_notes/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets/observations.md)
