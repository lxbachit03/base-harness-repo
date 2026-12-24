Đây là một quy tắc của Harness, nói về cách Agent được phép tìm kiếm trong mã nguồn. Harness là bộ quy tắc và công cụ của repo này, dùng để điều khiển các Agent AI. "Session chính" là phiên làm việc mà bạn đang trò chuyện trực tiếp với Agent.

**Quy tắc áp dụng cho việc gì**

Quy tắc áp dụng cho mọi lần tìm trong mã hoặc nội dung file ở session chính. Ví dụ: tìm file, grep (tìm một chuỗi chữ trong nhiều file), lần theo một luồng xử lý, tìm nơi gọi một hàm, hoặc đọc một phần file để tìm thứ gì đó. Tìm nhỏ cũng tính, khi worker đang bật.

Worker ở đây là "Code Mode worker". Đó là một chương trình phụ chuyên làm việc tìm kiếm, để session chính không phải tự tìm.

**Những việc không phải qua worker**

Dù worker bật hay tắt, các việc sau vẫn làm ngay trong session chính:
- đọc hoặc grep trong một hoặc hai file mà yêu cầu của bạn nêu tên;
- đọc một file để sửa nó;
- việc lấy tài liệu lúc bắt đầu session;
- việc kiểm tra Harness (harness check).

Chính worker và các subagent (Agent phụ do Agent chính giao việc) tìm bằng công cụ riêng của mình, và không mở thêm worker. Một session do session khác mở ra thì theo quy tắc này như session chính.

**Công tắc tìm kiếm (do bạn đặt)**

Dòng `- [x] Code Mode worker on` nghĩa là ô đang được đánh dấu: worker bật.

- **Ô được đánh dấu (trường hợp hiện tại):** trước lần tìm đầu tiên của session, Agent đọc file hướng dẫn của loại worker được đánh dấu, rồi làm theo cho mọi lần tìm.
  - Trong Claude Code, khi ô này được đánh dấu, một chốt chặn (hook) tên `search_worker_gate.py` sẽ từ chối việc tìm kiếm kho mã trực tiếp ở session chính. Lý do từ chối cho biết phải đi đường nào.
  - Hook này được cài khi bạn đồng ý.
- **Ô không được đánh dấu:** Agent tìm mã bằng subagent Explore dùng mô hình Haiku (`subagent_type: Explore`, `model: haiku`), với mức effort đã đánh dấu. Mỗi subagent nhận một câu hỏi tự chứa đủ ngữ cảnh.
  - Trước đó, mỗi task Agent hỏi bạn một câu. Câu hỏi nêu tên mô hình, đưa ra hai mức effort (mức đã đánh dấu đứng trước), và nói sẽ dùng bao nhiêu subagent.
  - Agent đọc kết quả trước khi tin vào chúng.

**Khi sự cố xảy ra**
- Nếu máy chủ (host) từ chối lệnh khởi động worker, Agent giữ nguyên việc từ chối đó. Agent tìm bằng subagent Explore dùng Haiku ở mức effort đã đánh dấu, và không hỏi bạn. Agent báo bạn trong một dòng rằng worker bị từ chối và Explore đã chạy thay.
- Nếu worker không trả lời trong thời gian chờ, hoặc script lỗi, hoặc hai lần tìm đều thất bại, Agent hỏi bạn một lần. Agent đưa ra các cách khắc phục.
