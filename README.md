# Base Harness Repository

`docs-harness/` là context của repo dành cho AI agent: nguồn bằng chứng, quy tắc
làm việc, kế hoạch, ticket và kiến thức domain. Bắt đầu từ
[AGENTS.md](AGENTS.md), rồi [INDEX.md](docs-harness/INDEX.md).

## Triết lý thiết kế

> càng đẩy nhiều thứ từ chỗ agent tự đoán sang công cụ kiểm chứng tất định, kết quả càng đều, tiết kiệm token và không bị khoá vào vendor nào

Khi [cải tiến Harness](.agents/skills/improve-harness/SKILL.md), hãy ưu tiên
phép kiểm tra có thể dùng lại khi đổi nhà cung cấp AI. Ví dụ,
[`harness_check.py --quick`](.agents/skills/harness-check/scripts/harness_check.py)
đối chiếu cây thư mục trong `INDEX.md` với các thư mục thực tế.
Nếu công cụ báo thiếu một thư mục, agent xem diff để phân biệt việc đổi tên
có chủ đích với việc xóa nhầm. Nếu vẫn chưa rõ, agent hỏi người dùng.

## Nguồn quy tắc

| Nội dung | Nguồn chính |
| --- | --- |
| Vai trò phiên và quyền theo task | [0822-user-authority-operation-gate.md](docs-harness/harness-constraints/0822-user-authority-operation-gate.md) và [1120-session-role-and-judgment.md](docs-harness/harness-constraints/1120-session-role-and-judgment.md) |
| Nạp context liên quan và routing | [INDEX.md](docs-harness/INDEX.md) |
| Quy tắc của project, đọc ở mỗi phiên | [project-constraints/README.md](docs-harness/project-constraints/README.md) |
| Thực thi và bằng chứng hoàn tất | [1120-work-shape-proof-completion.md](docs-harness/harness-constraints/1120-work-shape-proof-completion.md) |
| Kế hoạch qua nhiều phiên | [plans/README.md](docs-harness/plans/README.md) |
| Domain capture, confirmation, freshness | [domain/README.md](docs-harness/domain/README.md) |
| Ticket và artifact theo nhu cầu | [tickets/README.md](docs-harness/tickets/README.md) |
| Template, ID và metadata | [templates/README.md](docs-harness/templates/README.md) |
| Tự kiểm tra Harness | [1120-work-shape-proof-completion.md](docs-harness/harness-constraints/1120-work-shape-proof-completion.md) |

Ở đầu phiên, agent đọc hai constraint task authority và session role, project constraints, persona và thông tin
định danh/trạng thái của công việc đang mở, sau đó chỉ nạp nội dung liên quan.
Quyền đã cấp được giữ trong task; yêu cầu triển khai bao gồm sửa cục bộ và kiểm
tra phù hợp, trong giới hạn của project constraints. Review vẫn chỉ đọc.
Deploy, thao tác dữ liệu thật, external writes và commit/push có ranh giới riêng
theo `0822-user-authority-operation-gate.md`.

Mỗi ticket có ticket.md và thư mục decision/; inventory và manifest có khi cần. Onboarding
tạo bằng chứng theo từng flow và có thể tổng hợp domain UNCERTAIN. Việc xác nhận
thành CONFIRMED vẫn thuộc User.

`docs/` chứa tài liệu team. Agent có thể đọc nguồn liên quan đến task qua
routing hoặc dependency; không tự bootstrap tài liệu team.

## Skills và kiểm tra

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

Thư mục `local/` có quy tắc bỏ qua Git riêng. Trong
`docs-harness/formal-verification/`, quy trình đồng bộ chỉ cập nhật
`README.md` dùng chung. Dòng `formal-git` cảnh báo tệp Git đã theo dõi
hoặc có thể thêm vào Git. Khi chuyển dữ liệu, bản gốc vẫn còn nguyên.
Hãy sao lưu riêng `local/` trước khi xóa hoặc thay bản làm việc.

[Tổng kết nghiên cứu và lộ trình tạm dừng](R&D/formal-methods-skills-research/README.md).
