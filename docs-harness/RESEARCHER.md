# Deep Research trên Codex

Chọn **một model** bằng cách đổi `[ ]` thành `[x]`. Nếu để trống, Codex sẽ hỏi bạn trước khi nghiên cứu. Bạn có thể chỉ định model hoặc effort ngay trong yêu cầu cho riêng lượt đó.

## Model mặc định

- [ ] `gpt-6.3-astra`
- [ ] `gpt-6.2-astra`
- [ ] `gpt-6.2-sol`
- [ ] `gpt-6.1-terra`
- [ ] `gpt-6.1-sol`
- [ ] `gpt-6-astra`
- [ ] `gpt-6-sol`
- [ ] `gpt-6-luna`
- [ ] `gpt-5.6-luna`

## Reasoning effort (tùy chọn)

- [ ] `low`
- [ ] `medium`
- [ ] `high`
- [ ] `xhigh`
- [ ] `max`
- [ ] `ultra`
- [ ] `persistent`

Bỏ trống effort để dùng mặc định của model. Danh sách lấy từ Codex ngày 20/12/2026. Hỗ trợ effort tùy model. Ví dụ, chọn `gpt-6.3-astra` và `high` để dùng cấu hình High trong benchmark tại `benchmarks/gpt-6.3-astra-research/README.md` của Base Harness.

## Quy trình cho Codex

1. Khi điều phối Deep Research, kể cả nghiên cứu chuyên sâu một repo, đọc lại tệp này trước khi tra cứu. Bỏ qua bước chọn nếu đang là worker thực hiện nghiên cứu đã được giao. Không áp dụng cho tra cứu nhanh, sửa mã hay trình bày lại kết quả có sẵn.
2. Ưu tiên chỉ định rõ trong yêu cầu hiện tại cho từng trường. Nếu thiếu model, dùng ô model duy nhất được chọn. Nếu không có ô nào hoặc chọn nhiều model, hỏi “Bạn muốn dùng model Codex nào cho lần Deep Research này?” Kèm các ID khả dụng và chờ trả lời. Chỉ chạy nhiều model khi người dùng yêu cầu so sánh rõ ràng.
3. Đối chiếu model và effort với danh sách hiện hành của Codex (`list_agent_models` khi có). Nếu cấu hình không khả dụng hoặc nhiều effort được chọn mà chưa rõ ý định, hỏi lại trước khi chạy. Không tự thay model, không tự lưu câu trả lời. Khi không có effort, để host chọn mặc định của model.
4. Nếu phiên hiện tại đã khớp cấu hình, thực hiện trực tiếp. Nếu cần đổi, giao cho một subagent Codex với model ID và effort đã chọn khi được phép. Giữ nguyên đề bài, quy trình BASE, phạm vi dữ liệu và quyền của tác vụ. Nếu không thể giao hoặc xác minh cấu hình, báo giới hạn và hỏi người dùng trước khi dùng phương án khác. Không giả lập việc đổi model.
5. Kiểm tra nguồn và kết quả trước khi trả lời. Nêu model và effort thực dùng hoặc ghi rõ mặc định của host nếu không có thông tin. Điều phối viên lưu kết quả và model thực dùng theo `research-history/README.md` của Base Harness, kể cả qua BaleSBH, trong phạm vi được phép.

[Quay lại mục lục BASE](INDEX.md)
