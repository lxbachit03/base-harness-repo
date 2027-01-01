# Runtime Verification · Tổng kết #226–#230

Ngày 22/12/2026. **Giữ công cụ và hai điểm tích hợp theo nhu cầu.
Tạm hoãn phát hành Base và nâng cấp WeCopyTrade.BE thật.** #230 kết
thúc đợt cải tiến này. Mốc phát hành gần nhất vẫn là `2.1.0`.

> **Cập nhật 24/12/2026.** Phần còn lại ghi trạng thái lúc đánh giá #230.
> Sau #231, chủ repo duyệt phát hành và Base đã có
> [2.2.0](../../CHANGELOG.md) ngày 22/12/2026. Bản này không gồm nâng cấp
> WeCopyTrade.BE thật. Việc này vẫn cần yêu cầu riêng.

## Bằng chứng để ra quyết định

| Mục | Kết quả đã kiểm tra | Phạm vi kết luận |
| --- | --- | --- |
| [#226 · Công cụ](../../harness-improvements/1222-runtime-verification.md) | Hai Agent phát hiện bản ghi cũ mất hiệu lực. Cùng mã thoát 0, ca đúng còn 8 đơn vị và ca sai còn 6. Cả hai có một biên nhận. | SQLite tạm, phép so sánh kiểu trên Node và dữ liệu YGZ đã lưu. Không đo mức tiết kiệm token. |
| [#227 · Ticket](../../harness-improvements/1222-runtime-ticket-evidence.md) | Agent dùng bằng chứng mới, cập nhật Validation và giữ ticket ở `blocked`. Chỉ một tệp đổi. | Một ticket giả định, không thay quyền đóng ticket. |
| [#228 · Cải tiến](../../harness-improvements/1222-runtime-improvement-evidence.md) | Người đánh giá xác nhận Agent làm đúng hướng dẫn nhưng yêu cầu sửa bản ứng dụng do tồn kho sai. | Kiểm tra hành vi của Agent và phép đo trên chương trình là hai kết quả riêng. |
| [#229 · Bản sao Consumer](../../harness-improvements/1222-runtime-consumer-rehearsal.md) | C# thực tế và lần chạy lại độc lập cùng cho 0, 2, 3, 5 chữ số thập phân. Đối chứng cố ý đòi 4 thay vì 2 trả FAIL. | Một hàm được biên dịch từ mã nguồn gốc của dự án. Chưa kiểm tra dịch vụ, dữ liệu thật hay toàn ứng dụng. |
| [#230 · Đánh giá phát hành](../../harness-improvements/1222-runtime-release-assessment.md) | Bản xuất riêng vượt kiểm tra. Ghép danh mục từ hai nhánh trong thư mục tạm làm xuất hiện ba ID trùng. | Chỉ đánh giá khả năng phát hành. Không gộp nhánh, gắn tag hay push. |

## Cách áp dụng

Dùng [`$runtime-verification`](../../.agents/skills/runtime-verification/SKILL.md)
khi câu trả lời phụ thuộc cấu hình, dữ liệu đã ghi, kết quả chạy hoặc việc
dùng lại bằng chứng. Lấy tiêu chí từ nguồn đã xác nhận trước khi xem kết quả.
Dùng lệnh dự án khi nó đã cho thấy tác động cần đo.

- [Hướng dẫn CLI](../../docs-harness/runtime-verification/README.md) minh họa
  lệnh `check` đo mới và `replay` chấm lại dữ liệu đã lưu. Kiểm tra
  metadata có thể đủ để xác nhận cấu hình. Kết luận về hành vi cần quan sát
  chương trình. Khi bằng chứng mâu thuẫn, hết hạn hoặc thiếu, giữ kết luận mở.
- Khi [giải ticket](../../docs-harness/tickets/README.md#runtime-evidence-when-solving),
  ghi kết quả theo AC trong Validation. Khi [cải tiến Harness](../../.agents/skills/improve-harness/SKILL.md#3-exercise-the-changed-behavior),
  ghi riêng kết quả đo và hành vi của Agent mới.
- Không yêu cầu khởi tạo Formal Registry hay ghi tệp cho mọi ticket.
  Dữ liệu riêng nếu cần giữ nằm trong `docs-harness/runtime-verification/local/`.
  Tên tệp và hash được kiểm tra khi đồng bộ bằng guard mới.

## WeCopyTrade.BE

Đã thử từ mốc Base `d3b6c60`, mã ứng dụng `3bf4dff`. Bản sao riêng chứa
3.671 tệp, gồm 38 ticket đang hoạt động và 14 ticket đã hoàn tất. Git tạm
không có lịch sử ứng dụng. Hai cây skill đồng nhất sau khi thử.
Mã quan sát C# tạm gọi hàm đếm số chữ số thập phân với `42m`, `1.2300m`,
`-0.125m`, `0.00001m` trên .NET 6.0.36. Kỳ vọng dùng số chữ số tối thiểu
biểu diễn chính xác từng giá trị. Đây là phép đối chiếu kỹ thuật.

Kế hoạch chỉ gồm 26 đường dẫn liên quan. Có 24 tệp chép trực tiếp.
Khi gộp `docs-harness/INDEX.md`, giữ cây và danh sách kế hoạch của Consumer.
Bản xem trước cuối có cả liên kết đến kế hoạch Base dù nội dung kế hoạch
bị loại khỏi đồng bộ. Bỏ riêng tham chiếu và chỉ dẫn kế hoạch Base cho ra
đúng SHA-256 của INDEX đã thử. Với `docs-harness/tickets/README.md`,
giữ nguyên hướng dẫn dự án, chèn phần bằng chứng runtime và liên kết về
INDEX. Xung đột tại tệp này vẫn cần duyệt nếu nâng cấp thật. Không đổi mốc.

| Nhóm phát hiện của cùng checker | Trước | Sau lần thử cuối |
| --- | ---: | ---: |
| Liên kết định tuyến hướng dẫn | 35 | 34 |
| Cây thư mục | 69 | 69 |
| Hồ sơ ticket | 3 | 3 |
| DoD | 2 | 2 |
| Liên kết tài liệu | 58 | 58 |
| **Tổng** | **167** | **166** |

Cả hai lần kiểm tra đầy đủ đều trả mã 1. Bản đầu tạo thêm một lỗi thiếu
README cục bộ. Đã sửa lệnh `init` và thử lại từ bản sao mới. Không còn
phát hiện mới khi đối chiếu từng mục. Lần chạy lại giữ nguyên 13 tệp được
bảo vệ sau thiết lập. Trên repo thật, HEAD, trạng thái Git, mốc Base và
3.671 hash đầu vào không thay đổi. Giữ các phát hiện lịch sử riêng, đối
chiếu từng mục với tài liệu gốc trước khi sửa. Bản sao thiếu phần lớn
mã ứng dụng nên các liên kết ra ngoài cần kiểm tra trong checkout đầy đủ.

## Điều kiện phát hành

Bản xuất từ `a2f9e1d` cộng phạm vi đã chọn loại #219 và handoff cá nhân.
Checker Base xác nhận 40 skill, 303 tệp đồng nhất và 6 kết quả Registry
CURRENT với PASS đã lưu. Không chạy lại solver. Công cụ kiểm tra chung của
Skill Creator từ chối khóa `disable-model-invocation` có từ trước ở
ticket-solving. Giữ nguyên hợp đồng gọi skill của repo và kiểm tra trực tiếp.

Remote `b801fa7` và local có chung tổ tiên `c5ce828`, sau đó dùng trùng
#212–#214 cho sáu hồ sơ khác nhau. Đây là kết luận tại thời điểm #230.
Sau đó, chủ repo duyệt [ánh xạ theo từng nguồn](base-history-reconciliation.md)
trong [kế hoạch #231](../../docs-harness/plans/completed/1222-reconcile-base-histories.md).
Việc phát hành và nâng cấp Consumer thật vẫn cần quyết định riêng.
