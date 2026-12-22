# WeCopyTrade.BE · Prompt nâng cấp Harness lên 2.1.0

Mở phiên Agent tại thư mục gốc WeCopyTrade.BE. [Đọc kết quả thử nghiệm và handoff](WeCopyTrade.BE-Harness-Handoff-2.1.0.md). Chỉ gửi khối dưới khi muốn cấp quyền nâng cấp thật.

~~~text
Nâng cấp phần Harness dùng chung trong E:\lfglobaltech\harness-v8\WeCopyTrade.BE từ d3b6c60dc7057843823c2c41a0b05b14c8dd080e lên Base Harness 2.1.0, commit c5ce828a635c01a391a757cd1195d891a3a4c07a. Dùng E:\personal\base-harness-repo\consumer-handoffs\WeCopyTrade.BE-Harness-Handoff-2.1.0.md làm hướng dẫn.

Đọc AGENTS.md và làm đủ Session retrieval của Consumer trước. Dùng bản sao Git sạch của E:\personal\base-harness-repo tại tag 2.1.0. Không đổi checkout Base. Xác minh tag và SHA, kiểm kê đường dẫn và SHA-256, đối chiếu kế hoạch từ mốc cũ với toàn bộ danh mục. Kiểm tra Git, dữ liệu cá nhân và kết quả checker trước khi ghi.

Trong phiên này tôi cho phép sao lưu ngoài hai repo và cập nhật Harness cá nhân theo đúng phương án đã thử. Chỉ áp dụng khi khớp 49 tệp copy, bản gộp INDEX.md giữ nguyên cây thư mục dự án và bản gộp docs-harness/tickets/README.md chỉ nối backlink. Giữ mọi tùy chỉnh riêng. Kiểm tra mã băm của 51 đầu vào và đầu ra theo handoff, sao lưu đủ 52 tệp kể cả mốc. Không ghi đè khi dữ liệu đầu vào thay đổi. Nếu khác mốc, phạm vi hoặc xung đột đã thử, báo khác biệt và xin quyết định cho phần phát sinh.

Không sửa ứng dụng, AGENTS.md, ticket, DoD, quyết định, bằng chứng, cấu hình host, hook, công tắc, Registry cá nhân hay các tệp skip. Không cài phụ thuộc, khởi tạo Registry, đổi cấu hình Git, stage, commit hoặc push. Việc chưa có Registry cá nhân phải được báo riêng. Không tự sửa dữ liệu lịch sử.

Dùng cùng checker 2.1.0 trước và sau. Nghiệm thu đúng mục 4 của handoff, đối chiếu toàn bộ tệp ngoài phạm vi và Git. Chỉ khi đạt mới ghi SHA đích đủ 40 ký tự vào docs-harness/.base-revision. Lập lại cả hai kế hoạch và kiểm tra sau ghi mốc. Nếu thất bại, phục hồi riêng các tệp phiên này đã ghi theo mục 5, không ghi đè chỉnh sửa xen giữa. Báo mốc cũ và mới, vị trí sao lưu, hai bản gộp, số tệp, kết quả kiểm tra và giới hạn còn lại.
~~~
