# Humanizer cho nội dung khó hiểu

[Danh mục](README.md) · [Báo cáo](<../R&D/humanizer-research/reports/Humanizer fixes AI tone, not hard text - borrow its safeguards.md>) · [Ghi chú mức phù hợp](<../R&D/humanizer-research/research_notes/Humanizer fixes AI tone, not hard text - borrow its safeguards/fit.md>)

- **Ngày:** 24/12/2026. **Loại:** R&D.
- **Câu hỏi:** Harness có nên dùng humanizer để viết lại tệp `.md`, kiến thức hoặc câu trả lời AI khó hiểu không, và ở dạng nào?
- **Đối tượng:** [`blader/humanizer`](https://github.com/blader/humanizer) 5.0.2 tại `772ddef`. Harness đo tại `a263d6f`.

| Vai trò | Công cụ | Model ID | Effort |
| --- | --- | --- | --- |
| Điều phối, đọc mã, đánh giá, viết báo cáo | Claude Code | `claude-opus-5-6` | không rõ |
| Độ trưởng thành và bằng chứng | Subagent Claude Code | không rõ, dùng cấu hình mặc định | không rõ |
| Lựa chọn thay thế và mức dễ hiểu | Subagent Claude Code | không rõ, dùng cấu hình mặc định | không rõ |

## Kết quả

**Borrow.** Không cài humanizer. Dự án chỉ hỗ trợ tiếng Anh và nhắm vào giọng văn AI. Không tìm thấy bằng chứng nào cho thấy bỏ dấu hiệu AI giúp hiểu nội dung tốt hơn. Đề xuất thử một skill nhỏ của Harness, mượn cách bảo vệ ý nghĩa của humanizer và cách gọi của `bro-skill`.

**Cập nhật cùng ngày.** [Phép thử skill nháp](../R&D/humanizer-research/explain-clearly-trial/README.md) cho thấy nháp 2 dễ hiểu hơn câu nhắn theo Agent chấm. Người dùng chọn bản của skill ở nội dung 3. Skill `explain-clearly` đã được thêm vào Harness trong [hồ sơ #235](../harness-improvements/1224-explain-clearly-skill.md). Bảng vai trò và phần phương pháp bên dưới mô tả nghiên cứu trước phép thử này.

## Phương pháp và kiểm tra

- Clone vào thư mục tạm và đọc tệp. Không cài, không chạy script và không áp dụng prompt của dự án.
- Điều phối viên mở lại nguồn của các số liệu chính: PR #407, #229, bốn nghiên cứu về đơn giản hóa bằng LLM và nghiên cứu luật tiếng Việt.
- Với FactPICO, chú thích bảng và phần thân bài mô tả con số 31,3% theo hai mẫu số khác nhau. Ghi chú nêu điểm này và báo cáo không dùng con số đó.

## Giới hạn và điều kiện đổi quyết định

- Phần lớn bài nghiên cứu chỉ được đọc tóm tắt và đoạn liên quan. Chưa thử trên người đọc tiếng Việt.
- Xem lại nếu humanizer hỗ trợ tiếng Việt, hoặc có thử nghiệm đo mức hiểu của người đọc.
- Bỏ đề xuất làm skill nếu bản nháp không tốt hơn câu nhắn dùng phong cách Zero-Context Newcomer.

Để kiểm chứng lại, mở các liên kết trong báo cáo ở đúng commit. Số sao và trạng thái PR thay đổi theo thời gian.
