# Visual Explainer: trang, slide, video, kế hoạch

[Danh mục](README.md) · [Báo cáo](<../R&D/visual-explainer-research/reports/Keep the full Visual Explainer - the installed copy needs its packages.md>) · Ghi chú: [chạy thử](<../R&D/visual-explainer-research/research_notes/Keep the full Visual Explainer - the installed copy needs its packages/trial.md>), [độ trưởng thành](<../R&D/visual-explainer-research/research_notes/Keep the full Visual Explainer - the installed copy needs its packages/maturity.md>), [lựa chọn khác](<../R&D/visual-explainer-research/research_notes/Keep the full Visual Explainer - the installed copy needs its packages/alternatives.md>)

- **Ngày:** 26/12/2026. **Loại:** R&D, cài và chạy trọn bộ theo cách mới của skill `rnd` (#246).
- **Câu hỏi:** Nên giữ bản gốc và bản rút gọn của Visual Explainer ở dạng nào, sau khi cài và chạy trọn bộ?
- **Đối tượng:** [`nicobailon/visual-explainer`](https://github.com/nicobailon/visual-explainer) tại `916b212`. Harness đo tại `223403c`.

| Vai trò | Công cụ | Model | Effort |
| --- | --- | --- | --- |
| Điều phối, xem kết quả, đánh giá, viết báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Độ trưởng thành và lựa chọn khác | Subagent Claude Code | alias `sonnet`, model ID không rõ | không rõ |
| Chạy thử | Subagent Claude Code | alias `opus`, model ID không rõ | không rõ |

## Kết quả

**Adopt.** Giữ trọn bộ bản gốc. Mười lệnh, video và MCP đều chạy khi có đủ gói; PowerPoint mất hết hình vẽ. Bản trong Harness còn thiếu gói npm và `package.json`, nên PowerPoint, MCP, video và bước tự nhìn trang chưa chạy được. Bản rút gọn có ba lỗi.

**Sau nghiên cứu:** cùng ngày, [#248](../harness-improvements/1226-merge-visual-explainer-skills.md) gộp hai bản thành một skill `visual-explainer`, bản gốc làm nền, và cài đủ gói npm.

## Phương pháp và kiểm tra

- Chạy từng lệnh trên việc thật của Harness, mở tệp PPTX trong PowerPoint, gọi máy chủ MCP. Cho bản rút gọn làm lại hai đề để so sánh. Thử cách sửa MCP trong bản thử.
- Cài bằng `skills` CLI 1.12.2 cho Claude Code, Codex, OpenCode và Antigravity trong thư mục tạm. Theo lựa chọn của người dùng, phần chạy chỉ thử trên Claude Code.
- Điều phối viên tự mở và xem các kết quả chính.

## Giới hạn và điều kiện đổi quyết định

- Mỗi đề chạy một lần. Chưa chạy giọng đọc, Pi và phần quay ứng dụng.
- Xem lại nếu: Upstream bỏ tính năng, hoặc lỗi #157 về nội dung lạ gây sự cố thật.

Để kiểm chứng lại, cài đúng commit ở trên và làm theo bảng trong ghi chú chạy thử.
