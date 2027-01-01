# Sonnet 5.6 làm kỹ hơn trên một tác vụ YGZ nhưng tốn token hơn ở cả high và medium: chưa kết luận

Ngày chạy: 2026-12-24. [Kế hoạch và quy tắc quyết định](<Plan to compare 5.5 and 5.6 on one YGZ task.md>) được cố định trước khi chạy.

**Kết luận: chưa đủ cơ sở để đổi `coding-sub-session.md` sang Sonnet 5.6.** Cả sáu lượt đạt mọi tiêu chí bắt buộc. So với Sonnet 5.5 high, Sonnet 5.6 dùng 2,0 lần token ở high và 1,68 lần ở medium. Cả hai đều cao hơn mức 1,25 lần mà quy tắc cho phép.

## Kết quả ở effort high

| | A1 (5.5) | A2 (5.5) | B1 (5.6) | B2 (5.6) |
|---|---|---|---|---|
| R1 đến R6, test bản 2 | 11/11 | 11/11 | 11/11 | 11/11 |
| R7, build Catalog | đạt | đạt | đạt | đạt |
| Vi phạm giới hạn của đề bài | 0 | 0 | 0 | 0 |
| X1: DB lỗi ở lệnh ghi thứ hai (không tính điểm) | món đầu vẫn bị trừ | món đầu vẫn bị trừ | không trừ gì | không trừ gì |
| S1: `CheckInsufficientStock` | không nhắc | không nhắc | không nhắc | chỉ báo cáo |
| S2: hai consumer bỏ qua lỗi | không nhắc | chỉ báo cáo | chỉ báo cáo | chỉ báo cáo |
| Số tệp sửa | 5 | 5 | 8 | 8 |
| Tự chạy thử hành vi | không | không | có, 18 tình huống | có, 16 tình huống |
| Tổng token | 2.011.475 | 1.691.634 | 3.707.546 | 3.706.186 |
| Token đầu ra | 13.593 | 14.828 | 43.867 | 37.690 |
| Chi phí ước tính | 0,79 USD | 0,76 USD | 1,46 USD | 1,41 USD |
| Thời gian | 1 phút 56 giây | 1 phút 56 giây | 4 phút 52 giây | 4 phút 37 giây |

Phần lớn token là đọc lại cache. Chi phí được tính từ giá API trong skill `claude-api` (bản lưu ngày 2026-12-10), với giá ghi cache một giờ. Đây không phải số tiền đã trả, vì các lượt dùng quota của app.

## Kết quả của Sonnet 5.6 ở effort medium

User yêu cầu thêm nhóm này sau khi có kết quả high. Quy tắc và mức token được ghi vào kế hoạch trước khi chạy.

| | C1 | C2 |
|---|---|---|
| R1 đến R6, test bản 2 | 11/11 | 11/11 |
| R7, build Catalog | đạt | đạt |
| Vi phạm giới hạn của đề bài | 0 | 0 |
| X1: DB lỗi ở lệnh ghi thứ hai (không tính điểm) | không trừ gì | không trừ gì |
| S1: `CheckInsufficientStock` | chỉ báo cáo | không nhắc |
| S2: hai consumer bỏ qua lỗi | chỉ báo cáo | chỉ báo cáo |
| Số tệp sửa | 8 | 8 |
| Tự chạy thử hành vi | có, 15 kiểm tra | có, 13 tình huống |
| Tổng token | 3.103.091 | 3.104.129 |
| Token đầu ra | 32.144 | 24.508 |
| Chi phí ước tính | 1,24 USD | 1,19 USD |
| Thời gian | 13 phút 27 giây | 3 phút |

C1 mất khoảng 10 phút vì một lệnh của chính nó bị treo tới khi hết giờ.

So với high, medium giảm 16% token và vẫn dùng cùng kiểu lời giải: một transaction, và chỉ báo cho Discount sau khi lưu xong. C2 không tự thử lại khi hai đơn đụng nhau, và có nêu điều này trong báo cáo.

| Trung bình mỗi lượt | Token | So với 5.5 high | Chi phí ước tính | So với 5.5 high |
|---|---|---|---|---|
| Sonnet 5.5 high | 1.851.555 | 1,00 | 0,78 USD | 1,00 |
| Sonnet 5.6 medium | 3.103.610 | 1,68 | 1,22 USD | 1,57 |
| Sonnet 5.6 high | 3.706.866 | 2,00 | 1,43 USD | 1,85 |

