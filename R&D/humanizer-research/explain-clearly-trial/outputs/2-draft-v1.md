**Quy tắc này nói cách Agent tìm kiếm trong code.** Khi công tắc "Code Mode worker" đang bật, phiên chính không tự tìm. Việc tìm kiếm đi qua một worker riêng. Hiện công tắc đang bật (ô đã đánh dấu).

## Khi nào quy tắc áp dụng
Quy tắc áp dụng cho mọi lần tìm trong code hoặc nội dung file ở phiên chính. Ví dụ:
- tìm file;
- chạy grep;
- lần theo một luồng xử lý;
- tìm nơi gọi một hàm;
- đọc một phần file để tìm thứ gì đó.

Tìm kiếm nhỏ cũng tính, khi worker đang bật.

## Khi nào phiên chính vẫn tự làm
Phiên chính vẫn tự làm được các việc sau, ở cả hai chế độ:
- đọc hoặc grep trong một hay hai file mà yêu cầu nêu tên;
- đọc file để sửa nó;
- đọc tài liệu đầu phiên (session-start retrieval) và chạy harness check.

Worker và subagent (Agent phụ) tự tìm bằng công cụ của chúng. Chúng không khởi động thêm worker. Một phiên do phiên khác khởi động thì theo quy tắc này như phiên chính.

## Hai chế độ
**Công tắc bật (đúng như hiện tại).** Trước lần tìm đầu tiên của phiên, Agent đọc file hướng dẫn của worker đã đánh dấu. Sau đó nó làm theo file đó cho mọi lần tìm.
Trong Claude Code, một hook (đoạn mã chạy trước khi dùng công cụ) tên `search_worker_gate.py` chặn việc tìm kiếm trực tiếp ở phiên chính. Lý do từ chối sẽ chỉ ra cách đi tiếp. Mã hook và cách cài nằm ở tài liệu `search-worker-gate`. Việc cài hook cần bạn đồng ý.

**Công tắc tắt.** Agent tìm bằng các Explore subagent chạy mô hình Haiku. Mỗi subagent nhận một câu hỏi tự chứa. Trước đó, mỗi tác vụ có một câu hỏi cho bạn, gồm ba ý: tên mô hình, hai mức effort (mức đã đánh dấu đứng trước) và số subagent. Agent đọc kết quả trước khi dùng.

## Khi có sự cố
- Nếu máy chủ từ chối lệnh khởi động worker, Agent giữ nguyên lệnh bị từ chối. Nó chuyển sang Explore subagent Haiku, ở mức effort đã đánh dấu, mà không hỏi bạn. Agent báo bạn một dòng: worker bị từ chối, Explore đã chạy thay.
- Nếu worker không trả lời trong thời gian chờ, hoặc script lỗi, hoặc hai lần tìm thất bại, Agent hỏi bạn một lần. Nó đưa ra các cách khắc phục trong mục "recover a failed search".

*Tôi lược bỏ tên file cụ thể của từng worker host. Tôi thêm phần giải thích trong ngoặc từ kiến thức chung. Tôi không mở file hướng dẫn của worker, nên chưa rõ nội dung các bước trong đó.*
