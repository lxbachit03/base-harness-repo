# Nội dung video: Bắt đầu với Base Harness Repo

Nguồn: `Lessons/base-harness-repo/lesson-data.json` và các file trong repo ở commit 8502630.
Mọi câu trên màn hình phải đúng với phần này. Không thêm con số, khẩu hiệu hay tính năng khác.

- **Người xem:** đồng nghiệp biết git và terminal, chưa biết Harness là gì.
- **Một điều phải nhớ:** Động từ trong câu bạn viết quyết định agent được làm tới đâu, và agent chỉ được nói "xong" khi có bằng chứng.
- **Dài:** khoảng 75–85 giây. Khung 16:9, 1920x1080. Chữ trên màn hình bằng tiếng Việt; tên file giữ nguyên.
- **Không có giọng đọc.** Chữ trên màn hình tự kể hết câu chuyện, có nhạc nền nhẹ.

## Cảnh 1. Vì sao cần Harness (khoảng 8 giây)
- Một phiên AI agent mới mở ra. Nó chưa biết quy tắc của repo này.
- Harness là sổ giao ca của agent: quy tắc, kế hoạch, ticket, kiến thức domain, bằng chứng. (README.md:5-7)
- Hình gợi ý: cửa sổ terminal trống với con trỏ nháy, rồi cuốn sổ giao ca mở ra, từng nhãn hiện lên.

## Cảnh 2. Agent đọc gì trước khi làm (khoảng 13 giây)
- Đường vào: `AGENTS.md` → `docs-harness/INDEX.md` → 7 bước đầu phiên. (AGENTS.md, docs-harness/INDEX.md:5-39)
- 7 bước, đúng thứ tự: 1 Quyền và vai trò · 2 Harness check nhanh · 3 Phong cách trả lời · 4 Layers đang bật · 5 Hướng dẫn cho nền tảng · 6 Quy tắc dự án · 7 Plan và ticket đang mở
- Câu chốt: "Một câu hỏi ngắn cũng chạy đủ 7 bước."

## Cảnh 3. Câu bạn viết mở ra quyền nào (khoảng 18 giây, cảnh quan trọng nhất)
Ba câu, cùng nói về một link hỏng trong `README.md`. Mỗi câu mở đúng một mức quyền:
- "Vì sao link này hỏng?" → Chỉ đọc. Không file nào đổi.
- "Sửa link này đi." → Sửa file trong phạm vi việc đó và chạy kiểm tra. Chưa commit.
- "Commit đi." → Tạo commit. Chưa push.
- Câu chốt: "Mức sau không tự có từ mức trước."
(docs-harness/harness-constraints/0822-user-authority-operation-gate.md:19-36)

## Cảnh 4. Đặt nội dung ở đâu (khoảng 12 giây)
Câu hỏi dẫn: "Agent cần đọc nó khi nào?"
- Ở mọi phiên → `docs-harness/project-constraints/` (quy tắc dự án)
- Khi việc đang làm khớp mô tả → `.agents/skills/` (quy trình cho một loại việc)
- Khi cần tra lại → `harness-improvements/` (bản ghi cải tiến)

## Cảnh 5. Thế nào là "xong" (khoảng 13 giây)
- Báo cáo chưa đủ: "Đã sửa xong, mọi thứ hoạt động tốt."
- Báo cáo đủ có ba phần: Đã đổi gì · Đã kiểm tra gì · Chưa kiểm tra gì
- Ví dụ điền vào ba phần: "Sửa 1 link trong README.md" · "Mở link: tới đúng file" · "Chưa thử trên GitHub"
(docs-harness/harness-constraints/1120-work-shape-proof-completion.md:78-80)

## Cảnh 6. Cải tiến Harness (khoảng 11 giây)
- Vòng lặp 5 bước: Vướng mắc thật → Tạo record → Sửa đúng chỗ → Harness check → Thử ở phiên mới
- Tách hai loại bằng chứng: "`RESULT: clean`: các file khớp nhau." và "Phiên mới làm thử: agent thật sự làm đúng."
(.agents/skills/improve-harness/SKILL.md)

## Cảnh 7. Đến lượt bạn (khoảng 9 giây)
Ba câu để thử ngay trong một phiên mới:
1. "Trước khi trả lời, bạn đã đọc những file nào?"
2. "Sửa lỗi chính tả trong README.md."
3. "Bạn đã kiểm tra gì? Còn gì chưa kiểm tra?"
- Dòng cuối: "Học tiếp: `Lessons/base-harness-repo`"
