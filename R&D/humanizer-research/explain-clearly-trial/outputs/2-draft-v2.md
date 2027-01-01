**Quy tắc này nói: khi tìm kiếm trong code, phiên chính không tự tìm. Nó giao việc cho một "worker" (phiên phụ chuyên tìm). Hiện công tắc này đang bật. Nếu worker không khởi động được vì bị chặn, Agent tự chuyển sang subagent Haiku Explore và báo bạn một dòng.**

## Vì sao có quy tắc này
Tìm kiếm trong code tốn nhiều token (đơn vị chi phí của AI). Repo giao việc đó cho một worker rẻ hơn. Phiên chính chỉ đọc kết quả.

## Khi nào quy tắc áp dụng
Nó áp dụng cho mọi lần tìm nội dung code hoặc file trong phiên chính: tìm file, grep, lần theo luồng, tìm nơi gọi hàm, hay đọc một phần file để tìm thứ gì đó. Tìm nhỏ cũng tính khi worker đang bật.

Những việc này vẫn làm ngay trong phiên chính, ở cả hai chế độ:
- đọc hoặc grep trong một hay hai file mà yêu cầu đã nêu tên;
- đọc file để sửa nó;
- đọc tài liệu đầu phiên và chạy kiểm tra Harness.

Bản thân worker và các subagent tự tìm bằng công cụ của mình. Chúng không khởi động worker khác. Một phiên do phiên khác tạo ra cũng theo quy tắc này như phiên chính.

## Công tắc của bạn
Ô `Code Mode worker on` đang được đánh dấu. Khi ô được đánh dấu:
1. Trước lần tìm đầu tiên, Agent đọc file hướng dẫn của loại worker đã chọn.
2. Agent làm theo file đó cho mọi lần tìm.
3. Trong Claude Code, một hook (đoạn chặn tự động) tên search_worker_gate.py từ chối việc tìm kiếm trực tiếp trong repo của phiên chính. Lời từ chối nói rõ phải đi đường nào. Hook chỉ được cài khi bạn đồng ý.

Khi ô không được đánh dấu, Agent hỏi bạn một câu về mô hình và mức nỗ lực. Sau đó nó tìm bằng subagent Haiku Explore.

## Khi worker hỏng
- Nếu máy chủ từ chối lệnh khởi động worker, Agent không chạy lại lệnh đó. Nó tìm bằng subagent Haiku Explore ở mức nỗ lực đã chọn, không hỏi bạn. Nó báo bạn một dòng: worker bị từ chối và Explore đã chạy.
- Với lỗi khác, như hết thời gian chờ, lỗi script, hoặc hai lần tìm thất bại, Agent hỏi bạn một lần. Câu hỏi đưa ra các cách phục hồi khả dĩ (chi tiết).

## Bạn cần làm gì
Thường không cần làm gì. Bạn chỉ cần trả lời khi Agent hỏi về lỗi worker. Để tắt chế độ này, bỏ dấu ở ô `Code Mode worker on`.

*Tôi bỏ qua câu mô tả chi tiết về worker cho phiên được tạo từ phiên khác. Tôi thêm lời giải thích "vì sao" (chi phí token) và chi tiết về công cụ chặn từ README của hook và của thư mục search-worker.*
