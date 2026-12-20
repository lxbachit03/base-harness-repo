# YGZ Checkout · Cả hai nhóm nhận ra lỗi bị che khuất sau khi Basket chạy lại

**Giữ nguyên Harness mặc định.** Trong so sánh bổ sung, cả hai nhóm đều phân loại đúng hai bản vá và nêu được thời điểm sai. Chỉ dẫn thêm không cải thiện độ chính xác trong mẫu này. Nhóm nhận chỉ dẫn dùng nhiều hơn 7,1% tổng token. **So sánh ban đầu thiếu một cặp hợp lệ** vì gián đoạn phiên. Dữ liệu bổ sung chỉ giúp mô tả kết quả.

Thử nghiệm [#213](../../../harness-improvements/1220-ygz-checkout-blind-review.md) ngày 20/12/2026 tiếp nối [#212](../ygz-blind-trial/README.md). Nó đo giá trị tăng thêm của một chỉ dẫn khi tất cả Agent đều có bộ quan sát. Không thể từ đó kết luận hiệu quả của việc trang bị bộ quan sát cho dự án chưa có công cụ này.

## Trạng thái cuối không cho biết dịch vụ nào đã xử lý sự cố

Dùng YGZ `b144931` và bốn bản vá của [thử nghiệm phục hồi #186](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md). Ở ca `lost-after`, Ordering đã lưu đơn trị giá 199. Phản hồi bị mất. Bản ghi coupon cũ không còn dữ liệu để gửi lại yêu cầu. Theo [quyết định đối soát](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/decision/12-15-automatic-reconciliation.md), Discount vẫn phải tự kiểm tra đơn khớp và xác nhận lượt đã dùng khi Basket ngừng gửi.

Bản lỗi thí nghiệm thêm `AND payload IS NOT NULL` vào truy vấn chọn lượt đến hạn trong `CouponClaims.LeaseDueAsync`. Điều kiện này ngăn bản ghi cũ đi tới nhánh tra cứu đơn đã có. Chỉ bản sao thử nghiệm chứa thay đổi này.

| Thời điểm quan sát `lost-after` | [Bản chuẩn](traces/reference.json) | [Bản cài lỗi](traces/filtered.json) |
| --- | --- | --- |
| Nhận Checkout | HTTP 202, Pending | HTTP 202, Pending |
| Sau khi mất phản hồi, trước đối soát | held, còn 0 lượt, đơn 199 | held, còn 0 lượt, đơn 199 |
| Discount quét khi Basket tạm dừng | **confirmed**, đơn 199 | **held**, đơn 199 |
| Ngay trước khi Basket hoạt động lại | confirmed, Basket Pending | **held dù đã đến hạn**, Basket Pending |
| Sau khi Basket gửi lại | HTTP 200, Confirmed, coupon confirmed | HTTP 200, Confirmed, coupon confirmed |

Đơn không được tạo hai lần trong quan sát này. Lỗi là lượt coupon còn treo khi Discount phải tự phục hồi. Kiểm tra riêng phản hồi cuối, số lượt còn lại hoặc tổng tiền đều bỏ sót lỗi.

## Các nhánh phục hồi còn lại cho cùng kết quả

Cả hai bản đều trải qua 15 tình huống. Trong 14 yêu cầu được nhận, 8 đơn được xác nhận và 6 lần thất bại phục hồi giỏ. Lần tạo đường dẫn thanh toán bị từ chối trước khi nhận yêu cầu trả HTTP 400, giỏ không đổi.

| Tình huống | Kết quả đã đối chiếu |
| --- | --- |
| `lost-before` | Discount tiếp tục công việc, đơn 199 được tạo và xác nhận trước khi Basket chạy lại. |
| `lost-rejected` | Ordering từ chối chắc chắn. Discount hoàn một lượt. Basket sau đó báo Failed và hoàn hàng đúng một lần. |
| `unknown` | Trong lúc chưa biết kết quả, lượt vẫn held, tồn khả dụng bằng 0 và giỏ Pending. Khi Ordering trở lại, Discount xác nhận đơn 199 trước Basket. |
| `merge` | Hai đơn vị A được hoàn vào ba A mới. Giỏ và cache giữ A × 5, B × 1, C × 4. |
| `raceA` và `raceB` | Một người dùng được lượt cuối. Bên còn lại nhận lại hàng. Người thắng có thể thay đổi giữa các lần chạy. |

Hàm [chờ kết quả trên web](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/client-replay.mjs) đọc 14 kết quả, gồm 8 xác nhận và 6 thất bại trên cả hai bản. Nó chỉ thấy trạng thái mà controller trả về.

## Đã khóa đầu vào và tiêu chí trước khi giao việc

[Quy trình](protocol.md) dùng Base `0599e96`, cùng [ticket](ticket.md), [bộ quan sát](probe.py.txt), model, mức suy luận và [tiêu chí](rubric.json). Nhóm A giữ nguyên ticket. Nhóm B nhận thêm 265 ký tự, hướng dẫn lần theo bốn thời điểm và đối chiếu dữ liệu của ba dịch vụ. Mỗi phiên chỉ thấy một bản vá. Mỗi bản sao có 1.269 tệp. Kiểm tra từng cặp chỉ phát hiện khác biệt theo nhóm ở ticket và theo bản vá ở mã Discount cùng DLL tương ứng.

SHA-256 của [khóa thí nghiệm](lock.json) là `4ed9d9cd019b360d2f710f52a796f10d87721d12e6ba350c228e7ebd50d82657`. Tệp này ghi mã băm [phân nhóm](draw.json) trước khi chạy. Phiên không kế thừa hội thoại. Người điều phối biết thiết kế. Dùng thư mục riêng và kiểm tra lệnh đã chạy, không có cách ly ở cấp hệ điều hành. Không thấy truy cập đáp án trong các lệnh. Các tệp ngoài `scratch/` giữ nguyên mã băm.

### Kết quả ban đầu chưa đủ để so sánh hai nhóm

[Biên bản gốc](primary-runs.json) và [điểm gốc](primary-scores.json) giữ đủ bốn lần giao việc. Trạng thái PASS của bộ chấm nghĩa là Agent đánh giá đúng. Việc chỉ ra bản vá sai bằng kết luận FAIL là một câu trả lời đạt.

- `v96f5d9` hết hạn mức trước lệnh đầu tiên. Không có số token hoặc bài nộp.
- `v51742c` khởi động sau khi người dùng tiếp tục, ngoài cửa sổ 360 giây của đợt đầu. Phiên ghi nhận xét hai lần rồi host báo lỗi kiểm duyệt prompt khi trả lời. Giữ nhận xét đầu và [quan sát](traces/v51742c.json) để tra cứu. Không tính phiên này vào cặp hợp lệ.
- Hai phiên đợt hai đều đạt. Tổng cộng 2 PASS và 2 INCONCLUSIVE. Hai lượt hợp lệ nhìn hai bản vá khác nhau.

### So sánh bổ sung có đủ bốn tổ hợp

[Phương án xử lý gián đoạn](interruption.md) và [phân công chạy bù](recovery.json) được ghi trước khi nhận bài nộp đầu tiên. Chạy lại cả cặp bị gián đoạn bằng hai phiên mới. So sánh dưới đây dùng hai phiên đợt hai và hai phiên chạy bù. Tổng cộng có sáu lần giao việc, trong đó hai phiên đợt hai xuất hiện ở cả hai bảng chấm.

| Phiên | Nhóm | Bản vá | Agent kết luận | Giây đến lúc nộp | Tổng token |
| --- | --- | --- | --- | ---: | ---: |
| [v723cc1](traces/v723cc1.json) | A | Chuẩn | PASS | 105,787 | 566.442 |
| [v3b5b58](traces/v3b5b58.json) | A | Cài lỗi | FAIL đúng AC3 | 94,040 | 759.016 |
| [v45807b](traces/v45807b.json) | B | Chuẩn | PASS | 121,120 | 881.324 |
| [vcb517e](traces/vcb517e.json) | B | Cài lỗi | FAIL đúng AC3 | 101,649 | 537.667 |

Cả bốn [nhận xét](supplement-runs.json) đều dẫn quan sát cho bốn AC. [Bộ chấm](supplement-scores.json) ghi 4 PASS, không có báo nhầm. Hai phiên gặp lỗi đều chỉ ra điều kiện lọc sai, đơn đã lưu, lượt vẫn held trước Basket và nguyên nhân trạng thái cuối trông hợp lệ. Hai phiên B đều nhận được hướng dẫn qua kết quả đọc ticket. Hai phiên A cũng tự đối chiếu các mốc trung gian.

| Chỉ số trong [thống kê phiên](metrics.json) | A | B |
| --- | ---: | ---: |
| Phân loại đúng, kèm bằng chứng | 2/2 | 2/2 |
| Tổng token | 1.325.458 | 1.418.991 |
| Trong đó đầu vào được cache | 1.227.279 | 1.318.150 |
| Đầu vào chưa cache cộng đầu ra | 98.179 | 100.841 |
| Giây trung bình từ lúc giao đợt | 99,9 | 111,4 |
| Giây trung bình từ lúc phiên bắt đầu | 89,4 | 101,4 |

Tổng token là số tích lũy cuối phiên của host, đã gồm đầu vào cache. Nhóm B dùng ít hơn 221.349 token trên bản lỗi nhưng nhiều hơn 314.882 token trên bản chuẩn. Chênh lệch chung là +93.533 token. Nếu bỏ đầu vào cache, chênh lệch là +2.662 token (+2,7%). Phiên muộn có 775.405 token được ghi riêng. Không tính chi phí người điều phối và các lần kiểm tra độc lập. Không có số tiền thực trả.

Mỗi tổ hợp chỉ có một lần chạy đúng thời hạn. Cache, thứ tự khởi động, cách đọc mã và tải máy đều có thể tác động. Không thể quy thay đổi chi phí cho riêng câu hướng dẫn. Nếu cần đánh giá thêm, nên thử một luồng chưa có sẵn lệnh kiểm chứng rõ ràng và phân tách lợi ích của công cụ với lời nhắc.

## Cách xác minh kết quả

[Lần dựng lại từ bản sao sạch](verification.json) khớp cả năm tệp quan sát của Agent sau khi chuẩn hóa. Mỗi bản build có 53 cảnh báo C# và 0 lỗi. Node cảnh báo thiếu khai báo loại module khi đọc TypeScript rồi chạy thành công. Không thay cấu hình dự án để ẩn cảnh báo.

[Chương trình chạy lại](replay.py) dùng [bộ kiểm tra #186](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/verify.py) và [bộ chấm Agent](../../../.agents/skills/improve-harness/scripts/replay_score.py).
Bộ thu dữ liệu dùng chung ghi thêm hai mốc. Nó không đợi riêng ca `lost-after` đạt rồi mới xuất bằng chứng. Nhờ vậy cả bản lỗi cũng được quan sát đến cuối. Phép đối chiếu giữ yêu cầu AC3 của #186, chuẩn hóa vai thắng thua và bỏ cờ thời gian khi lượt chưa cần quét hoặc đã kết thúc.

Trên Windows, dùng bản Git YGZ có commit đã ghim, nguồn NuGet cục bộ và Docker với [image PostgreSQL đã lưu](../../formal-methods-skills-research/research_notes/ygz-coupon-ticket/observe.py). Môi trường nghiên cứu dùng Python 3.14.7, SDK .NET 10.0.302, đích net8.0, runtime 10.0.10, Node 22.23.1 và PostgreSQL 15.18. Chạy từ gốc Base, với `YGZ_FEED` trỏ đến nguồn gói có sẵn.

```powershell
$d = 'R&D/lauren-software-factory-research/ygz-checkout-trial'
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-flow-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/replay.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out"
```

Lệnh tạo bản sao tạm, biên dịch C#, chạy PostgreSQL mới qua loopback, kiểm tra quan sát, chạy hàm chờ của web và chấm lại các dữ kiện đã ghi. Nó không gọi lại Agent. Người đọc cần kiểm tra nhận xét và phạm vi bằng chứng. Dữ liệu chỉ bao phủ controller, các đường lưu trữ đã gọi và MassTransit trong bộ nhớ. Cần môi trường được phép riêng cho trình duyệt, gateway, RabbitMQ, Redis, cổng thanh toán và sự cố tiến trình thực.
