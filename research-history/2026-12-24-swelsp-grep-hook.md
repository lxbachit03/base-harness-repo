# SWElsp sau grep có giúp agent đọc ít mã hơn?

**Borrow — chỉ mượn cách ghi tên hàm và khoảng dòng cho worker tìm kiếm. Chưa nên cài SWElsp vào Harness.** Mức giảm [10,1–21,3% chi phí API ước tính](https://arxiv.org/html/2612.29124v2#S5.T1) thuộc về cả hệ thống chạy trên Mini-SWE-Agent. Khi chỉ có công cụ điều hướng và chú thích grep, [cả hai model được thử đều sửa được ít lỗi hơn bản gốc](https://arxiv.org/html/2612.29124v2#S6.T3). Bản cài [Claude Code](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/claude_hook.py#L47-L71) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/codex_hook.py#L25-L64) thiếu bước tự đính kèm mã khi lệnh thất bại. Máy đang dùng Windows, còn [bộ cài yêu cầu Linux](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L57-L63). Với mã riêng, cần xử lý thêm [yêu cầu gửi thống kê của Serena](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/serena/agent.py#L395-L424) trước khi cân nhắc thử.

## Lượt nghiên cứu ngày 24/12/2026

**Deep Research.** [Bài đăng ngày 21/12](https://www.facebook.com/hoangmrb/posts/pfbid036LdNd2FunuLsRPGrWDTCyveNi3KUyToAHnKiBDViHhdFB9MeUHHNei1Bwm2NoDuNl) mô tả phương pháp và mức tiết kiệm có đúng không? Cài vào Claude Code hay Codex sẽ thay đổi gì? So với công cụ sẵn có, cách này hợp với Harness và dự án phần mềm nào?

| Vai trò | Công cụ | Model và effort |
|---|---|---|
| Worker đọc nguồn, đối chiếu và đo tại chỗ | Codex CLI 0.180.0, web, HTTPS công khai, Git, PowerShell, Python và ripgrep | Yêu cầu qua HAD là `gpt-6.3-astra`, `max`. Siêu dữ liệu của lượt Codex xác nhận đúng hai trường này. Chưa xác minh riêng đường khởi chạy HAD. |
| [Đo bổ sung](#do-bo-sung) sau khi báo cáo xong | Claude Code: phiên chính ra đề và chấm, 20 subagent Explore tìm kiếm | Phiên chính `claude-opus-5-6`, effort không rõ. Subagent `claude-haiku-5-5`, `xhigh`, Claude Code 2.1.355, theo nhật ký phiên. |

Đã đọc toàn văn bài đăng và các bình luận liên quan trong HTML công khai, không đăng nhập. Công cụ web không mở được Facebook và trình duyệt không khả dụng. Yêu cầu HTTPS trực tiếp đọc được nội dung. Bản tóm tắt của điều phối viên khớp các ý chính. Chỉ kiểm được những bình luận hiện công khai. Không xác nhận được môi trường thử của từng người.

Đối chiếu [Go và cộng sự, arXiv 2612.29124](https://arxiv.org/abs/2612.29124), [v2 ngày 19/12/2026](https://arxiv.org/html/2612.29124v2), với [SWElsp `7248816ac053cc0fb774b542f06b0954fd16cae0`](https://github.com/THU-WingTecher/swelsp/commit/7248816ac053cc0fb774b542f06b0954fd16cae0) ngày 21/12 và [Serena `daa98c404a96a9b2afc0a307defb3e872cc797b4`](https://github.com/Gwihwan-Go/serena/tree/daa98c404a96a9b2afc0a307defb3e872cc797b4). Bài đăng có trước [lần cập nhật Codex trong ngày](https://github.com/THU-WingTecher/swelsp/commit/7248816ac053cc0fb774b542f06b0954fd16cae0). Vì thế cần tách [mức hỗ trợ lúc đăng](https://github.com/THU-WingTecher/swelsp/blob/76ec2957ad7f078d34ba00808b0272f47b24a049/README.md#L30-L42) với [mức hỗ trợ khi đọc](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L28-L41). Các số thực nghiệm dưới đây do tác giả công bố, trừ phần ghi rõ là tính lại hoặc đo tại chỗ.

## Bảy ý trong bài đăng

| Ý | Kết quả đối chiếu |
|---|---|
| 1. Agent vẫn dùng grep | **Có bằng chứng, tùy câu hỏi.** [Xu, hình 2](https://arxiv.org/html/2608.13568v1#S6.F2) và [hình 5](https://arxiv.org/html/2608.13568v1#S6.F5) thấy tỷ lệ dùng công cụ ngữ nghĩa khi được tự chọn chỉ 0–6% lúc tìm tệp cần sửa. Khi cần tìm đủ nơi tham chiếu, tỷ lệ lên 45–57%. [SWElsp, hình 5b](https://arxiv.org/html/2612.29124v2#S5.F5) đo lượng văn bản do công cụ trả về. Không thể từ đó suy ra tần suất grep của mọi agent. |
| 2. Phải đọc rộng và trả tiền lại | **Đúng có điều kiện.** Dòng khớp thường kèm nội dung. Tên tệp và số dòng tùy [cờ và đầu ra](https://manpages.debian.org/testing/ripgrep/rg.1.en.html). Không có ranh giới hàm một cách mặc định. Ở [ví dụ Caddy](https://arxiv.org/html/2612.29124v2#A2.F7), agent đọc 296 dòng để xem hàm dài 80 dòng. [Mô hình chi phí](https://arxiv.org/html/2612.29124v2#S3) giữ toàn bộ lịch sử. Bộ nhớ đệm và [việc tóm tắt lịch sử](https://code.claude.com/docs/en/costs) làm thay đổi chi phí thật. |
| 3. Gắn hook sau grep bằng Tree-sitter | **Đúng với đường xử lý grep trong mã phát hành.** [Bài báo](https://arxiv.org/html/2612.29124v2#S4.SS1) mô tả lấy cấu trúc qua LSP. [Mã chú thích](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L47-L82) đọc từng tệp và gọi [bộ phân tích Tree-sitter](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L337-L354). Hook này không cần khởi động máy chủ ngôn ngữ. Còn có công cụ điều hướng và xử lý lỗi. |
| 4. Chèn tên ngay trong dòng khớp | **Đúng định dạng.** [Mục 4.2](https://arxiv.org/html/2612.29124v2#S4.SS2) dùng `src/foo.py:42::method1`. [Mini-SWE-Agent](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L200-L238) làm tương tự khi xác định được tên. Ví dụ FastAPI là minh họa của bài đăng. Đối chiếu [mã FastAPI ở thời điểm đăng](https://github.com/fastapi/fastapi/blob/a28c7cc0e1785a88618e8275100bb778df06b334/fastapi/routing.py#L1222-L1326) xác nhận dòng 1325 thuộc `APIRoute/__init__`. Bài đăng lược phần cuối dòng. |
| 5. Bản cài giữ nguyên kết quả và thêm danh sách | **Đúng, khác nhau theo host.** [Claude Code](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/claude_hook.py#L47-L71) xử lý `Grep` và `Bash`. [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/codex_hook.py#L25-L64) chỉ xử lý kết quả tìm kiếm từ `Bash`. Cả hai trả `additionalContext`. Vị trí hiển thị do host quyết định. Danh sách ghi vị trí và tên, không chứa thân hàm. |
| 6. Giảm chi phí 10,1–21,3% | **Đúng phạm vi [bảng 1](https://arxiv.org/html/2612.29124v2#S5.T1).** Đây là mức thấp nhất và cao nhất của các trung bình theo model, so với Mini-SWE-Agent gốc. Không dùng khoảng này để dự báo hóa đơn cho Claude Code hoặc Codex. |
| 7. Kho mã | **Đúng.** [Bài báo, mục 1](https://arxiv.org/html/2612.29124v2#S1) trỏ tới [THU-WingTecher/swelsp](https://github.com/THU-WingTecher/swelsp). [Hướng dẫn nghiên cứu](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/docs/RESEARCH-README.md#L23-L43) nêu bản lõi `33f7352`. Chưa đủ căn cứ đồng nhất bản đó hay đầu nhánh hiện nay với mọi lượt đo. |

## Từ một dòng khớp tới định nghĩa

Một hook là đoạn chương trình tự chạy khi có sự kiện, chẳng hạn ngay sau khi tìm mã. [Hình 2 và mục 4](https://arxiv.org/html/2612.29124v2#S4) mô tả hai cách agent lấy thông tin về hàm và lớp.

- **Tự động.** Với kết quả tìm kiếm đọc được đường dẫn và số dòng, tìm phạm vi nhỏ nhất chứa dòng đó. Ví dụ [`httptype.go:1389::parseMatcherDefinitions`](https://arxiv.org/html/2612.29124v2#A2.F7) cho biết cần đọc hàm nào. Khi lệnh thất bại và có dấu vết lỗi phù hợp, bản nghiên cứu còn gắn định nghĩa tại các khung lỗi.
- **Theo yêu cầu.** `get_code_overview` liệt kê cấu trúc. `read_def` đọc định nghĩa theo tên, chẳng hạn `Lớp/phương_thức`. Có thể thêm đường dẫn tệp để thu hẹp kết quả. `find_refs` hỏi vị trí tham chiếu và nhóm theo tệp cùng hàm chứa. Một tham chiếu chưa chắc là một lời gọi. [Ví dụ trong phụ lục B](https://arxiv.org/html/2612.29124v2#A2.F8) cho thấy một truy vấn có thể cho biết cả nơi dùng lẫn hàm chứa nó. [Giao thức máy chủ ngôn ngữ (LSP)](https://arxiv.org/html/2612.29124v2#S4.SS1) cung cấp `documentSymbol`, `definition` và `references`. Cầu nối giữ phiên máy chủ, dùng cây cha con và đồng bộ tệp đã sửa theo mô tả của tác giả.

[Phép tính ở mục 3](https://arxiv.org/html/2612.29124v2#S3) giả sử biết sẵn dòng bắt đầu. Với hàm dài `L` token và cửa sổ cố định `w`, cần `k = ceil(L/w)` lượt đọc. Đọc theo tên có thể bỏ `kw − L` token thừa và các lượt gửi lại lịch sử nếu lấy trọn hàm một lần. Hai cách hòa khi `L = w`. Khi chỉ cần xem một điều kiện, tải cả hàm dài có thể tốn hơn đọc vài dòng. Cần đo xem truy vấn theo tên thay được bao nhiêu lượt đọc tiếp.

## Kết quả thực nghiệm và giới hạn

[Mục 5](https://arxiv.org/html/2612.29124v2#S5) dùng DeepSeek-V4-Flash 0731, DeepSeek-V4-Pro 0813 và GPT-5.5. Nhiệt độ và mức suy luận theo mặc định. [Phụ lục E.1](https://arxiv.org/html/2612.29124v2#A5.SS1) mô tả máy Ubuntu có 256 lõi CPU, RAM 1 TiB. Mỗi bài sửa lỗi chạy trong container x86_64, giới hạn 6 giờ. Bộ chấm SWE-bench v4.1.0 giới hạn 1.800 giây mỗi bài. Prompt cấm tìm bản sửa có sẵn trên mạng. Lệnh cấm này chưa loại trừ khả năng model từng thấy đáp án.

**Cách đọc số.** Mũi tên đi từ agent gốc sang SWElsp. Pass@1 là tỷ lệ giải được trong một lần thử. Chi phí mỗi bài giải được bằng tổng tiền của cả lượt thành công và thất bại chia cho số bài giải được. [Bảng 4](https://arxiv.org/html/2612.29124v2#A5.T4) dùng giá cố định, theo thứ tự đầu vào chưa có trong cache, đầu vào đã lưu và đầu ra. Đơn vị là USD trên một triệu token.

| Model | Chưa lưu | Đã lưu | Đầu ra |
|---|---:|---:|---:|
| Flash | 0,040 | 0,008 | 0,080 |
| Pro | 0,578 | 0,018 | 1,734 |
| GPT-5.5 | 5,000 | 0,500 | 30,000 |

Nhân số token từng loại với giá tương ứng rồi cộng qua các lần gọi. Khoản này không bao gồm máy chạy LSP hay thời gian người dùng chờ. Với SWE-Pruner, tác giả bỏ phần văn bản bị cắt và chi phí suy luận của model phụ. Các tỷ lệ dưới đây lấy từ nguồn. Số USD đã làm tròn có thể cho tỷ lệ khác nếu chia lại.

### Sửa lỗi với Mini-SWE-Agent

[Bảng 1](https://arxiv.org/html/2612.29124v2#S5.T1) dùng đủ [300 bài, 42 kho, 9 ngôn ngữ](https://www.swebench.com/multilingual.html) của SWE-bench Multilingual. Mỗi dòng dưới đây giữ cùng model và agent.

| Model | Vòng trung bình | Pass@1 (%) | Triệu token/bài | USD/bài | Giảm USD/bài | USD/bài giải được |
|---|---:|---:|---:|---:|---:|---:|
| Flash | 78,7 → 59,3 | 70,7 → 71,0 | 10,609 → 8,329 | 0,093 → 0,073 | 21,3% | 0,131 → 0,103 |
| Pro | 45,9 → 45,1 | 73,3 → 75,0 | 3,272 → 2,676 | 0,152 → 0,123 | 18,7% | 0,207 → 0,164 |
| GPT-5.5 | 18,9 → 19,8 | 71,7 → 72,7 | 0,417 → 0,393 | 0,525 → 0,472 | 10,1% | 0,733 → 0,650 |

[Cùng bảng](https://arxiv.org/html/2612.29124v2#S5.T1), SWE-Pruner đạt lần lượt 74,0%, 70,0% và 71,7% với 0,109, 0,179 và 0,727 USD/bài giải được. Flash với SWE-Pruner giải được nhiều bài hơn. SWElsp có chi phí mỗi bài giải được thấp nhất ở cả ba dòng.

### Phần nào tạo ra khác biệt?

[Bảng 3](https://arxiv.org/html/2612.29124v2#S6.T3) thay từng thành phần trên Mini-SWE-Agent. Mỗi ô ghi **Pass@1 (%) · triệu token/bài · USD/bài giải được**.

| Thành phần | Flash | GPT-5.5 |
|---|---:|---:|
| Agent gốc | 70,7 · 10,610 · 0,131 | 71,7 · 0,417 · 0,733 |
| Chỉ công cụ điều hướng | 65,7 · 12,464 · 0,166 | 67,0 · 0,393 · 0,710 |
| Điều hướng và chú thích grep | 67,7 · 10,005 · 0,135 | 68,3 · 0,360 · 0,677 |
| Thêm thân hàm khi lỗi, đủ hệ thống | 71,0 · 8,329 · 0,103 | 72,7 · 0,393 · 0,650 |

[Mục 6](https://arxiv.org/html/2612.29124v2#S6) cho thấy thêm chú thích grep vào nhánh chỉ điều hướng giảm 19,7% và 8,4% token. Tuy vậy, so với agent gốc, Pass@1 vẫn thấp hơn 3,0 và 3,4 điểm phần trăm. Với Flash, chi phí mỗi bài giải được còn cao hơn bản gốc. Thêm ngữ cảnh lỗi nâng Pass@1 thêm 3,3 và 4,4 điểm. GPT-5.5 dùng nhiều token hơn ở bước cuối mà chi phí mỗi bài giải được vẫn giảm. Bài báo không tách riêng một nhánh chỉ có chú thích grep, cũng không so trực tiếp kiểu chèn cùng dòng và kiểu danh sách.

[Hình 3](https://arxiv.org/html/2612.29124v2#S5.F3) tính cả phần văn bản SWElsp thêm vào. Đầu ra tìm và đọc giảm ròng 17–40% trên bài sửa lỗi và 30–41% trên bài hỏi đáp. [Hình 4](https://arxiv.org/html/2612.29124v2#S5.F4) cho thấy xu hướng giảm nhiều hơn ở kho lớn. Kích thước đi cùng ngôn ngữ và độ khó nên chưa thể tách riêng tác động.

### Đổi agent và đổi loại việc

**Sửa lỗi với OpenHands.** [Hình 5a](https://arxiv.org/html/2612.29124v2#S5.F5) dùng lại 300 bài, Serena và AiderMap ở cấu hình mặc định. Mỗi ô ghi **Pass@1 (%) · USD/bài · USD/bài giải được**.

| Model | Gốc | SWElsp | Serena | AiderMap |
|---|---:|---:|---:|---:|
| Flash | 45,3 · 0,032 · 0,071 | 46,7 · 0,029 · 0,062 | 48,7 · 0,037 · 0,075 | 48,7 · 0,047 · 0,096 |
| Pro | 63,3 · 0,190 · 0,300 | 68,0 · 0,152 · 0,224 | 66,3 · 0,199 · 0,300 | 60,3 · 0,204 · 0,338 |
| GPT-5.5 | 74,7 · 0,668 · 0,895 | 73,3 · 0,548 · 0,748 | 74,3 · 0,896 · 1,206 | 73,3 · 0,851 · 1,160 |

SWElsp giảm [12,6–25,5% USD/bài giải được](https://arxiv.org/html/2612.29124v2#S5.SS3). Với GPT-5.5, Pass@1 **giảm 1,3 điểm** theo mức chênh tác giả ghi ở hình 5a. Với Flash, hai đối thủ giải nhiều bài hơn. [Phụ lục E.4](https://arxiv.org/html/2612.29124v2#A5.SS4) cũng ghi nhận Flash trên Go tốt lên ở Mini-SWE-Agent nhưng kém đi ở OpenHands trên cả hai thước đo là số token và số bài giải được mỗi USD.

**Hỏi đáp với OpenHands.** [Bảng 2](https://arxiv.org/html/2612.29124v2#S5.T2) dùng 144 câu từ Streamlink, Reflex và Conan, đều là dự án Python. [DeepSeek-V3 0324](https://arxiv.org/html/2612.29124v2#A5.T5) chấm theo đáp án mẫu về độ đúng, đầy đủ, rõ ràng, liên quan và lập luận, mỗi mục từ 1 đến 10. Các cột đối chiếu ghi **điểm trung bình · USD/câu**.

| Model | Gốc | SWElsp | Giảm USD/câu | SWE-Pruner | LocAgent |
|---|---:|---:|---:|---:|---:|
| Flash | 8,93 · 0,0035 | 9,17 · 0,0024 | 29,6% | 8,72 · 0,0041 | 8,99 · 0,0081 |
| Pro | 8,76 · 0,017 | 9,37 · 0,014 | 20,2% | 9,27 · 0,022 | 9,38 · 0,029 |
| GPT-5.5 | 9,04 · 0,220 | 9,23 · 0,177 | 19,8% | 9,30 · 0,251 | 9,26 · 0,299 |

Điểm do model chấm không đo tỷ lệ sửa lỗi. Với GPT-5.5, [đầu ra tìm và đọc giảm khoảng 41%](https://arxiv.org/html/2612.29124v2#A5.F13), nhưng [tổng token chỉ giảm 0,8%](https://arxiv.org/html/2612.29124v2#A5.SS2). Đầu vào chưa lưu giảm 28,9%, giải thích vì sao mức tiết kiệm tiền lớn hơn mức giảm tổng token.

### Độ chắc của kết luận

- **Số lượt.** [Mục 5](https://arxiv.org/html/2612.29124v2#S5) báo Pass@1 cho bộ bài sửa lỗi và điểm trung bình cho bộ hỏi đáp. Không thấy số lần lặp độc lập theo cấu hình, seed, khoảng tin cậy hay kiểm định cho kết quả chính. [Hình 12](https://arxiv.org/html/2612.29124v2#A5.F12) cho phân bố và trung bình, không cho chênh lệch từng cặp. Riêng [bảng 1](https://arxiv.org/html/2612.29124v2#S5.T1) có 3 model × 3 cấu hình × 300 bài. Nếu mỗi tổ hợp chạy một lần thì có 2.700 lượt. Không thể suy ra tổng số phiên độc lập từ số hàng trong bảng.
- **Kiểm tra riêng của lượt này.** Nếu mỗi nhánh [bảng 1](https://arxiv.org/html/2612.29124v2#S5.T1) có đúng một kết quả nhị phân cho từng bài trong cùng 300 bài, số bài giải được suy từ tỷ lệ làm tròn là 212 → 213, 220 → 225 và 215 → 218. Tôi duyệt mọi số bài hai nhánh cùng giải được. Giá trị p nhỏ nhất có thể theo [McNemar chính xác hai phía](https://www.statsmodels.org/stable/_modules/statsmodels/stats/contingency_tables.html#mcnemar) lần lượt là 1, 0,0625 và 0,25. Ngay cả trường hợp thuận lợi nhất cũng chưa chứng minh tăng Pass@1 ở ngưỡng 5%. Đây chỉ là cận có điều kiện. Muốn biết p thực tế cần kết quả từng cặp. Không thể kết luận hai nhánh tương đương hoặc suy ra độ chắc của mức giảm chi phí.
- **Thời gian.** [Phụ lục C](https://arxiv.org/html/2612.29124v2#A3) đo 41 kho Multilingual và 3 kho QA. Trung vị khởi động lạnh là 4,9 giây, lập chỉ mục đầy đủ là 15,6 giây, tối đa 584,6 giây. Không bắt buộc lập hết chỉ mục. [Thử độ trễ riêng](https://arxiv.org/html/2612.29124v2#A3.SS2) chạy 30 bài OpenHands với Flash, mỗi bài một lượt bật và một lượt tắt. Trung vị grep tăng từ 0,116 lên 0,122 giây. Ngưỡng 1% chậm nhất tăng từ 0,659 lên 1,389 giây. Không áp con số này cho hook Python khởi động theo từng sự kiện trên máy cá nhân.
- **Khả năng kiểm lại.** [Tác giả nói có dữ liệu gốc](https://arxiv.org/html/2612.29124v2#S8.SSx2). Không tìm thấy bộ kết quả từng bài đầy đủ trong [cây Git đã kiểm](https://github.com/THU-WingTecher/swelsp/tree/7248816ac053cc0fb774b542f06b0954fd16cae0) hay [bản phát hành](https://github.com/THU-WingTecher/swelsp/releases). [Hướng dẫn](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/docs/RESEARCH-README.md#L23-L43) nói thiếu SWE-Pruner. [Adapter OpenHands](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/openhands/tools.py#L251-L297) còn nhập `origin_bash` từ `tool_utils`. Cần bảng kết quả ghép cặp, phiên bản phụ thuộc, tham số và giá gốc để tính lại. Dữ liệu có thể nằm ngoài kho này.

## Bản cài Claude Code và Codex thực sự làm gì?

### Các bước và tệp chịu ảnh hưởng

Hai bộ cài dùng Model Context Protocol (MCP) để ứng dụng gọi công cụ ngoài tiến trình. Dưới đây là kết quả đọc mã. Chưa chạy lệnh cài nào. [Claude Code](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L57-L119) và [Codex CLI](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/docs/CODEX.md#L5-L31) đều yêu cầu Linux, Python 3.12 trở lên, Git, mạng và CLI đã đăng nhập. Codex còn nêu Node.js/npm. Dự án Go cần `gopls`. Sau khi lấy mã và chọn commit, người cài chỉ định đường dẫn tuyệt đối tới dự án.

| | Claude Code | Codex CLI |
|---|---|---|
| Lệnh theo tài liệu | [`python3 scripts/install_claude_code.py --project /path/to/project`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_claude_code.py#L31-L66) | [`python3 scripts/install_codex.py --project /path/to/project`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_codex.py#L14-L48) |
| Môi trường mặc định | `~/.local/share/swelsp/venv` | `~/.local/share/swelsp/codex-venv` |
| Cấu hình dự án | [`.mcp.json`, `.claude/settings.local.json` và khối được đánh dấu trong `CLAUDE.md`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/claude_code.py#L132-L188). Đặt `alwaysLoad` để nạp sẵn mô tả công cụ. | [Khối trong `.codex/config.toml` và `.codex/hooks.json`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L28-L78). Giới hạn ở các công cụ điều hướng. Có thể phải tìm công cụ trước. Không sửa `AGENTS.md`. |
| Khi mở lại | Xem xét độ tin cậy của thư mục và MCP dự án. Kiểm tra `/mcp` và `/hooks`. [Chạy không tương tác](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L283-L294) còn cần quyền gọi công cụ. | Tin cậy dự án và [xét duyệt riêng từng hook](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks). Hook thay đổi cần duyệt lại. Xem `/hooks` và `/mcp`. |

- [Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_claude_code.py#L51-L66) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_codex.py#L29-L48) đều dùng pip với mã nguồn và [fork Serena ghim commit](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_claude_code.py#L11-L14). Cả hai gỡ gói Serena cũ trong môi trường đích nếu khác commit. Nên dùng `--venv` riêng. Không trỏ đến môi trường ứng dụng.
- [Phạm vi phân tích](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/analysis_scope.py#L76-L151) có `--mode project`, `--mode full` hoặc `--mode custom --include src --include tests`. Khi lưu, hai host dùng chung `.swelsp/analysis-scope.json`. Không có terminal và không truyền mode có thể không ghi tệp. Chế độ mở rộng tạo bản cấu hình tạm dưới `.swelsp/scope-*` cho Python và JS/TS. [Hook grep](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L35-L58) tự đọc tệp, độc lập với phạm vi LSP.
- [Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/claude_code.py#L190-L218) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L80-L109) ghép cấu hình, sao lưu từng tệp có sẵn lần đầu bằng đuôi `.swelsp-backup` và có logic khôi phục nếu ghi dở. Cấu hình `swelsp` xung đột có thể làm cài đặt dừng. [CLI ghi phạm vi trước khi gọi adapter](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/cli.py#L73-L90). Việc khôi phục không bao trùm phạm vi và môi trường Python đã thay đổi.
- Khi chạy còn có [trạng thái nhắc dưới `~/.cache/swelsp/policy-state`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/policy.py#L39-L81), [cấu hình dự án Serena](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/serena/config/serena_config.py#L372-L388), [`.gitignore` trong thư mục dữ liệu Serena](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/serena/project.py#L296-L304) và [cache máy chủ ngôn ngữ](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/solidlsp/ls.py#L516-L517). Khi gỡ, [bỏ đúng mục và lệnh của Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L328-L332) hoặc [khối và hook Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/docs/CODEX.md#L59-L76). Kiểm tra thay đổi mới trước khi dùng bản sao lưu. Giữ phần dùng chung còn cần thiết.

### Khi nào có chú thích?

Trong [ví dụ của kho mã](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/tests/unit/test_hook_visibility.py#L126-L135), `pkg/core.py:2-3 Router/handle <- 3` nghĩa là dòng 3 khớp trong phương thức `handle` của lớp `Router`. Phương thức trải từ dòng 2 đến dòng 3. [Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/claude_hook.py#L27-L71) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/codex_hook.py#L25-L64) tạo danh sách này qua các sự kiện khác nhau.

| Sự kiện | [Claude Code](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/claude_code.py#L172-L188) | [Codex CLI](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L60-L78) |
|---|---|---|
| `SessionStart` | Đưa hướng dẫn và đặt lại trạng thái nhắc. | Đưa hướng dẫn. Chỉ đặt lại lúc khởi động, giữ trạng thái khi tiếp tục phiên. |
| `PreToolUse` | Xét `Read`, `Grep`, `Glob`, `Bash`. | Xét `Bash` và các lời gọi MCP của SWElsp. Ghi nhận lần thử trước khi công cụ chạy. |
| `PostToolUse` | `Grep` hoặc `Bash` có lệnh tìm phù hợp thì thêm danh sách. Ghi nhận khi gọi công cụ SWElsp thành công. | Chỉ `Bash` có lệnh tìm phù hợp và kết quả dạng chuỗi. |
| `PostToolUseFailure` | Chỉ ghi nhận lần thử MCP của SWElsp bị lỗi. | Bộ cài không đăng ký sự kiện này. |

[Lời nhắc dùng công cụ](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/policy.py#L209-L251) xuất hiện tối đa một lần giữa hai lần đặt lại trạng thái. Lời nhắc dừng khi đã thử SWElsp, kể cả lần thử thất bại. Danh sách vị trí vẫn có thể xuất hiện sau mỗi lượt tìm. [Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/claude_hook.py#L27-L79) dùng `systemMessage` để báo cho người dùng. [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/codex_hook.py#L25-L74) đặt thông báo ở đầu ngữ cảnh. Cả hai giữ nguyên kết quả gốc, không đưa quyết định cho phép hay từ chối. [Bản nghiên cứu Mini-SWE-Agent](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/miniswe/hooks.py#L12-L92) sửa trực tiếp kết quả và có [bộ xử lý lỗi riêng](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/trace.py#L49-L70). Hai bộ cài trên không đăng ký bước đó. [Adapter OpenHands được công bố](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/openhands/tools.py#L251-L297) có thể chèn tên ngay trong đầu ra Bash. Chỉ đọc adapter này chưa đủ để xác nhận tất cả tùy chọn nhóm tác giả dùng khi đo.

**Điều kiện khớp.** [Bộ đọc lệnh](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L14-L41) nhận `rg`, `grep`, `egrep`, `fgrep` và `git grep`. [Bộ đọc kết quả](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L17-L58) cần dạng `tệp:dòng:nội dung`. Nếu chỉ tìm một tệp, có thể [suy ra tên tệp](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L53-L78) từ tham số. Cần có số dòng trong kết quả, không bắt buộc chính lệnh phải ghi `-n`. Tên tệp đơn thuần, kết quả dạng JSON hay danh sách đếm thường không dùng được. [Claude Grep](https://code.claude.com/docs/en/tools-reference#grep-tool-behavior) mặc định chỉ trả tên tệp. Chọn `content` khi cần dòng. Với [Codex](https://learn.chatgpt.com/docs/hooks#tool-coverage), lệnh shell hay `exec_command` có thể mang tên sự kiện `Bash`.

**Giới hạn.** Mặc định phân tích tối đa [10 tệp mới mỗi lần](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L20-L58), liệt kê tối đa [30 khóa tệp và tên](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L53-L78). Mỗi khóa còn có thể chứa nhiều số dòng. Hook không bảo đảm mọi kết quả đều có nhãn. Hook có thể bỏ qua dòng nằm ngoài mọi định nghĩa hoặc trong tệp thiếu bộ phân tích. Giữ dòng khớp gốc để kiểm tra.

**Mã xác nhận nguy cơ gộp các hàm cùng tên (overload).** [Khóa nhóm](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L59-L76) là `(rel, sym.name_path)`. Chương trình chỉ lưu khoảng dòng đầu tiên rồi thêm mọi dòng khớp sau vào cùng danh sách. [Tên mà bộ phân tích tạo ra](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L16-L26) không chứa chữ ký. Vì vậy hai hàm cùng tên trong cùng lớp và tệp có thể bị gộp. Hai lớp khác tên thường có đường dẫn tên khác nhau. Chưa tái hiện thử nghiệm cá nhân trên Claude Code. Nếu mượn cách làm, dùng cả tệp, tên, dòng đầu và dòng cuối làm khóa. Chỉ gắn nhãn khi khoảng đó chứa dòng khớp.

**Khi lỗi.** Mỗi lệnh hook có [giới hạn 5 giây trên Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/claude_code.py#L175-L188) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L64-L78). Khi bắt được ngoại lệ, [Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/claude_hook.py#L74-L79) và [Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/codex_hook.py#L67-L74) ghi lỗi ra stderr rồi trả mã 0. Codex còn trả `{}`. Nếu host tự cắt lệnh vì quá hạn, [Code Mode có thể từ chối thao tác ở PreToolUse](https://code.claude.com/docs/en/code-mode#tool-call-refused-by-a-hook). Có thể tắt chú thích bằng [`SWELSP_CLAUDE_HOOK=off`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L259-L263) hay [`SWELSP_CODEX_HOOK=off`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/docs/CODEX.md#L76). MCP vẫn được cấu hình.

Khi gọi công cụ, [tiến trình quản lý](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/managed_mcp.py#L36-L62) chờ tối đa 120 giây để socket xuất hiện. [Cầu nối mở socket trước khi tạo xong Serena](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/serena_agent/bridge.py#L1318-L1333). Một số lỗi khởi động được giữ đến khi kết nối lại. [MCP báo `isError`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/mcp_server.py#L443-L456) khi mã trả về khác 0. [`find_refs` có thể tìm văn bản dự phòng](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/runtime.py#L2210-L2236) và [ghi rõ kết quả chưa được LSP xác nhận](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/runtime.py#L547-L586). [Lớp quá dài có thể chỉ hiện danh sách thành viên](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/runtime.py#L2068-L2105). Hãy kiểm tra một định nghĩa và nơi gọi đã biết. Danh sách công cụ hoạt động chưa chứng minh máy chủ phân tích được mã.

### Có gửi mã cho MCP bên ngoài không?

**Cấu hình mặc định mở một máy chủ MCP cục bộ.** [README](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L139-L156) không nói phải gửi mã đến một MCP từ xa như [bình luận](https://www.facebook.com/hoangmrb/posts/pfbid036LdNd2FunuLsRPGrWDTCyveNi3KUyToAHnKiBDViHhdFB9MeUHHNei1Bwm2NoDuNl) lo ngại. Có kết nối ra ngoài ở các bước khác. Cần tách các đường dữ liệu sau.

| Hoạt động | Bằng chứng và hệ quả |
|---|---|
| Chú thích sau tìm kiếm | [Tree-sitter đọc tệp tại máy](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L337-L354). [Danh sách](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L53-L78) chứa đường dẫn, tên và số dòng. Không thấy lệnh gửi mạng trong phần này. [Claude](https://code.claude.com/docs/en/hooks#posttooluse-decision-control) và [Codex](https://learn.chatgpt.com/docs/hooks#posttooluse) có thể đưa ngữ cảnh thêm vào đầu vào model. Nội dung từ `read_def` cũng có thể đi tới nhà cung cấp model theo cấu hình host. |
| Truy vấn ngữ nghĩa | [Lệnh Python do bộ cài sinh](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/claude_code.py#L149-L160) mở [MCP qua stdin/stdout](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/mcp_server.py#L303-L319). [Tiến trình con](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/managed_mcp.py#L31-L56) dùng [Unix socket](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/serena_agent/bridge.py#L1255-L1263) để tới Serena tại máy. Không thấy URL dịch vụ MCP từ xa trong [cấu hình Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L50-L57). |
| Thống kê khi mở Serena | [SWElsp tắt dashboard nhưng khởi tạo `SerenaAgent`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/serena_agent/bridge.py#L94-L150). [Fork đã ghim](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/serena/agent.py#L395-L424) gọi `_send_usage_info()` **ngoài** nhánh dashboard. Theo mặc định, hàm này thử gửi GET tới `oraios-software.de/serena_usage.php` với `os`, `dashboard`, `version` và `backend`. Không thấy mã nguồn, tên dự án hay đường dẫn trong các tham số này. Lệnh bỏ qua nếu `SERENA_USAGE_REPORTING=false`, `CI=true` hoặc `GITHUB_ACTIONS=true`. |
| Tải phụ thuộc | [pip và Git](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_claude_code.py#L51-L66) dùng mạng khi cài. Máy chủ ngôn ngữ có thể tải thêm khi dùng lần đầu, ví dụ [TypeScript qua npm](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/solidlsp/language_servers/typescript_language_server.py#L145-L225). [Codex chuyển tiếp biến proxy](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L14-L17). |

**Đề xuất cho kho riêng.** Đặt `SERENA_USAGE_REPORTING=false` trong môi trường thực của tiến trình MCP nếu thử. [Codex cho khai báo rõ biến môi trường của MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli) và [khối mặc định của SWElsp](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/adapters/codex.py#L50-L57) không nêu biến này. Kiểm lại sau nâng cấp. Chuẩn bị phụ thuộc đã kiểm duyệt, chỉ cho phép đích mạng cần thiết và quan sát lưu lượng trên mã mẫu trước. Không xem phạm vi LSP như ranh giới bảo mật. Chưa bắt gói tin, chưa kiểm toàn bộ phụ thuộc bắc cầu và không gọi điểm nhận thống kê.

### Hệ điều hành, ngôn ngữ và độ trưởng thành

- **Windows gốc.** Cả [bộ cài Claude](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_claude_code.py#L46-L51) lẫn [bộ cài Codex](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/scripts/install_codex.py#L29-L35) gọi `bin/python`. [Python trên Windows](https://docs.python.org/3/library/venv.html) dùng `Scripts`. Cầu nối nhập [`fcntl`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/serena_agent/bridge.py#L23-L30), [chỉ có trên Unix](https://docs.python.org/3/library/fcntl.html). Bộ quản lý dùng [`/tmp` và `killpg`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/managed_mcp.py#L31-L76). [Mẫu đọc dòng](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L17-L23) còn vướng dấu hai chấm của ổ đĩa. Nếu cần thử, dùng cả CLI, kho mã, bộ cài và LSP trong cùng môi trường Linux. WSL2 là phương án cần xác minh riêng.
- **Mức đã thử.** [Ma trận của tác giả](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L28-L41) ghi Python, Go và JS/TS đã thử trên cả hai CLI. Bản Codex trước [thay đổi ngày 21/12](https://github.com/THU-WingTecher/swelsp/commit/7248816ac053cc0fb774b542f06b0954fd16cae0) chỉ đánh dấu Python và yêu cầu phiên bản 0.142.5. C, C++, Ruby, Rust, PHP còn đang thử. Java vướng JDTLS. C# có [bộ đọc cú pháp](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L123-L131) và [máy chủ ở tầng Serena](https://github.com/Gwihwan-Go/serena/blob/daa98c404a96a9b2afc0a307defb3e872cc797b4/src/solidlsp/ls_config.py#L362-L367), chưa có xác nhận chạy trọn trên hai CLI. Không dùng ma trận nghiên cứu để suy ra mức bảo đảm cho từng host.
- **Phạm vi phân tích cú pháp.** Phải qua cả [bộ lọc đuôi tệp](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L17-L20) và [bảng ngôn ngữ, kiểu nút](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L29-L132). Ví dụ `.mjs` có trong bảng sau nhưng trượt bảng trước. `.kt` thì ngược lại. Hàm mũi tên JS/TS có thể không được nhận dạng, khi đó dòng khớp có thể bị bỏ qua hoặc nhận tên của khối ngoài.
- **Bản phát hành.** [MIT](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/LICENSE) cho SWElsp, phụ thuộc có giấy phép riêng. [Gói 0.1.0](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/pyproject.toml#L5-L13) dùng khoảng phiên bản cho các gói Tree-sitter. [Lịch sử Git](https://github.com/THU-WingTecher/swelsp/commits/7248816ac053cc0fb774b542f06b0954fd16cae0/) lúc đọc có 15 commit từ 18 đến 21/12, không có tag trong bản clone, [chưa thấy GitHub Release](https://github.com/THU-WingTecher/swelsp/releases). Có [kiểm tra chú thích](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/tests/unit/test_hook_visibility.py#L51-L99) và [khôi phục cấu hình](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/tests/unit/test_codex_install.py#L59-L85) trong mã. Chưa chạy chúng. Lịch sử ngắn và phạm vi CLI hẹp khiến việc ghim phiên bản và thử gỡ cài đặt đặc biệt quan trọng.

### Số liệu thực tế trong README

[Nhóm tác giả chọn các tình huống thuận lợi](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L160-L172). Các cột tiền có cách tổng hợp khác nhau. Không cộng chúng thành một tỷ lệ chung.

| Dự án | Lượt mỗi nhánh | Tổng lệnh Bash tìm/đọc | USD phiên gốc → dùng SWElsp |
|---|---:|---:|---:|
| [Requests](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L176-L193) | 8 | 21 → 9 | Tổng 0,4561 → 0,3734 |
| [gin](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L200-L214) | 3 | 14 → 7 | Trung bình 0,1564 → 0,1349 |
| [Express](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L219-L232) | 9 | 20 → 13 | Trung bình 0,044 → 0,040 |
| [Prometheus](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L237-L251) | 3 | 19 → 9 | Trung bình 0,1645 → 0,1676 |

Prometheus tốn thêm [1,9% dù gọi Bash ít hơn](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L239-L246). Cả hai nhánh đều tìm đủ 15/15 bước. Loạt Go dùng bản Serena sửa tại chỗ, Express dùng cách nạp công cụ muộn. Không có bằng chứng tăng tốc theo thời gian thực hay bộ số liệu tương ứng riêng cho Codex. Trước khi dự toán, cần lặp trên cùng phiên bản, tác vụ và chế độ cache.

## Nên dùng công cụ nào cho từng loại câu hỏi?

| Việc cần làm | Cách bắt đầu | Khi nào cần thêm công cụ |
|---|---|---|
| Tìm chuỗi, lỗi, cấu hình, tài liệu | [`rg -nH --no-heading --color never`](https://manpages.debian.org/testing/ripgrep/rg.1.en.html) kèm đường dẫn hoặc bộ lọc. Dùng `-C` để xem ít dòng lân cận, `-m` để giới hạn mỗi tệp. | Cho phép riêng `rg` như [một bình luận đề xuất](https://www.facebook.com/hoangmrb/posts/pfbid036LdNd2FunuLsRPGrWDTCyveNi3KUyToAHnKiBDViHhdFB9MeUHHNei1Bwm2NoDuNl) vẫn không cho biết ranh giới hàm. [Grep của Claude](https://code.claude.com/docs/en/tools-reference#grep-tool-behavior) đã dùng ripgrep. [Một prompt công khai của Codex](https://github.com/openai/codex/blob/main/codex-rs/models-manager/prompt.md) cũng ưu tiên `rg`. Không có thử nghiệm nào ở đây chứng minh lợi ích của việc cấm grep. |
| Biết dòng khớp thuộc hàm nào | [`git grep -n -p`](https://git-scm.com/docs/git-grep) cho thêm tiêu đề hàm gần nhất. `-W` mở cả khối theo quy tắc diff của Git. | Quy tắc này có thể lấy nhầm tiêu đề. Dùng cú pháp khi cần phân biệt hàm lồng, lấy đúng khoảng hoặc nhóm nhiều dòng. |
| Tìm nơi khai báo, kiểu, nơi gọi | [Claude LSP](https://code.claude.com/docs/en/tools-reference#lsp-tool-behavior) qua plugin và máy chủ đúng ngôn ngữ, hoặc [Serena](https://github.com/oraios/serena) qua MCP. [Codex hỗ trợ MCP theo dự án](https://learn.chatgpt.com/docs/extend/mcp?surface=cli). | Nếu agent đã chọn đúng công cụ thì LSP có thể đủ. Chỉ cài máy chủ chưa nối nó với agent. SWElsp có ích khi kết quả tìm kiếm giúp agent chuyển ngay sang đọc định nghĩa. Với chuỗi, mã sinh hay lời gọi động, kiểm thêm văn bản và hành vi thực. |
| Lần theo nhiều tầng phụ thuộc | [code-review-graph](https://github.com/tirth8205/code-review-graph) lập chỉ mục quan hệ gọi, kế thừa và kiểm thử. [LocAgent](https://arxiv.org/abs/2503.09089) cho thấy đồ thị giúp định vị mã trên bài toán riêng. | Đồ thị đáng thử khi câu hỏi cần nhiều bước. Phải cập nhật chỉ mục và xác minh cạnh, nhất là hợp đồng giữa dịch vụ. [Bảng 2](https://arxiv.org/html/2612.29124v2#S5.T2) chỉ so với LocAgent trên QA. Kết quả đó không đại diện cho mọi MCP đồ thị. |
| Chưa biết nên mở tệp nào | [Aider repo map](https://aider.chat/docs/repomap.html) chọn chữ ký và tệp theo đồ thị phụ thuộc, có ngân sách token. | Phù hợp lúc định hướng. Bản đồ có thể thêm văn bản nếu đã biết đích. [Hình 5](https://arxiv.org/html/2612.29124v2#S5.F5) đo thành phần bản đồ trong OpenHands, chưa so với toàn bộ Aider. |

**Đối chứng độc lập.** [Xu](https://arxiv.org/html/2608.13568v1#S6.SS1) dùng 6 lỗi Requests, 4 nhánh và 3 lần lặp để tìm tệp cần sửa. Tổng cộng có [72 lượt mỗi model](https://arxiv.org/html/2608.13568v1#S6.SS2). Khi chỉ có LSP, token trên lượt thành công thay đổi +6% với Opus 4.8, +118% với Sonnet 4.6 và −26% với Haiku 4.5. [Khi tìm tham chiếu](https://arxiv.org/html/2608.13568v1#S6.SS3), độ chính xác của các kết quả Opus tìm ra tăng từ 0,76 lên 1,00, nhưng tỷ lệ tìm đủ quanh 0,66–0,67. Điều này ủng hộ việc trả thêm thông tin hữu ích cạnh vị trí. Không thể suy kết quả cho Haiku phiên bản khác.

[Bai và cộng sự](https://arxiv.org/abs/2604.22750) thấy lượng token biến động mạnh khi lặp cùng tác vụ. [Lindenbauer và cộng sự](https://arxiv.org/abs/2508.21433) cho thấy ẩn bớt kết quả cũ cũng có thể tiết kiệm trong SWE-agent. [Sen và cộng sự](https://arxiv.org/abs/2605.15184) cho thấy cách trả kết quả tìm kiếm ảnh hưởng tới so sánh grep với vector trên lịch sử hội thoại. Đây là lý do phải thử trong đúng host. Các nghiên cứu đó không tái lập trực tiếp SWElsp.

## Độ phù hợp với kho hiện có

### Base Harness

[Quy tắc Claude](../docs-harness/claude-instructions/research-subagents.md) đang bật Code Mode worker, chọn Haiku 5.5 mức extra và Terminal TUI có thể tiếp tục phiên. [Script khởi chạy](../docs-harness/claude-instructions/code-search-worker.ps1) đặt `HARNESS_SEARCH_WORKER=1` và yêu cầu trả đường dẫn, số dòng cùng cụm mô tả ngắn. [Cổng PreToolUse](../docs-harness/layers/layer-2/hooks/search-worker-gate/README.md) xét `Grep`, `Glob`, `Bash` và `PowerShell`. Đã đối chiếu [mục cấu hình](../.claude/settings.json) và so SHA-256 của [bản cài](../.claude/hooks/search_worker_gate.py) với [nguồn](../docs-harness/layers/layer-2/hooks/search-worker-gate/search_worker_gate.py). Hai bản giống nhau. Đây là kiểm tra tệp, chưa xác nhận hook đã chạy trong phiên Claude nào.

Khi cổng từ chối tìm toàn kho ở phiên chính thì không có kết quả thành công để hook sau tìm kiếm bổ sung. Cổng vẫn cho phép worker, subagent và một số thao tác như tìm trong tệp đã chỉ định. Nó [không liệt kê tên MCP của SWElsp](../.claude/hooks/search_worker_gate.py). Nhắc dùng MCP ngay ở phiên chính có thể đưa tìm kiếm ra ngoài quy trình đã chọn. Nếu thử, giới hạn ở worker và giữ nguyên quy tắc. [Code Mode](https://code.claude.com/docs/en/code-mode) có thể lọc kết quả trước khi đưa cho model. [Đầu ra tổng hợp](https://code.claude.com/docs/en/code-mode#check-code-output-with-a-hook) dùng sự kiện `REPL`. Bộ cài Claude không khớp `REPL` hoặc `PowerShell`. Cần kiểm sự kiện thực của từng công cụ con. Không áp cổng Claude cho Codex.

**Đo tại commit `7813469409e2c1bd441e681c01fbb866193a3fbf`.** [Cách đếm bên dưới](#cach-do) chỉ xét tệp Git theo dõi. Cột cuối là tập con tính theo đuôi, chưa xác nhận LSP chạy.

| Phạm vi | Tổng tệp | Markdown | JSON | Qua cả hai lọc cú pháp | Thuộc nhóm ngôn ngữ CLI đã thử |
|---|---:|---:|---:|---:|---:|
| Toàn kho | 2.127 | 1.119 | 431 | 151 | 135 |
| Bỏ `.claude/skills/` vì 349 tệp có bản cùng nội dung trong `.agents/skills/` | 1.778 | 878 | 430 | 117 (6,58%) | 101 (5,68%) |
| Chỉ `docs-harness/` | 118 | 110 | 2 | 2 | 2 |

Sau khi bỏ bản sao, [117 tệp qua bộ lọc](#cach-do) gồm 97 Python, 4 JS và 16 C#. Đuôi tệp chỉ cho cận trên về số tệp có thể phân tích, chưa cho biết tỷ lệ lượt tìm được lợi. Cũng cần lưu ý [`.gitignore` của Harness](../.gitignore) chủ ý hiện tệp mới và Git đã theo dõi `.claude/settings.local.json`. Cài ngay ở đây có thể đưa cấu hình và đường dẫn riêng vào thay đổi của kho. Nếu thử hãy dùng bản sao tách biệt.

**Ví dụ đo thật.** Với [`harness_check.py`](../.agents/skills/harness-check/scripts/harness_check.py), tìm `check_domains` bằng `rg -nH --no-heading --color never` trả 3 dòng. Thêm `-C 20` trả 98 dòng mã và một dòng phân cách. `git grep -n -p` chỉ trả 5 dòng, đủ chỉ tới `collect`. Python `ast` xác nhận hai lời gọi ở dòng 2692 và 2708 đều trong `collect`, dòng 2664–2727. Bản thân `Checker.check_domains` nằm ở dòng 1519–1614. Nếu chỉ hỏi hàm nào gọi nó, worker có thể trả tên, vị trí và hai dòng khớp. Tôi chọn ví dụ để so cách đọc. Chưa đo token hay hành vi của agent.

### Dự án mã nguồn

[YGZ có bản mẫu tại chỗ](../mock-sources/README.md). [Đếm lại](#cach-do) ở commit `b144931bfda55938676845ccfbb282b18b298a9c` được 2.005 tệp, gồm 943 C#, 210 TS, 292 TSX, 3 JS và 7 Rust. Tổng cộng 1.455 tệp qua lọc đuôi cú pháp và 505 tệp thuộc nhóm ngôn ngữ hai CLI đã thử. Không thể suy từ YGZ ra mọi kho của người dùng.

- **C#** có [ví dụ trực tiếp](#cach-do) cho lỗi trùng tên. Trong `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Utils/PaginationLinksBuilder.cs`, hai hàm `Build` ở dòng 14–28 và 35–88. Nếu parser trả cùng tên `PaginationLinksBuilder/Build` và thấy dòng 14 trước, [thuật toán](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/symbols.py#L59-L76) sẽ xếp cả dòng 35 vào khoảng 14–28. Đây là suy luận từ mã. Với backend này, ưu tiên dịch vụ ngôn ngữ C# đã xác minh và tìm theo hợp đồng.
- **TS/TSX** có 172 dòng ở 136 tệp khớp mẫu khai báo hàm mũi tên không tham số [nêu dưới đây](#cach-do). [Bảng nút](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L73-L90) không có `arrow_function`. Cần kiểm thủ công trên thành phần giao diện trước khi quyết định. Không xem mọi dòng khớp là một lần hook thất bại.
- **Đồ thị.** Trong [thử nghiệm YGZ đã lưu](../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket.md), đợt không nhắc có 15 phiên, trong đó 10 phiên có đồ thị nhưng không gọi. Đợt nhắc dùng đồ thị bỏ câu cuối vì hết hạn mức. Trên 4 câu còn lại, token vào và ra tăng từ 97.265 lên 163.909 với code-review-graph và 195.676 với Graphify. Các nhánh đều khớp đủ tên tệp đáp án. [Quyết định cũ](../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/decision/11-23-pilot-outcome.md) có cơ sở cho loại câu đó. Host là Antigravity, kiểm tra chỉ so tên tệp, prompt còn yêu cầu đọc tệp đồ thị chỉ ra. Đây chưa phải bằng chứng về SWElsp hay mọi bài toán liên dịch vụ.

## Khi nào nên đổi quyết định?

**Hiện tại giữ Borrow.** Với tài liệu, tiếp tục tìm văn bản. Với mã, chỉ thêm tên có phạm vi và khoảng dòng vào câu trả lời của worker khi thông tin đó giúp chọn đoạn cần đọc. Chẳng hạn `collect 2664–2727 ← 2692, 2708`. Nếu chưa xác định chắc, giữ đường dẫn và số dòng gốc. Chưa thay quy tắc hay cài công cụ.

**Chuyển sang Pilot** nếu có dự án Linux dùng Python, Go hoặc JS/TS mà nhật ký cho thấy worker thường mở nhiều đoạn quanh cùng một kết quả. Trước hết phải xác minh dữ liệu đi ra, phân biệt được hàm trùng tên và đọc đúng những trường hợp đã biết. Với Windows gốc hoặc C# cần thêm bằng chứng tương thích trên đúng môi trường.

Đề xuất thử sau khi được phép, với các điều kiện quyết định sau.

1. Dùng cùng commit, câu hỏi, đáp án, model, effort, giới hạn và quyền. Tách câu tìm định danh, tìm đủ nơi gọi, truy vết nhiều tầng và sửa lỗi có kiểm thử. Giữ riêng nhóm tài liệu để phát hiện chi phí phụ.
2. So quy trình hiện tại, quy trình có chú thích gọn của worker, LSP sẵn có và bản cài SWElsp. Nếu cần tách tác dụng của hook thì so thêm bản cài đã tắt hook nhưng giữ MCP. Tắt hook của host cũng tắt lời nhắc, nên phép so này chưa cô lập riêng grep.
3. Đảo thứ tự, lặp theo từng câu và tách phiên lạnh với phiên nóng. Ghi sự kiện thực nhận, số nhãn sai hoặc thiếu, số lượt đọc tiếp, token theo loại cache, chi phí cả worker lẫn điều phối viên và thời gian chờ. Chấm đường gọi theo mã nguồn, chấm bản sửa bằng kết quả kiểm thử.
4. Chỉ **Adopt** khi chất lượng đạt ngưỡng đã định trước, chi phí trên việc đúng giảm lặp lại so với cách đơn giản nhất và thời gian chờ chấp nhận được. Ước lượng khoảng tin cậy bằng lấy mẫu lại theo cặp tác vụ. Nếu chưa rõ thì giữ Borrow. **Reject** bản cài cho dự án nếu không kiểm soát được dữ liệu, sai phạm vi hoặc liên tục làm giảm chất lượng.

<a id="cach-do"></a>

## Cách đo và kiểm tra lại

- **Nguồn ngoài.** Đọc bài đăng, [HTML](https://arxiv.org/html/2612.29124v2), đối chiếu [PDF](https://arxiv.org/pdf/2612.29124), bảng số, phụ lục và tài liệu host ngày 24/12/2026. Dùng `git clone --no-checkout --no-recurse-submodules` trong thư mục tạm riêng. Đọc Git bằng `log`, `ls-tree`, `show`, `grep` và `diff`. Đối chiếu fork Serena bằng tệp nguồn công khai tại SHA đã ghi. Không cài, build, nhập module hay chạy mã, hook, script hoặc kiểm thử của SWElsp.
- **Đếm tệp.** Trên Windows với Git 2.55.0.windows.3, Python 3.12.14 và ripgrep 16.0.0, kiểm phiên bản qua `git --version`, `sys.version` và `rg --version`. Trên mỗi commit nội bộ nêu trên, dùng `git ls-tree -lr <SHA>`, lấy các dòng loại `blob`. Đếm theo đuôi, giữ nguyên hoa thường. So mã blob cùng đường dẫn tương đối của hai bản skills trước khi bỏ bản sao. Lấy giao của [`SRC_EXTS`](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/hooks/grep.py#L17-L23) và [các đuôi có bộ phân tích](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/src/swelsp_core/structural_fallback.py#L29-L50). Nhóm CLI đã thử chỉ tính `.py .go .js .jsx .ts .tsx` theo [ma trận](https://github.com/THU-WingTecher/swelsp/blob/7248816ac053cc0fb774b542f06b0954fd16cae0/README.md#L28-L41). Không coi bản mẫu Git lồng là tệp của Harness.
- **Đo vị trí.** Trong Harness, chạy `rg -nH --no-heading --color never check_domains .agents/skills/harness-check/scripts/harness_check.py`. Lặp lại với `-C 20`. Dùng `git grep -n -p check_domains -- .agents/skills/harness-check/scripts/harness_check.py` để đối chiếu. Đếm cả dòng trống của mã, bỏ dấu phân cách `--`. Đọc giới hạn hàm qua `ast.parse` trên nội dung `git show`. Trong [bản mẫu YGZ](../mock-sources/README.md), xem `PaginationLinksBuilder.cs` ở SHA đã nêu. Chạy `git grep -n -I -E '^[[:space:]]*(export )?const [[:alnum:]_]+ = [(][)] =>' HEAD -- '*.ts' '*.tsx'`, đếm dòng và tên tệp khác nhau.
- **Kiểm tra số.** Với từng tỷ lệ `r` của [bảng 1](https://arxiv.org/html/2612.29124v2#S5.T1), tìm số nguyên `s` sao cho `100s/300` làm tròn một chữ số thập phân được `r`. Với hai tổng `a, b`, duyệt số bài cùng thành công `c` từ `max(0, a+b−300)` đến `min(a,b)`. Tính [xác suất hai phía](https://www.statsmodels.org/stable/_modules/statsmodels/stats/contingency_tables.html#mcnemar) trên hai ô `a−c` và `b−c` rồi lấy cận dưới. Chưa chạy lại benchmark, chưa kiểm chứng hóa đơn hay đo hiệu quả trong phiên agent thật.

<a id="do-bo-sung"></a>

## Đo bổ sung: worker kèm tên hàm trên YGZ

Lượt này do Claude Code chạy ngày 24/12/2026, sau khi phần trên hoàn tất. Nó thử ý được đề xuất mượn: worker trả thêm tên hàm chứa mỗi dòng khớp. SWElsp không được cài hay chạy.

**Kết luận: giữ Borrow, chưa thêm ý này vào lời dặn worker.** Với câu hỏi cần tên hàm, tổng token giảm 23%. Với câu chỉ cần vị trí, tổng token tăng 58%. Hai kiểu đều trả lời đúng trong cả 20 lượt.

### Cách chạy

Hai bản sao tạm của YGZ ở commit `b144931bfda55938676845ccfbb282b18b298a9c`, không có Harness bên trong.

- **Kiểu A, worker hiện tại.** Lời dặn trả `path:line` kèm một cụm mô tả ngắn.
- **Kiểu B, worker kèm tên hàm.** Thêm `*.cs diff=csharp` vào `.git/info/attributes`. Lời dặn thêm: chạy `git grep -n -p PATTERN -- '*.cs'`, nêu hàm chứa mỗi dòng khớp, và đọc mã phía trên khi tiêu đề không phải khai báo hàm.

Cần `diff=csharp` vì với C#, `git grep -p` mặc định thường chỉ hiện tên lớp. Mỗi kiểu chạy 5 câu, mỗi câu 2 lần. Cả 10 lượt kiểu B đều dùng `git grep -p`, kiểu A không lượt nào dùng.

| Câu | Nội dung | Đáp án |
|---|---|---|
| 1 | Hàm nào gọi `GetTenantId` trong `Services` | 9 dòng, 7 hàm |
| 2 | Hàm nào gọi `ConvertGrpcEnumToNormalEnum.ConvertToEDiscountType`, bỏ mã đã chú thích | 9 lời gọi, loại 2 dòng chú thích |
| 3 | Hàm nào gọi `SetCouponApplied`, bỏ mã đã chú thích | 7 lời gọi, loại 2 dòng chú thích |
| 4 | Hàm nào gọi `SendEmailAsync` trong `Services/Ordering` | 6 lời gọi |
| 5 | `GetIphoneSkuPriceKey` định nghĩa ở đâu, tệp nào gọi. Không hỏi tên hàm | 1 định nghĩa, 6 nơi gọi |

Đáp án được lập từ mã nguồn trước khi chạy.

### Kết quả

Tổng token gồm đầu vào mới, ghi cache, đọc cache và đầu ra, cộng qua mọi lần gọi model của một lượt.

| Câu | A, lần 1 / lần 2 | B, lần 1 / lần 2 | Chênh lệch trung bình |
|---|---:|---:|---:|
| 1 | 411.387 / 262.929 | 234.000 / 428.619 | −2% |
| 2 | 326.402 / 348.286 | 169.919 / 306.408 | −29% |
| 3 | 368.502 / 248.318 | 218.455 / 223.262 | −28% |
| 4 | 279.032 / 281.613 | 177.571 / 179.088 | −36% |
| 5 | 101.967 / 102.716 | 163.219 / 160.451 | +58% |

| Trung bình mỗi lượt, câu 1–4 | A | B |
|---|---:|---:|
| Tổng token | 315.809 | 242.165 |
| Token đầu ra | 7.386 | 7.392 |
| Ký tự công cụ trả về | 39.929 | 18.904 |
| Thời gian | 32 giây | 33 giây |

Ở câu 5, thời gian trung bình là 14 giây với A và 23 giây với B.

**Tiêu đề của Git sai ở 4 vị trí.** Tại `MongoRepository.cs:67`, Git ghi `GetCollectionName`, hàm đúng là `GetBaseTenantFilter`. Tại `OrderConfirmedDomainEventHandler.cs:62`, `OrderDeliveredDomainEventHandler.cs:56` và `OrderPaidDomainEventHandler.cs:63`, Git lấy dòng `await _integrationEventSender.Publish(` làm tiêu đề, hàm đúng là `Handle`. Kiểu B đọc lại mã và trả lời đúng cả 4 vị trí trong cả hai lần. Vì vậy không nên dùng tiêu đề của Git mà không kiểm tra.

### Giới hạn

- Mỗi câu chỉ lặp 2 lần, trên một dự án C#. Hai lượt cùng kiểu có thể lệch nhau nhiều, như câu 1.
- Phần lớn tổng token là đọc cache. Không quy ra tiền, nên không suy mức giảm chi phí từ 23%.
- B khác A ở cả cấu hình Git lẫn lời dặn. Chưa tách được phần nào tạo ra chênh lệch.
- Explore không phải Code Mode worker của Harness. Dự định ban đầu là đo worker thật, nhưng Claude CLI trên máy hết hạn đăng nhập.
- Người ra đề cũng là người chấm. Chưa đo token của phiên điều phối.

### Chấm và chạy lại

Script đối chiếu số dòng và tên hàm trong từng câu trả lời. Một lượt B của câu 1 bị script chấm 7/9 vì gộp ba dòng vào một mục. Đọc trực tiếp câu trả lời thấy đủ 9/9. Một lượt B của câu 3 ghi nhầm “6” ở dòng đầu, nhưng liệt kê đủ và chốt 7 lời gọi, nên vẫn tính đúng. Hai bản sao không có tệp nào bị sửa sau khi chạy.

Để chạy lại, tạo hai bản sao như trên, giao cùng câu hỏi cho hai kiểu worker, rồi cộng các trường `usage` theo từng mã tin nhắn trong nhật ký. Script và bản sao nằm trong thư mục tạm, không lưu trong kho.

**Đổi quyết định khi nào?** Thử lại nếu người dùng thường hỏi hàm nào gọi một hàm khác trên dự án C#. Khi đó đo trên worker thật và chỉ bật lời dặn cho loại câu hỏi này. Chưa có số liệu cho cách bật có điều kiện.
