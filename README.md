# Base Harness Repository 2.2.0

Xem [thay đổi và lưu ý nâng cấp 2.2.0](CHANGELOG.md#220--2026-12-22).

`docs-harness/` là context của repo dành cho AI agent: nguồn bằng chứng, quy tắc
làm việc, kế hoạch, ticket và quy tắc nghiệp vụ cần giữ. Bắt đầu từ
[AGENTS.md](AGENTS.md), rồi [INDEX.md](docs-harness/INDEX.md).

Mở [lịch sử Deep Research và R&D](research-history/README.md) để xem model từng lượt và hướng dẫn review bằng Claude Code.
Xem [các phép đo đối chứng](benchmarks/README.md) để kiểm tra dữ liệu và cách đo.

Xem [Triết lý thiết kế Harness](docs/PHILOSOPHY.md) để biết khi nào agent
nên tra mục lục (Top-Down), tìm trực tiếp từ nguồn (Bottom-Up) hoặc dùng công cụ kiểm chứng.

## Nguồn quy tắc

| Nội dung | Nguồn chính |
| --- | --- |
| Vai trò phiên và quyền theo task | [0822-user-authority-operation-gate.md](docs-harness/harness-constraints/0822-user-authority-operation-gate.md) và [1120-session-role-and-judgment.md](docs-harness/harness-constraints/1120-session-role-and-judgment.md) |
| Nạp context liên quan và routing | [INDEX.md](docs-harness/INDEX.md) |
| Quy tắc của project, đọc ở mỗi phiên | [project-constraints/README.md](docs-harness/project-constraints/README.md) |
| Thực thi và bằng chứng hoàn tất | [1120-work-shape-proof-completion.md](docs-harness/harness-constraints/1120-work-shape-proof-completion.md) |
| Kế hoạch qua nhiều phiên | [plans/README.md](docs-harness/plans/README.md) |
| Quy tắc nghiệp vụ của dự án đã được kiểm | [business-verification/README.md](docs-harness/business-verification/README.md) |
| Dò commit và quyết định trong ticket làm quy tắc bị lệch | [Kiểm tra bằng `--business`](docs-harness/business-verification/README.md#drift) |
| Ticket và artifact theo nhu cầu | [tickets/README.md](docs-harness/tickets/README.md) |
| Đối chiếu AC và câu hỏi giữa báo cáo PRD, HTML và DoD | [Kiểm tra bằng `--prd`](docs-harness/tickets/README.md#prd-report-consistency) |
| Template, ID và metadata | [templates/README.md](docs-harness/templates/README.md) |
| Khởi tạo Harness tối thiểu trong repo mới | [`$init-harness-repo`](.agents/skills/init-harness-repo/SKILL.md) hỏi bốn câu, cho xem trước rồi tạo và kiểm tra các tệp. Hướng dẫn riêng theo model đặt trong `layers/layer-1/agents/`. |
| Đánh giá Agent theo cùng tiêu chí trên nhiều nền tảng | [Chấm kết quả chạy thử](.agents/skills/improve-harness/references/replay-scoring.md) từ dữ liệu cục bộ, không cần gọi lại model. |
| Tự kiểm tra Harness | [1120-work-shape-proof-completion.md](docs-harness/harness-constraints/1120-work-shape-proof-completion.md) |

## Agent chọn tài liệu như thế nào?

Trong Base Harness, agent thực hiện [các bước đầu phiên](docs-harness/INDEX.md#session-retrieval)
cho cả câu hỏi ngắn. Agent đọc quyền hạn, vai trò, quy tắc dự án và
hướng dẫn áp dụng cho nền tảng, model và công việc. Công cụ trả về
phong cách trò chuyện đã chọn và thông tin tóm tắt của plan, ticket đang mở.

Ví dụ, để xem danh sách đọc cho một yêu cầu sửa code trên Claude Code,
chạy từ thư mục gốc với đúng mã model và mức effort mà môi trường cung cấp.

```sh
python -I -B .agents/skills/harness-check/scripts/harness_check.py --quick --session --model claude-opus-5-5 --host claude --intent coding
```

Agent chọn `--intent coding` khi sửa code và `--intent prd-research` khi
nghiên cứu PRD. Có thể dùng cả hai hoặc bỏ cả hai. Khi nhiệm vụ đổi giữa
phiên, agent đọc hướng dẫn tương ứng trước khi làm. Các cờ chỉ chọn tài
liệu, không cấp quyền. Thêm [`--json`](.agents/skills/harness-check/references/json-output.md)
để kiểm tra danh sách này bằng chương trình.

Harness tối thiểu mới tạo dùng file định tuyến do bạn chọn và hướng dẫn
trong `layers/README.md`. Lệnh trên cần bộ công cụ của Base Harness.

Quyền đã cấp được giữ trong task. Yêu cầu triển khai bao gồm sửa cục bộ và kiểm
tra phù hợp, trong giới hạn của project constraints. Review vẫn chỉ đọc.
Deploy, thao tác dữ liệu thật, external writes và commit/push có ranh giới riêng
theo `0822-user-authority-operation-gate.md`.

Mỗi ticket có ticket.md và thư mục decision/; inventory và manifest có khi cần. Onboarding
tạo bằng chứng theo từng flow. Quy tắc nghiệp vụ chỉ được giữ hoặc cập nhật khi
User đồng ý.

`docs/` chứa tài liệu team. Agent có thể đọc nguồn liên quan đến task qua
routing hoặc dependency; không tự bootstrap tài liệu team.

## Skills và kiểm tra

Để [đối chiếu báo cáo với PDF](.agents/skills/prd-research/references/pdf-evidence.md),
chạy `prd_evidence.py` trong môi trường Python có `pypdf` và `pdfplumber`.
MarkItDown là tùy chọn để tìm kiếm văn bản. Nếu thiếu thư viện, hãy kiểm tra
thủ công trên PDF và ghi rõ phần chưa xác minh.

Phiên chính mặc định là Bale, giữ model hiện tại và tự làm việc nhỏ. Worker
có vai trò riêng từ lúc khởi chạy, thực hiện phạm vi được giao và trả bằng
chứng cho coordinator theo `docs-harness/harness-constraints/1120-session-role-and-judgment.md`.

Các skill nằm trong `.agents/skills/`. Chỉ dùng workflow phù hợp; goal shaping,
ticket intake và tool selection không phải bước bắt
buộc của mọi task. Cải tiến Harness cần một yêu cầu có phạm vi và bằng chứng.

Agent tự kiểm tra cấu trúc, route, metadata, link và diff theo `docs-harness/harness-constraints/1120-work-shape-proof-completion.md`; bằng chứng hành vi vẫn phải được báo cáo riêng khi
có thể thực hiện.

Global Git excludes có thể chứa `docs-harness/` để giữ context cá nhân khỏi
consumer repo. Quy tắc ignore không untrack các file đã được quản lý trong base
repo này. Kiểm tra Git khi cần lưu resource mới; không tự force-add hoặc commit.

## Lập kế hoạch đồng bộ Harness

Từ thư mục gốc của Base Harness, thay đường dẫn ví dụ bằng Consumer Repo của bạn.

```powershell
python -I .agents/skills/harness-retro/scripts/sync_guard.py "E:\du-an\consumer" --plan .
```

Bạn cũng có thể yêu cầu `$harness-retro Lập kế hoạch đồng bộ từ Base Harness sang E:\du-an\consumer`.
Công cụ đề xuất tệp cần sao chép, ghép thay đổi, giữ nguyên hoặc xử lý xung đột.
Lệnh chỉ đọc. Dùng công cụ của bản đích để giữ nguyên dữ liệu kiểm chứng
cá nhân và hai danh sách kế hoạch của Consumer. Chỉ cập nhật
`docs-harness/.base-revision` sau khi nghiệm thu bản cài thực tế.
Nếu chưa biết phiên bản đã đồng bộ, công cụ sẽ báo xung đột cho tệp có sẵn
với nội dung khác. Xem [cách chọn mốc so sánh và giới hạn phạm vi](.agents/skills/harness-retro/LOOP.md#preview-a-sync).

## Kiểm chứng hành vi thực tế

Dùng [`$runtime-verification`](.agents/skills/runtime-verification/SKILL.md)
khi kết luận phụ thuộc vào cấu hình hoặc dữ liệu sau khi chạy chương trình.

> $runtime-verification Kiểm tra trên dữ liệu giả xem giao cùng đơn hai lần có trừ kho hai lần không. Đối chiếu tồn kho trước và sau.

Agent có thể dùng lệnh sẵn có của dự án. Nếu cần giữ kết quả để kiểm tra
lại, xem [cách lưu và đọc bằng chứng](docs-harness/runtime-verification/README.md).
Dữ liệu riêng nằm ở `docs-harness/runtime-verification/local/` của từng
Consumer. Không cần khởi tạo Formal Registry. Lệnh `replay` chấm lại dữ liệu
đã lưu. Muốn quan sát hành vi sau khi sửa, cần chạy lại chương trình.

## Dùng Formal Methods trong công việc

Với thay đổi đơn giản, hãy chạy kiểm tra thông thường của dự án. Khi một
quy tắc có thể sai ở tổ hợp khó thấy, hãy nêu điều cần bảo đảm và đưa
mã hoặc quy trình liên quan cho [`$formal-verification`](.agents/skills/formal-verification/SKILL.md).
Skill sẽ chọn phương pháp phù hợp. Nếu chỉ gọi tên skill, bạn sẽ nhận
được câu hỏi hướng dẫn.

Ví dụ khi kiểm tra mã, bạn có thể yêu cầu
`$formal-verification Tìm giỏ hàng khiến tổng giảm từng dòng lệch tổng giảm của giỏ. Đối chiếu với hàm tính giá.`

| Câu hỏi | Phương pháp phù hợp | Công cụ khi chạy |
|---|---|---|
| Có tổ hợp đầu vào nào vi phạm quy tắc không? | [Z3](.agents/skills/z3-constraints/SKILL.md) cho quyền hoặc [phép tính nghiệp vụ](.agents/skills/z3-constraints/references/project-rules.md) | Z3 (`Z3_EXE`), có thể đối chiếu cvc5 (`CVC5_EXE`) |
| Sau khi cấp lại quyền, Worker có thể dùng lệnh cũ không? | [TLA+](.agents/skills/tla-workflows/references/model-checking.md) cho thứ tự sự kiện | Java và TLC (`TLA2TOOLS_JAR`) |
| Một tính chất có đúng với mọi đầu vào thỏa giả thiết không? | [Lean](.agents/skills/lean-proofs/references/proving.md) cho định lý | Lean 4 (`LEAN_EXE`) |
| Thuật toán có khớp với đặc tả độc lập không? | [Rocq](.agents/skills/rocq-proofs/references/proving.md) cho chứng minh và đối chiếu thực thi | Rocq (`ROCQ`) |

Chỉ cần công cụ của phương pháp đã chọn. Nếu công cụ nằm ngoài `PATH`,
dùng biến môi trường tương ứng hoặc chỉ định đường dẫn theo hướng dẫn.

Khi [giải ticket](.agents/skills/ticket-solving/SKILL.md) hoặc
[cải tiến Harness](.agents/skills/improve-harness/SKILL.md), Agent áp dụng cùng
[cách chọn kiểm tra](docs-harness/formal-verification/README.md#working-with-a-claim)
cho phần liên quan. Kết luận về mã phải nêu hành vi đã quan sát và
phạm vi còn thiếu. Một trạng thái Registry sạch chỉ bao phủ các mục đã đăng ký.

Để xem kết quả **đã ghi**, yêu cầu `$harness-check Báo cáo trạng thái kiểm chứng hình thức`.
Bạn cũng có thể chạy lệnh sau từ thư mục gốc với Python 3.9 trở lên.
Lệnh này chỉ đọc và không chạy bộ giải.

```text
python -I .agents/skills/harness-check/scripts/harness_check.py --formal --full
```

### Registry cá nhân trong Consumer Repo

Mỗi bản làm việc lưu Registry, mô hình và bằng chứng ở
`docs-harness/formal-verification/local/`. Khi cần lưu kết quả lần đầu,
yêu cầu `$formal-verification Khởi tạo Registry cá nhân cho dự án này`.
Nếu đã có thư mục `formal-verification/` ở gốc, hãy yêu cầu chuyển dữ liệu cũ.
Xem [các lệnh khởi tạo và chuyển dữ liệu](docs-harness/formal-verification/README.md#consumer-setup).

Khi đã đăng ký phép kiểm tra, bạn có thể yêu cầu
`$formal-verification Chạy lại example.split và lưu bằng chứng vào Registry cá nhân.`
Thay `example.split` bằng mã trong báo cáo `--formal --full`.
Agent sẽ [ghi lại lần chạy, đối chiếu kết quả và xem trước thay đổi](docs-harness/formal-verification/README.md#register-or-reverify-a-check).
Registry tự tính các mã băm. Chỉ `--write` mới cập nhật kết quả đã lưu.

Thư mục `local/` có quy tắc bỏ qua Git riêng. Trong
`docs-harness/formal-verification/`, quy trình đồng bộ chỉ cập nhật
`README.md` dùng chung. Dòng `formal-git` cảnh báo tệp Git đã theo dõi
hoặc có thể thêm vào Git. Khi chuyển dữ liệu, bản gốc vẫn còn nguyên.
Hãy sao lưu riêng `local/` trước khi xóa hoặc thay bản làm việc.

[Tổng kết nghiên cứu và lộ trình đã đóng](R&D/formal-methods-skills-research/README.md).
