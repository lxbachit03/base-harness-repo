# Thử skill nháp explain-clearly trên ba nội dung khó hiểu

**Bản nháp 2 giải thích tốt hơn câu nhắn ở cả ba nội dung theo Agent chấm, nhưng có một chỗ dẫn sai nguồn.** Bản nháp 1 không tốt hơn câu nhắn. Người dùng chọn bản của skill ở nội dung 3. Skill đã được thêm vào Harness trong [hồ sơ #235](../../../harness-improvements/1224-explain-clearly-skill.md).

Phép thử ngày 24/12/2026 tiếp nối [nghiên cứu humanizer](<../reports/Humanizer fixes AI tone, not hard text - borrow its safeguards.md>), tại Base `a263d6f` với bản nháp chưa commit.

## Cách thử

Ba nội dung đều từng khiến người dùng phải hỏi lại trong cùng một phiên làm việc.

| Số | Nội dung | Loại |
| --- | --- | --- |
| 1 | [Lộ trình Formal Methods](inputs/1-roadmap.txt), phần đầu đến giai đoạn 13, tại `9254dda` | Tệp `.md` |
| 2 | [Quy tắc tìm kiếm qua worker](inputs/2-search-rule.txt) | Kiến thức, bản gốc tiếng Anh |
| 3 | [Câu trả lời về kết quả Z3](inputs/3-ai-answer.txt) | Câu trả lời của AI |

| Cách viết lại | Hướng dẫn |
| --- | --- |
| Câu nhắn | "Giải thích lại đoạn này theo kiểu Zero-Context Newcomer, giữ nguyên số liệu và điều kiện." |
| Nháp 1 | [draft-skill-v1.md](draft-skill-v1.md) |
| Nháp 2 | [draft-skill-v2.md](draft-skill-v2.md), sửa sau khi đọc kết quả của hai cách trên |

Mỗi cách do một Agent mới thực hiện cho cả ba nội dung. Một Agent khác chấm chín bản với nhãn được xáo riêng cho từng nội dung.

## Kết quả

Điểm mức dễ hiểu gồm bốn mục: mở đầu, thuật ngữ, lý do và việc cần làm. Mỗi mục tối đa 5 điểm.

| Nội dung | Câu nhắn | Nháp 1 | Nháp 2 |
| --- | ---: | ---: | ---: |
| 1 | 15/20 | 14/20 | **19/20** |
| 2 | 11/20 | 11/20 | **18/20** |
| 3 | 15/20 | 14/20 | **19/20** |
| Tổng | 41/60 | 39/60 | **56/60** |

| Lỗi về nội dung | Cách viết lại |
| --- | --- |
| Gọi YGZ là "bài toán mẫu". YGZ là một dự án mẫu | [Câu nhắn, nội dung 1](outputs/1-message.md) |
| Đổi lời khuyên thành "phải chạy trên máy khác" ở câu mở đầu | [Nháp 1, nội dung 3](outputs/3-draft-v1.md) |
| Nói lý do tiết kiệm token lấy từ hai README, trong khi hai README không ghi | [Nháp 2, nội dung 2](outputs/2-draft-v2.md) |

- Chỉ [nháp 2](outputs/3-draft-v2.md) nêu được "đề xuất 1, 2" là gì, vì nó mở hồ sơ được liên kết. Câu nhắn bỏ qua mà không báo.
- Người chấm xếp nháp 2 đứng đầu ở nội dung 1 và 3. Ở nội dung 2, nếu ưu tiên đúng nguồn thì nháp 2 đứng cuối, còn nếu ưu tiên dễ hiểu thì đứng đầu.
- Lý do tiết kiệm có cơ sở. [Hồ sơ gốc](../../../harness-improvements/1124-code-mode-search-worker.md) ghi mục đích là giữ ngữ cảnh của phiên chính nhỏ. Lỗi nằm ở việc dẫn nguồn.
- Điều phối viên bác hai nhận xét của người chấm. Câu nhắn ở nội dung 3 không có cụm "phải chạy trên máy khác", và mô tả TLC kiểm tra mô hình viết bằng TLA+ là đúng.

Sau lượt chấm, [nháp 3](draft-skill-v3.md) yêu cầu chỉ dẫn nguồn đã mở và thật sự nêu ý đó.

## Thử nháp 3 trên nội dung mới

Nội dung 4 là mục [Compare an improvement](../../../docs-harness/formal-verification/README.md#compare-an-improvement) tại `a263d6f`. Mục này chưa từng được dùng để sửa bản nháp. Điều phối viên đối chiếu [bản giải thích](outputs/4-draft-v3.md) với bản gốc. Lượt này không có bản của câu nhắn để so và không chấm ẩn danh.

| Kiểm tra | Kết quả |
| --- | --- |
| Ý chính, lý do và thời điểm áp dụng | Đúng |
| Mã thoát 1 và 2, cùng bộ lọc, baseline riêng cho mỗi checkout | Đủ và đúng |
| Nguồn được dẫn | Đúng, và có báo các tệp chưa mở |
| Mức độ bắt buộc | **Sai một chỗ.** Bản giải thích nói kết quả mới "không ghi vào `evidence.json`". Bản gốc chỉ nói báo cáo tạm tách biệt với tệp đó |
| Lệnh | **Thiếu.** Bản giải thích bỏ hai dòng tạo `$checker` và `$before`, nhưng nói đã giữ nguyên mọi lệnh |
| Thuật ngữ | Gọi cùng một thứ là "ảnh", "báo cáo" và "baseline" mà không nối các tên với nhau |

[Bản nháp cuối](draft-skill.md) thêm ba yêu cầu cho ba dòng cuối của bảng. Bản đang dùng là [skill trong Harness](../../../.agents/skills/explain-clearly/SKILL.md).

## Chạy lại sau khi thêm skill

Hai Agent mới lần lượt giải thích lại nội dung 4. Cả hai đều tự tải skill.

- [Lượt 1](outputs/4-skill-replay-1.md) hết hai lỗi của nháp 3 nhưng bỏ hai điều kiện mà không báo. Skill được thêm yêu cầu giữ mọi điều kiện quyết định một bước có chạy được hay không.
- [Lượt 2](outputs/4-skill-replay-2.md) đạt cả năm tiêu chí trong hồ sơ #235. Nó còn một câu sai về phạm vi áp dụng và vài thuật ngữ chưa giải thích.

## Giới hạn

- Mỗi cách chỉ có một lượt. Người chấm là AI và dùng chung nền tảng với Agent viết.
- Nháp 2 được sửa sau khi xem kết quả trên chính ba nội dung này, nên có lợi thế. Nội dung 4 là nội dung mới duy nhất.
- Lời giao việc cho nháp 2 có thêm vị trí gốc của tệp để mở liên kết. Hai cách kia không có.
- Điều kiện chính của [nghiên cứu](<../reports/Humanizer fixes AI tone, not hard text - borrow its safeguards.md>) là người dùng nói lại được ý chính của cả ba nội dung. Người dùng mới chọn bản dễ hiểu hơn ở nội dung 3.
- Bảy Agent dùng khoảng 631.000 token, tính cả ngữ cảnh khởi động.

Trong các bản lưu ở `outputs/`, liên kết nội bộ được đổi thành chữ thường. Phần chữ giữ nguyên.
