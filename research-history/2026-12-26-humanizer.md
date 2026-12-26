# Humanizer: viết lại cho bớt giọng AI

[Danh mục](README.md) · [Báo cáo](<../R&D/humanizer-research/reports/Humanizer keeps meaning but barely beats a plain rewrite request.md>) · Ghi chú: [chạy thử](<../R&D/humanizer-research/research_notes/Humanizer keeps meaning but barely beats a plain rewrite request/trial.md>), [độ trưởng thành](<../R&D/humanizer-research/research_notes/Humanizer keeps meaning but barely beats a plain rewrite request/maturity.md>), [lựa chọn khác](<../R&D/humanizer-research/research_notes/Humanizer keeps meaning but barely beats a plain rewrite request/alternatives.md>)

- **Ngày:** 26/12/2026. **Loại:** R&D, cài và chạy trọn bộ theo cách mới của skill `rnd` (#246).
- **Câu hỏi:** Harness có nên thêm humanizer không, sau khi cài và chạy trọn bộ?
- **Đối tượng:** [`blader/humanizer`](https://github.com/blader/humanizer) tại `772ddef`. Harness đo tại `223403c`.

| Vai trò | Công cụ | Model | Effort |
| --- | --- | --- | --- |
| Điều phối, xem kết quả, đánh giá, viết báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Độ trưởng thành và lựa chọn khác | Subagent Claude Code | alias `sonnet`, model ID không rõ | không rõ |
| Chạy thử | Subagent Claude Code | alias `opus`, model ID không rõ | không rõ |

## Kết quả

**Borrow.** Giữ `explain-clearly`; phần đáng lấy thêm là viết theo giọng mẫu. Khi chấm mù, bản dùng skill giữ ý tốt hơn ở cả ba cặp nhưng xét chung chỉ thắng một. Kết quả này thay cho bản ngày 24/12/2026, vốn chỉ đọc tài liệu.

## Phương pháp và kiểm tra

- Tám ca chạy thật, ba cặp chấm mù với bản đối chứng không dùng skill, và một script so số liệu.
- Cài bằng `skills` CLI 1.12.2 cho Claude Code, Codex, OpenCode và Antigravity trong thư mục tạm. Theo lựa chọn của người dùng, phần chạy chỉ thử trên Claude Code.
- Điều phối viên tự mở và xem các kết quả chính.

## Giới hạn và điều kiện đổi quyết định

- Chỉ ba cặp và một giám khảo AI. Chưa chạy `viet-nhu-nguoi` vì chế độ tự động của Claude Code chặn lượt thử.
- Xem lại nếu: người dùng viết tiếng Anh thường xuyên, hoặc `viet-nhu-nguoi` thắng rõ khi được chạy.

Để kiểm chứng lại, cài đúng commit ở trên và làm theo bảng trong ghi chú chạy thử.
