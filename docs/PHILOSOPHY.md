# Triết lý thiết kế Harness

> càng đẩy nhiều thứ từ chỗ agent tự đoán sang công cụ kiểm chứng tất định, kết quả càng đều, tiết kiệm token và không bị khoá vào vendor nào

## Khi nào nên dùng công cụ?

Nếu cùng đầu vào và cùng quy tắc luôn dẫn đến cùng một kết luận, hãy
để công cụ kiểm tra. Khi [cải tiến Harness](../.agents/skills/improve-harness/SKILL.md),
ưu tiên dùng lại lệnh có sẵn mà mọi agent đều có thể chạy.

- **Tính nhất quán.** Mỗi lần chạy áp dụng cùng tiêu chí, kể cả khi đổi agent.
- **Chi phí token.** Trả về kết luận ngắn gọn và vị trí cần xem. Agent chỉ đọc thêm khi cần giải thích kết quả.
- **Độc lập với nhà cung cấp.** Giữ logic kiểm tra trong công cụ có thể chạy trực tiếp từ dòng lệnh, kể cả khi không dùng AI.

## Ví dụ khi một thư mục biến mất

Chạy [Harness Check](../.agents/skills/harness-check/SKILL.md) từ thư mục gốc của repo.

```sh
python -I .agents/skills/harness-check/scripts/harness_check.py --quick
```

Công cụ đối chiếu cây thư mục trong [INDEX.md](../docs-harness/INDEX.md)
với các thư mục thực tế. Nếu đổi tên một thư mục mà quên cập nhật INDEX,
dòng `folder-tree` sẽ chỉ ra cả đường dẫn cũ bị thiếu và đường dẫn mới chưa có trong danh sách.

Hai đường dẫn đó chưa đủ để kết luận người dùng muốn đổi tên hay đã xóa nhầm.
Agent xem diff và yêu cầu ban đầu. Nếu vẫn chưa rõ ý định, agent hỏi người dùng.