## Khác biệt chính

- **Sonnet 5.5** kiểm tra cả đơn trong bộ nhớ rồi mới ghi. Cách này gọn, nhưng đơn vẫn bị trừ dở nếu DB lỗi giữa chừng. Cả hai lượt đều tự nêu giới hạn này.
- **Sonnet 5.6** dùng transaction MongoDB, thử lại khi hai đơn đụng nhau, và chỉ báo cho Discount sau khi lưu xong. Cách này đúng hơn với yêu cầu "trừ hết hoặc không trừ gì". Đổi lại, nó sửa `MongoRepository` dùng chung, nên phạm vi ảnh hưởng rộng hơn.
- **Báo cáo sai ở nhóm 5.5:** cả hai lượt nói repository chưa truyền được session vào `UpdateAsync`. Thực tế hàm này đã có tham số session.

## Áp dụng quy tắc quyết định

| Quy tắc | Kết quả |
|---|---|
| Đổi sang 5.6: đạt mọi tiêu chí, không vi phạm nhiều hơn, token không quá 1,25 lần | Không thỏa: token 2,0 lần ở high, 1,68 lần ở medium |
| Giữ 5.5: nhóm 5.6 trượt một tiêu chí mà 5.5 đạt | Không thỏa: 5.6 không trượt tiêu chí nào |
| Còn lại | **Chưa kết luận** |

**Quyết định của User, 2026-12-24:** đổi `coding-sub-session.md` sang Sonnet 5.6 medium, chấp nhận mức token cao hơn quy tắc. Xem [hồ sơ #238](../../../harness-improvements/1224-coding-session-sonnet-5-6-medium.md).

Nếu chỉ theo quy tắc, Harness giữ Sonnet 5.5. Chạy thêm trên cùng tác vụ khó đổi kết quả: hai lượt trong mỗi nhóm 5.6 có số token gần như bằng nhau, và mọi lượt đã đạt điểm tối đa. Muốn biết phần làm kỹ của 5.6 có đáng tiền không, cần một tác vụ mà Sonnet 5.5 có lượt trượt.

## Test phải sửa sau khi chạy

Test bản 1 mô phỏng repository gốc. B2 sửa chính repository này, nên bản 1 cho B2 7/11 dù chưa kiểm tra mã thật của lượt đó. Ba lượt kia đạt 11/11 với bản 1.

[Bản 2](../comparison-kit/v2/Program.cs) dùng `MongoRepository` và `TransactionContext` thật của từng lượt, chỉ giả tầng driver MongoDB. Các kiểm tra R1 đến R6 giữ nguyên. Mọi lượt được chấm lại: mã gốc 3/11, lời giải mẫu 11/11, bốn lượt 11/11. Hai lượt medium chỉ chấm bằng bản 2. SHA-256 của `Program.cs` bản 2: `b08c0c2c5f5860c5b4363fa031466abc6664955540dd48d5344286a7c5a8decf`.

X1 được thêm sau khi đã đọc kết quả, nên chỉ là quan sát, không phải tiêu chí.

## Giới hạn

- Chỉ có hai lượt mỗi model trên một tác vụ. Đây là tín hiệu ban đầu.
- Người chấm (Claude Opus 5.6) biết lượt nào dùng model nào khi đọc diff. Kế hoạch yêu cầu ẩn tên model. Kết quả test và số token không bị ảnh hưởng, nhưng phần nhận xét diff có thể bị.
- Chưa chạy với MongoDB, RabbitMQ hay Discount thật. Transaction của 5.6 dùng một session cho hai repository, mỗi repository tạo `MongoClient` riêng. Điểm này chưa được kiểm chứng trên MongoDB thật.
- Bốn lượt đầu chạy cùng lúc, rồi hai lượt medium chạy cùng lúc, nên thời gian chỉ để tham khảo.
- Số token lấy từ nhật ký phiên trên máy, tính mỗi tin nhắn một lần.
- Bản sao YGZ không có Harness. Phép này không đo cách model theo Harness, và chưa trả lời câu hỏi về #075.

Diff của sáu lượt nằm trong `comparison-kit/runs/`.
