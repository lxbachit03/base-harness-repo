# GPT-6.3 Astra · Deep Research

[Mở báo cáo](report.html) · [Nguồn Visual Explainer](report.src.html) · [Dữ liệu từng lượt](runs.csv)

Ngày 20/12/2026, ba subagent Codex độc lập nghiên cứu [Visual Explainer tại 916b212](https://github.com/nicobailon/visual-explainer/tree/916b21212eac7ed002d00ef5dd12695099775521) qua BASE d887f75, cùng đề và giới hạn 750 từ. Đọc nguồn công khai, không chạy mã đích. Đề yêu cầu mô tả kiến trúc, quy trình, Codex, phụ thuộc, rủi ro, tính phù hợp và tiêu chí thử nghiệm, kèm dẫn nguồn.

Số liệu chép từ ba báo cáo và đánh giá trong cuộc trò chuyện. Đồng hồ UTC từ lúc bắt đầu đến trước khi viết câu trả lời. Low và Medium chạy song song, High chạy riêng. Điểm do trợ lý chấm công khai danh tính từng mức, năm tiêu chí cùng trọng số. Mỗi mức một lần. Không có số đo token hoặc chi phí.

Để dựng lại từ thư mục BASE, chạy `node .agents/skills/visual-explainer/kit/render.mjs benchmarks/gpt-6.3-astra-research/report.src.html`. HTML nguồn chứa bản sao dữ liệu để mở ngoại tuyến. Khi cập nhật CSV, đồng bộ trang nguồn trước khi dựng.
