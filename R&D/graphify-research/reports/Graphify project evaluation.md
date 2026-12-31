# Graphify giúp lần theo mã YGZ, nhưng chưa đáng cài mặc định vào Harness

**Reject cho cấu hình mặc định.** [Graphify](https://github.com/Graphify-Labs/graphify) tạo đồ thị từ mã và tài liệu để agent tìm quan hệ giữa các thành phần. Trong sáu bài tra cứu YGZ, tìm trực tiếp bằng `rg` cần trung vị **596 token văn bản** mỗi bài. Thêm truy vấn Graphify mặc định trước cùng bước kiểm chứng nâng số này lên **2.418**. Khi agent tự chọn cách tra cứu, Graphify có lúc giúp tránh đọc dư. Chưa có bằng chứng đủ mạnh để cài skill, MCP hoặc hook cho mọi phiên.

Đo ngày 31/12/2026 trên Windows. Nghiên cứu và thử với Codex `gpt-6.3-astra`, effort mặc định. [Phương pháp, số đo và giới hạn](../research_notes/Graphify%20project%20evaluation/trial.md) · [Lịch sử](../../../research-history/2026-12-31-graphify.md). Các con số mới dùng `o200k_base` đếm văn bản. Host không cung cấp usage từng phiên, nên không suy ra hóa đơn, token suy luận hay cache.

## Hai bản 0.9.139 cho cùng kết quả trên bộ câu hỏi YGZ

Đã cài `graphifyy[all]` từ [mã nguồn 5e47ba7](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/pyproject.toml) trong môi trường Python 3.14.7 tạm. [Wheel PyPI](https://pypi.org/project/graphifyy/0.9.139/#files) xuất hiện trong lúc nghiên cứu, từ [commit mới hơn 19 commit](https://api.github.com/repos/Graphify-Labs/graphify/compare/5e47ba759087462481ac1903a94134d394b83c48...ceb04c798b4043608bfa890b1eb2483cd0abc16f). Mình chạy lại bộ câu hỏi cố định trên bản phát hành với cùng thư viện. Phần host và thử agent dùng bản Git đầu tiên.

Bản sao [YGZ b144931](../../../mock-sources/YGZ-Microservices-Multitenancy/) có 2.005 file được Git quản lý, gồm 943 C#, 292 TSX và 210 TypeScript. Hai lần chạy `graphify extract . --code-only` đều quét 1.566 file code, tạo 11.015 nút và 27.620 quan hệ. Bản Git mất 37,96 giây. Bản phát hành mất 35,00 giây, chạy lại khi không đổi file mất 16,10 giây.

Không gọi LLM khi dựng graph code. Nếu đưa toàn bộ log bản phát hành vào context, lượt đầu thêm 6.407 token và lượt sau thêm 383. Chỉ nên chuyển phần kết quả cần đọc cho agent.

## Truy vấn mặc định tìm đủ dữ kiện cho hai trong sáu bài

Mỗi bài chạy ba lần trên mỗi bản. Mốc so sánh dùng biểu thức tìm kiếm đã biết trước và được kiểm tra với source. Mỗi nhánh Graphify chạy thêm một truy vấn rồi dùng lại cùng phần kiểm chứng. Bảng đo **chi phí của quy trình bắt buộc hỏi graph trước**. Theo thiết kế này, chi phí luôn tăng nếu giữ nguyên bước kiểm chứng.

| Cách tìm | Đủ dữ kiện trước bước kiểm chứng | Trung vị token đầu ra công cụ | Trung vị token cả bài sau kiểm chứng |
|---|---:|---:|---:|
| `rg` trực tiếp | 18/18 | 423 | **596** |
| CLI giới hạn 400 | 0/18 | 401,5 | 1.026,5 |
| CLI mặc định | 6/18 | 1.585,5 | 2.418 |
| MCP mặc định | 6/18 | 1.539 | 2.156,5 |

Cả bốn nhánh đều đủ dữ kiện sau kiểm chứng ở 18/18 lượt. Tổng gồm yêu cầu, lệnh, kết quả, truy vấn lại và đáp án chuẩn. Mỗi lượt lặp dùng cùng graph, nên 18 lượt chỉ đại diện cho sáu câu khác nhau. Đủ dữ kiện nghĩa là tìm thấy mọi đường dẫn và tên phương thức yêu cầu. Chỉ số này chưa phạt kết quả thừa. Xem [CSV bản Git](../research_notes/Graphify%20project%20evaluation/source-runs.csv) và [CSV PyPI](../research_notes/Graphify%20project%20evaluation/release-runs.csv).

| Bài | Dữ kiện có trong CLI mặc định | Token với rg | Token với CLI rồi kiểm chứng |
|---|---:|---:|---:|
| Sự kiện checkout từ Basket sang Ordering | 3/4 | 741 | 2.193 |
| File dùng ITenantHttpContext | 13/13 | 1.059 | 2.643 |
| Năm file Basket gọi Discount và hai RPC | 5/7 | 1.784 | 3.385 |
| Khai báo, xử lý và đăng ký TenantHeaderRequirement | 3/3 | 334 | 2.884 |
| Hook sản phẩm admin, service và hai trang | 2/4 | 306 | 2.004 |
| Hai nơi phát sự kiện, hợp đồng, consumer, command và handler | 3/6 | 451 | 1.964 |

Có 15 file chứa `ITenantHttpContext`. Bỏ khai báo interface và lớp triển khai thì còn 13. Truy vấn hook trùng tên giữa admin và client cần thêm đường dẫn để phân biệt. Đã tính cả lần thử lại. Với yêu cầu tenant, CLI trả 2.544 token dù mục tiêu mặc định là 2.000.

**Một trường hợp Graphify có lợi** là tìm chính xác nơi khai báo. Trong [thử nghiệm riêng](../research_notes/Graphify%20project%20evaluation/definitions.csv), `graphify def` trả đúng một vị trí ở 15/18 lượt, còn `rg` đạt 18/18. Với năm tên cả hai cùng đạt, trung vị lần lượt là 82 và 106. Chênh lệch 24 token đến từ câu lệnh ngắn hơn. Với tên còn lại, Graphify trả cả constructor và khai báo lớp.

## Agent tìm được luồng checkout khi kiểm tra thêm source

Sáu phiên độc lập cùng truy từ checkout thông thường tới khi ghi đơn hàng. Cả hai nhóm đạt **3/3**. Graphify tìm ra sự kiện. Lệnh `chain` không nối được hai handler. Khi bỏ hướng, `path` chỉ cho thấy cả hai cùng triển khai `ICommandHandler`.

Source cho thấy Basket phát `BasketCheckoutIntegrationEvent` qua MassTransit. Consumer phía Ordering chuyển thông điệp thành `CreateOrderCommand`, giữ nguyên `OrderId`. Handler gọi repository rồi đến `SaveChangesAsync`. Đây là bằng chứng tĩnh. Thử nghiệm không chạy broker hay ghi cơ sở dữ liệu.

| Token văn bản trong cặp đầu có kết quả hiển thị đầy đủ | Tìm trực tiếp | Graphify và đọc source |
|---|---:|---:|
| Yêu cầu, lệnh, kết quả và câu trả lời | 11.060 | 9.081 |
| Đọc thêm skill Codex và tài liệu query một lần | 0 | 16.993 |
| Tổng theo phạm vi trên | **11.060** | **26.074** |

Cả ba lượt Graphify có trung vị 9.081 trước khi đọc hướng dẫn và 26.074 khi tính một lần đọc. Hai lượt `rg` sau khớp cả dữ liệu seed. Giao diện cắt kết quả nên chưa biết chính xác lượng văn bản agent thấy. Không dùng tổng log của hai lượt đó để công bố tỷ lệ tiết kiệm. [Số đo từng lệnh](../research_notes/Graphify%20project%20evaluation/agent-calls.csv) giữ cả các lần tìm sai tên. Nên giới hạn đầu ra ở cả hai nhóm nếu đo lại.

## Con số 546 lần dùng mốc đọc toàn bộ repo

Lệnh `graphify benchmark` trên YGZ báo giảm 546 lần. [Mã tính](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/benchmark.py#L60-L89) lấy 11.015 nút nhân 50 từ rồi quy đổi thành 734.333 token. Mẫu số là 1.345 token ước lượng cho một phản hồi. Agent tìm có chọn lọc hiếm khi cần đọc toàn bộ repo.

[Tuyên bố 71,5 lần](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/worked/karpathy-repos/review.md#L1-L30) cũng dùng mốc đọc hết 52 file. [Nghiên cứu ngoài gồm 280 phiên](https://github.com/Burnerator/graphify-tokens/blob/155797309d87770d4dcc0c56da3953addea06f05/REPORT.md) trên bản 0.9.111 ghi nhận Codex từ giảm 11% đến tăng 9% tùy nhóm so sánh. [Bài 360 lượt](https://srijansriv.com/graphify-benchmark) trong báo cáo cũ thử hook nguyên mẫu của [một cộng tác viên upstream](https://github.com/Graphify-Labs/graphify/commit/a0587559ca5b0bb087b305bff8c4edd41005992b). Không xem kết quả đó là kiểm chứng độc lập cho bản hiện tại.

### Thử nghiệm YGZ ngày 23/11/2026 vẫn là mốc lịch sử riêng

[Thử nghiệm cũ](../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket.md) dùng Antigravity 1.5.14, Claude Sonnet 5.5 medium, Graphify 0.9.115 và code-review-graph 2.4.0. Bảng giữ tổng token vào và ra của bốn câu hoàn thành, tách cache read. Câu thứ năm gặp 429 ở đợt hai. Không còn file câu hỏi gốc tại đường dẫn ghi trong ticket nên đợt này dựng lại theo chủ đề.

| Nhánh cũ | Token vào và ra | So với mốc | Giây |
|---|---:|---:|---:|
| Tìm trực tiếp | 97.265 | — | 84 |
| Graphify không nhắc | 102.550 | +5% | 97 |
| code-review-graph không nhắc | 101.109 | +4% | 94 |
| Graphify có nhắc | 195.676 | +101% | 134 |
| code-review-graph có nhắc | 163.909 | +69% | 106 |

Các nhánh cũ đều tìm đủ tên file. Agent không tự gọi graph ở đợt đầu. [Quyết định gỡ skill](../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/decision/11-23-pilot-outcome.md) dùng ngưỡng tiết kiệm 30%. Không so trực tiếp các tổng này với token văn bản của lần đo mới.

## Harness có thể lập chỉ mục Markdown cục bộ, nhưng hook gây xung đột

Tại `7e4bd68`, Base có 4.500 file được Git quản lý, gồm 1.954 Markdown, 147 Python và 130 file SKILL.md thuộc 65 cặp giống nhau. [Thử nghiệm trên docs-harness](../research_notes/Graphify%20project%20evaluation/extra-trial.md) đã sửa một nhận định cũ. Từ thư mục mới, [update](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/watch.py#L4041-L4078) lập chỉ mục cấu trúc cả 108 trang với 946 tiêu đề mà không cần LLM. Phân tích ngữ nghĩa sâu là bước riêng. Chạy code-only trước có thể làm các lần cập nhật sau bỏ qua Markdown.

Lệnh `section "INDEX.md::Session retrieval"` trả đúng 45 dòng. Cú pháp dùng dấu # trong trợ giúp thất bại hai lần. MCP đọc được trên bản mới chỉ có INDEX, nhưng không tìm đúng file sau lần chạy hook trên thư mục con. Giữ nguyên quy trình đọc [INDEX](../../../docs-harness/INDEX.md) và `harness-check`. Dùng [blast-radius](../../../.agents/skills/blast-radius/SKILL.md) khi cần kiểm chứng ảnh hưởng thực tế.

| Host thử biệt lập | Kết quả và hệ quả |
|---|---|
| Codex | Nhận skill. Xuất hiện hai mục cùng tên sau khi cài Antigravity. Hook CLI không làm gì. |
| Claude Code | Nhận skill trước bước đăng nhập. Chế độ strict chặn đọc INDEX khi thiếu manifest. |
| OpenCode | Nhận skill và plugin qua API cục bộ. Plugin có thể thêm lời nhắc vào lệnh shell. |
| Antigravity | Ghi được file. Chưa xác nhận host nạp skill. |

[Các lệnh và thời gian](../research_notes/Graphify%20project%20evaluation/host-trial.md) cho thấy việc cài vào project có thể sửa AGENTS.md, cấu hình hook và phần đăng ký của host khác. Schema 13 công cụ MCP chiếm 1.903 token khi tuần tự hóa trong thử nghiệm. Cách host nạp schema có thể khác.

## Chỉ nên thử tiếp khi có câu hỏi về kiến trúc mà tìm kiếm trực tiếp bỏ sót

[GitHub](https://api.github.com/repos/Graphify-Labs/graphify) ghi nhận dự án tạo ngày 03/04/2026, có 167.045 sao khi khảo sát. Quyền duyệt tập trung ở [CODEOWNERS](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/.github/CODEOWNERS). Mã dùng [Apache-2.0](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/LICENSE), kèm LICENSE-MIT và NOTICE. [Hai cảnh báo đã công bố](https://github.com/Graphify-Labs/graphify/security/advisories) có bản vá trước mốc thử. Nếu thử lại, ghim commit hoặc wheel và không mở HTML nội bộ có script từ CDN khi cần giữ dữ liệu cục bộ.

| Thành phần đề nghị để ngoài Base | Khả năng mất đi | Lý do |
|---|---|---|
| Skill và hướng dẫn tự nạp | Tự gợi ý dùng graph | Tốn context, có thể trùng tên và sửa hướng dẫn dùng chung |
| Hook Git, hook agent, watch | Tự cập nhật và nhắc đọc graph | Có thể chặn bước bắt buộc hoặc để lại dữ liệu cũ |
| MCP và plugin | Truy vấn thường trực, xem quan hệ | Thêm schema và truy vấn vẫn cần kiểm tra source |
| Backend ngữ nghĩa, cloud và DB | Phân tích đa phương tiện và liên kết nhiều repo | Chưa kiểm chứng dịch vụ và đường truyền dữ liệu |
| CLI và bản đồ trực quan cài sẵn | Tra cứu ngắn, sơ đồ ngoại tuyến | Chưa chứng minh lợi ích thường xuyên. Có thể dùng theo yêu cầu trên bản sao. |

Giữ quyết định gỡ `code-graph`. Nếu cần đánh giá lại, chọn 10 câu ảnh hưởng gián tiếp chưa biết đáp án, giới hạn đầu ra hai bên như nhau và thu usage thật cả phiên. Chỉ mở lại đề xuất tích hợp nếu chất lượng không giảm và trung vị giảm ít nhất 30% sau khi phân bổ chi phí dựng graph. Chưa thay đổi Harness.
