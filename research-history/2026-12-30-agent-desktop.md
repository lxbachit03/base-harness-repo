# Agent Desktop trên Windows giảm lượng JSON khi biết tên nút

Ngày 30/12/2026 (Bangkok) · R&D · BASE `37548a1`. Người dùng yêu cầu nghiên cứu lại [báo cáo hiện có](../R&D/agent-desktop-research/reports/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it.md), chỉ đo token khi dùng Agent Desktop. Giữ tên tệp cũ để các liên kết tiếp tục hoạt động. Phần đầu báo cáo thay thế kết luận lịch sử.

## Phạm vi và nguồn

- Người dùng chọn `gpt-6.3-astra`, không chỉ định effort. Codex ghi `medium` cho điều phối, cài thử, đo theo khối và kiểm tra. Bốn phiên con cùng model ghi `max` cho kiến trúc và báo cáo, độ trưởng thành, so sánh và một lượt Calculator. Xác nhận từ trường model và effort của turn_context tại máy. Không lưu hội thoại thô.
- Đối chiếu [bản phát hành 1.4.1](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1) tại `e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29` với [bản ghim 1.3.1](../.agents/skills/desktop-control/setup/README.md). Dùng Git, GitHub, npm, PowerShell, Python, tiktoken, Codex và Windows Calculator. [Kiến trúc](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/product-architecture.md), [nguồn gốc và giới hạn](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/maturity-license-risk.md), [khả năng tích hợp](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/alternatives-and-fit.md).
- [Biên bản chạy](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/trial.md) ghi môi trường, lệnh, lỗi, phạm vi chưa thử và kiểm tra bản sao. CLI, MCP stdio và thư viện C chạy được. Cấu hình thật giữ nguyên. Chỉ Codex có lượt điều khiển giao diện mới.

## Kết quả và cách kiểm chứng

[18 dòng dữ liệu](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/measurements.csv) và [cách tính](../R&D/agent-desktop-research/research_notes/agent-desktop%20drives%20Windows%20apps%20well%20headless%20but%20the%20harness%20should%20borrow%20its%20patterns%20not%20install%20it/token-cost-vs-claude-tools.md) ghi ba phép tính, mỗi phép ba lượt cho từng cách. Dùng o200k_base đếm riêng từng phản hồi JSON. Cộng sáu lần đọc và năm lần bấm, lấy trung vị theo nhóm. Cả 18 lượt đúng. Trung vị giảm từ 19.325 xuống 1.464 token, tương đương 92,42%. Trung vị thời gian 5,089 và 4,959 giây. Thứ tự cố định và lịch sử tích lũy hạn chế so sánh. Chỉ áp dụng khi đối chiếu đúng nút và cửa sổ.

Một phiên Codex độc lập tính 7 + 5 trên 1.4.1. Hiệu số bộ đếm là 175.596 token đầu vào, gồm 169.433 từ cache, và 964 đầu ra. Tổng 176.560 tính cả ngữ cảnh. Chưa có phép đo đối chứng chi phí mô hình hoặc hóa đơn. Không tính token nghiên cứu.

## Đề xuất Pilot

Giữ ghim hiện tại. Thử luân phiên một tuần với 10 cặp mỗi phép tính. Dùng tiêu điểm quan sát được qua `is_focused`. Chỉ xem xét nâng cấp nếu đúng mọi lượt, đúng cửa sổ, không tăng quyền và giảm trung vị token trên từng bài. Chưa thay đổi Harness.
