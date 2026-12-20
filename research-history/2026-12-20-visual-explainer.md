# Visual Explainer · So sánh ba lượt Deep Research

[Danh mục](README.md) · [Thiết kế benchmark](../benchmarks/gpt-6.3-astra-research/README.md) · [Số liệu](../benchmarks/gpt-6.3-astra-research/runs.csv) · [Báo cáo và dẫn nguồn](../benchmarks/gpt-6.3-astra-research/report.html)

Ngày 20/12/2026, ba subagent Codex độc lập dùng BASE `d887f75` để đánh giá kiến trúc, phụ thuộc, khả năng dùng với Codex và rủi ro tích hợp [Visual Explainer tại 916b212](https://github.com/nicobailon/visual-explainer/tree/916b21212eac7ed002d00ef5dd12695099775521). Đây là bản tổng hợp hồi cứu từ benchmark và ba phản hồi của subagent, đối chiếu theo giờ bắt đầu UTC. Các phần dưới tóm tắt kết quả từng lượt.

| Model ID nghiên cứu | Effort | Giây | Điểm /100 | Kết quả được ghi nhận |
| --- | --- | ---: | ---: | --- |
| `gpt-6.3-astra` | low | 66 | 87 | Phát hiện việc tải phông chữ ngoài từ [bộ dựng HTML](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/kit/render.mjs#L178-L180). |
| `gpt-6.3-astra` | medium | 85 | 93 | Chỉ ra [giới hạn thực thi](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/kit/machine.mjs#L36-L51) vẫn cho phép chạy mã Node.js. Mô tả sai rằng phông chữ đã được nhúng. |
| `gpt-6.3-astra` | high | 153 | 98 | Phát hiện [nguy cơ ghi đè prompt](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/README.md#L276-L291) và bước dựng chạy trước khi kiểm tra cờ lint. |

Ba lượt cùng đề, giới hạn 750 từ, chỉ đọc mã nguồn. Low và Medium chạy song song, High chạy riêng. Thời gian dừng trước khi viết câu trả lời. Trợ lý chấm biết mức effort, model chấm không rõ. Mỗi tiêu chí tối đa 20 điểm.

Trong mẫu này, Medium tăng 6 điểm với thêm 19 giây so với Low. High tăng thêm 5 điểm và 68 giây so với Medium. Có thể thử Medium cho nghiên cứu thường ngày và High trước khi tích hợp. Mỗi mức mới chạy một lần, chưa đo token hoặc chi phí.

Để kiểm tra lại, cộng năm cột điểm trong CSV, đối chiếu từng nhận định với mã gốc và phân biệt với bản BASE đã tùy chỉnh. Muốn kiểm tra độ ổn định, chạy lặp lại cùng đề và chấm ẩn mức effort. Bản tóm tắt không đủ để tái lập chính xác cách chấm từng câu.

## Low · 15:10:12 UTC

Đề xuất thử theo yêu cầu cho sơ đồ kiến trúc và báo cáo diff. [Skill](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/SKILL.md#L15-L24) hướng dẫn agent viết HTML nguồn, [bộ dựng](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/kit/render.mjs#L111-L183) chuyển Mermaid thành SVG. Cơ chế tự chuyển bảng lớn sang HTML có thể ghi tệp ngoài yêu cầu chỉ đọc. HTML đã được ghi khi kiểm tra bố cục bắt đầu, nên việc có tệp chưa chứng minh trang đạt yêu cầu.

Thử với dữ liệu công khai. Kiểm tra ngoại tuyến, đo tốc độ tìm đúng thành phần và rủi ro so với Markdown. Loại kết quả bỏ qua kiểm tra trình duyệt.

## Medium · 15:10:18 UTC

Đề xuất thử có giới hạn. Tách bước [đọc diff](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/commands/diff-review.md#L6-L25) khỏi [xác minh nhận định](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/commands/fact-check.md#L6-L13). Đối chiếu nhận định với mã tại revision nghiên cứu. Kiểm tra thủ công phần phông chữ vì mô tả của lượt này mâu thuẫn với Low và High.

Chỉ gọi khi được yêu cầu. Giữ mô hình thực thi tắt với đầu vào chưa tin cậy theo [phạm vi quyền](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/references/machines.md#L99-L105). Thử một sơ đồ và một diff, yêu cầu truy nguồn từng kết luận và kiểm tra cả hai chiều rộng trước khi mở rộng.

## High · 15:20:30 UTC

Đề xuất thử riêng cho kiến trúc, diff và so sánh kế hoạch. [Gói 0.16.0](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/package.json#L1-L12) dùng MIT. Kiểm tra thay đổi đường dẫn đầu ra trong [changelog](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/CHANGELOG.md#L3-L11). Thử skill trong dự án riêng, tránh sao chép hàng loạt prompt. [MCP](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/mcp/server.mjs#L8-L18) còn cần phụ thuộc ở gốc. [Video](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/references/video.md#L56-L73) cần FFmpeg và có thể gửi lời thoại ra ngoài.

Kiểm tra [thứ tự dựng và lint](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/kit/render.mjs#L261-L288). Trang kế hoạch có thể bị bỏ qua khi kiểm tra giao diện. Xác nhận [trình duyệt](https://github.com/nicobailon/visual-explainer/blob/916b21212eac7ed002d00ef5dd12695099775521/plugins/visual-explainer/kit/look.mjs#L21-L38) chạy ở 390 và 1280 px. Đề xuất so sánh ba ca cùng model với Markdown về độ đúng, thời gian quyết định và chi phí. Đây là tiêu chí đề xuất, chưa có kết quả thử nghiệm giao diện trong ba lượt nghiên cứu.
