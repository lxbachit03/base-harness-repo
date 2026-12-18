# Triết lý thiết kế Harness

Hai [nguyên tắc truy xuất](raw-requirements/skills/init-harness-repo.json) giúp agent quyết định cần đọc gì và khi nào cần tìm thêm bằng chứng.

## Top-Down Approach

**Mặc định, đi từ mục lục đến đúng phần cần đọc.** Sau các bước bắt buộc
đầu phiên, agent dùng [INDEX.md](../docs-harness/INDEX.md#routing) để chọn
tài liệu theo yêu cầu của người dùng. Agent đọc tiêu đề, trạng thái và
liên kết trước. Chỉ đưa nội dung chi tiết vào ngữ cảnh khi cần trả lời
câu hỏi hoặc kiểm tra một phụ thuộc. Cách này tiết kiệm token.

Ví dụ, khi xử lý một tiêu chí nghiệm thu (AC) đã biết, agent đọc ticket,
điều kiện hoàn thành (DoD) và quy tắc chung. Từ báo cáo còn hiệu lực,
agent lấy AC đó cùng các câu hỏi, câu trả lời và trang nguồn liên quan.
Nếu đã đủ bằng chứng, agent dừng ở đó.

## Bottom-Up Approach

**Khi bằng chứng chưa đủ, agent tự quyết định dùng thêm token để tìm
trực tiếp từ nguồn.** Nếu mục lục thiếu đường dẫn, agent có thể tìm
theo mã lỗi, tên hàm hoặc mã AC. Ngay cả khi liên kết vẫn mở được,
nội dung có thể đã cũ, thiếu chi tiết hoặc mâu thuẫn với nguồn khác.

Chẳng hạn, nếu bản tóm tắt AC và bảng trong PDF ghi hai mức phí khác nhau,
agent mở trang gốc, kiểm tra tiêu đề cột, đơn vị và ghi chú sửa đổi.
Agent dừng khi đã giải thích được chênh lệch hoặc đã kiểm tra hết
các nguồn liên quan có thể truy cập trong phạm vi công việc.
Nếu hai mức phí vẫn mâu thuẫn, agent có thể hoàn tất báo cáo chỉ đọc
bằng cách dẫn cả hai nguồn và nêu quyết định còn thiếu. Agent hỏi
người dùng trước khi áp dụng một mức phí.

Việc tìm thêm bằng chứng vẫn tuân theo quyền của tác vụ và quy tắc tìm
kiếm của nền tảng. Nếu không đọc được INDEX bắt buộc đầu phiên, agent
báo thiếu và tạm dừng theo [AGENTS.md](../AGENTS.md).

## Kiểm chứng tất định

> càng đẩy nhiều thứ từ chỗ agent tự đoán sang công cụ kiểm chứng tất định, kết quả càng đều, tiết kiệm token và không bị khoá vào vendor nào

Nếu cùng đầu vào và cùng quy tắc luôn dẫn đến cùng một kết luận, hãy
để công cụ kiểm tra. Khi [cải tiến Harness](../.agents/skills/improve-harness/SKILL.md),
ưu tiên dùng lại lệnh có sẵn mà mọi agent đều có thể chạy.

- **Tính nhất quán.** Mỗi lần chạy áp dụng cùng tiêu chí, kể cả khi đổi agent.
- **Chi phí token.** Trả về kết luận ngắn gọn và vị trí cần xem. Agent chỉ đọc thêm khi cần giải thích kết quả.
- **Độc lập với nhà cung cấp.** Giữ logic kiểm tra trong công cụ có thể chạy trực tiếp từ dòng lệnh, kể cả khi không dùng AI.

### Ví dụ khi một thư mục biến mất

Chạy [Harness Check](../.agents/skills/harness-check/SKILL.md) từ thư mục gốc của repo.

```sh
python -I .agents/skills/harness-check/scripts/harness_check.py --quick
```

Agent tra đường dẫn trong INDEX (**Top-Down**). Công cụ đối chiếu cây thư mục
với các thư mục thực tế. Nếu đổi tên một thư mục mà quên cập nhật INDEX,
dòng `folder-tree` sẽ chỉ ra đường dẫn cũ bị thiếu và đường dẫn mới chưa có trong danh sách.

Hai đường dẫn đó chưa đủ để kết luận người dùng muốn đổi tên hay đã xóa nhầm.
Agent xem thay đổi trong Git và đối chiếu với yêu cầu ban đầu (**Bottom-Up**).
Nếu vẫn chưa rõ ý định, agent hỏi người dùng.
