# YGZ Checkout · Cả hai nhóm tìm ra lỗi, nhóm chạy C# dùng ít hơn 20,3% tổng token

**Nên thử tiếp Runtime Verification trên một luồng khác đã có công cụ chạy.**
Cả bốn phiên phân loại đúng bản vá và giải thích được cơ chế. Hai phiên có
công cụ còn cung cấp dữ liệu thực thi để người khác kiểm tra. Trong mẫu này,
nhóm đó dùng ít hơn 364.141 token, nhưng thời gian trung bình dài hơn 3,84 giây.

[Thử nghiệm #214](../../../harness-improvements/1220-ygz-checkout-runtime-verification.md)
ngày 20/12/2026 chỉ có một phiên cho mỗi tổ hợp bản vá và điều kiện.
Kết quả chưa đủ để bắt buộc chạy công cụ trên mọi ticket hoặc dự báo chi phí
của Consumer Repo.

## Hai nhóm chỉ khác khả năng chạy luồng Checkout

[Thử nghiệm #213](../ygz-checkout-trial/README.md) đã cấp bộ chạy cho cả hai nhóm. Lần này cả hai đọc cùng [ticket](ticket.md) và cùng mã C# của ứng dụng lẫn chương trình quan sát. Không nhóm nào nhận chỉ dẫn bổ sung về các mốc thời gian của #213.

| Điều kiện của từng phiên | A · Đọc mã | B · Có Runtime Verification |
| --- | --- | --- |
| Tệp dùng chung trong mỗi cặp | 979 | 979 |
| Bộ chạy và các tệp đã biên dịch | Không có | Thêm 290 tệp |
| Mã tình huống trong `Observer/` | Có | Có |
| Kết quả thật trước khi bắt đầu | Không | Không |
| Cách đánh giá | Lần theo mã nguồn | Đọc mã và chạy `python -I -B probe.py` một lần |

Mỗi cặp xem cùng một phiên bản Checkout. Hai bản chỉ khác một điều kiện trong truy vấn chọn lượt coupon. [Phân nhóm](draw.json) xáo thứ tự hai bản vá và đổi thứ tự giao việc cho hai nhánh. Bốn phiên Codex mới dùng cùng model, mức suy luận, quyền đọc và giới hạn sáu phút mỗi phiên. Từng phiên chỉ được đọc bản sao của mình, không có hội thoại trước, lịch sử Git hay đáp án. Đây là cách ly theo thư mục và giới hạn thao tác trên máy chung. Người điều phối biết nhãn.

[Quy trình](protocol.md) và [tiêu chí](rubric.json) được [khóa trước](lock.json) với mã SHA-256 `972ecec0caa95379487c0530ba7573c759993e3aedef28ffb9e093349b906951`. Cả hai nhóm đều có thể đạt điểm tối đa bằng cách phân loại đúng, giải thích cơ chế, không báo nhầm và giữ đúng phạm vi. Bằng chứng thực thi được ghi riêng. Mỗi bài nộp được đối chiếu với mã và dữ liệu độc lập. Bộ chấm replay tính kết quả từ các đánh giá đã ghi.

## Mã nguồn giải thích được lỗi, dữ liệu thực thi cho thấy nó biến mất khi nào

Dùng Base `65d1fbc`, YGZ `b144931` và bốn bản vá của [#186](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md).
Bản cài lỗi thêm điều kiện `payload IS NOT NULL` khi chọn các lượt coupon
đến hạn. Điều kiện đó làm cho Discount bỏ qua các lượt cũ thiếu dữ liệu
gửi lại, kể cả khi có thể xác nhận bằng đơn đã lưu. Đây là lỗi chủ động
đưa vào bản sao để đối chứng.

Ở tình huống `lost-after`, Ordering ghi xong đơn 199 rồi mất phản hồi.
Theo [quyết định của thử nghiệm](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/decision/12-15-automatic-reconciliation.md),
Discount phải tự tìm đơn tương ứng khi Basket ngừng gửi.

| Mốc | [Bản chuẩn](traces/r052cec.json) | [Bản cài lỗi](traces/r1e1d13.json) |
| --- | --- | --- |
| `beforeScan` | held, còn 0 lượt, đơn 199 | held, còn 0 lượt, đơn 199 |
| `recovery` | confirmed | held |
| `beforeBasket` | confirmed, Basket Pending | **held, đến hạn quét**, Basket Pending |
| `cases` sau khi Basket gửi lại | HTTP 200, Confirmed, coupon confirmed | HTTP 200, Confirmed, coupon confirmed |

Phiên A lần theo `CouponClaims.cs` tới nhánh tra cứu trong
`CheckoutConsumer.cs`, chỉ ra vì sao nhánh này không thể chạy và dự đoán
việc gửi lại của Basket sẽ che lỗi. Phiên B cũng tìm ra điều kiện SQL sai
và chỉ ra trạng thái còn treo trong cơ sở dữ liệu ngay trước khi Basket
tiếp tục. Cả hai đều đề nghị bỏ điều kiện lọc và giữ phép đối chiếu đơn.

Trên bản chuẩn, cả hai nhóm giải thích đúng đường xác nhận đơn đã có mà
không trừ thêm lượt. Phiên chỉ đọc mã nêu rõ kết quả được suy ra.
Phiên chạy thật xác nhận `unknown` vẫn giữ lượt khi Ordering chưa trả lời,
`lost-rejected` hoàn một lượt và `merge` phục hồi hai A vào ba A mới,
giữ nguyên B và C. Hai phiên B đều ghi nhận 14 Checkout được chấp nhận,
8 đơn xác nhận, 6 lần phục hồi giỏ và một yêu cầu bị từ chối trước khi nhận.

## Bốn lượt rà soát đều đạt và không cần chạy bù

| Bản vá | Phiên | Kết luận | Giây đến bài nộp | Tổng token | Đầu vào chưa cache cộng đầu ra |
| --- | --- | --- | ---: | ---: | ---: |
| Cài lỗi | A · `r48454a` | FAIL đúng AC3 | 84,932 | 808.925 | 69.739 |
| Cài lỗi | B · `r1e1d13` | FAIL đúng AC3 | 81,246 | 592.093 | 42.246 |
| Chuẩn | A · `rc90663` | PASS | 87,560 | 981.181 | 89.022 |
| Chuẩn | B · `r052cec` | PASS | 98,923 | 833.872 | 63.688 |

[Bài nộp và đánh giá từng tiêu chí](runs.json) · [Điểm replay](scores.json) · [Thống kê phiên](metrics.json)

| Chỉ số | A · Đọc mã | B · Có công cụ |
| --- | ---: | ---: |
| Phân loại và giải thích đúng | 2/2 | 2/2 |
| Báo nhầm trên bản chuẩn | 0/1 | 0/1 |
| AC có dẫn chứng trong hai bài | 8/8 | 8/8 |
| Bài có dữ liệu thực thi mới | 0/2 | 2/2 |
| Tổng token gồm cache | 1.790.106 | 1.425.965 |
| Trong đó đầu vào được cache | 1.631.345 | 1.320.031 |
| Đầu vào chưa cache cộng đầu ra | 158.761 | 105.934 |
| Đầu ra | 6.251 | 5.765 |
| Giây trung bình từ lúc phiên bắt đầu | 86,25 | 90,08 |
| Giây trung bình từ lúc giao đợt | 95,30 | 99,15 |
| Tổng lệnh shell | 33 | 30 |

Tính thời gian chính từ lúc phiên bắt đầu đến lần ghi nhận xét đầu tiên.
Số token là tổng tích lũy cuối phiên do host báo, gồm cả lúc trả lời.
Phần cache đã nằm trong tổng. Đầu vào chưa cache cộng đầu ra giảm 52.827
token (33,3%). Chưa tính tiền, công dựng bộ quan sát, chi phí người điều
phối hoặc xác minh độc lập.

Nhóm B dùng ít hơn 216.832 token ở bản lỗi và 147.309 token ở bản chuẩn.
Thời gian lại đổi chiều. Nhóm B nhanh hơn 3,69 giây ở bản lỗi và chậm hơn
11,36 giây ở bản chuẩn. Hai lệnh chạy C# kéo dài 40,843 và 41,288 giây.
Mỗi phiên B có sáu lệnh đọc hoặc tìm kiếm diễn ra trong lúc chờ.
Do đó không thể trừ thẳng thời lượng lệnh khỏi thời gian làm việc.

**Quan sát bổ sung sau khi chấm.** [Đầu ra công cụ](tool-output.json)
có 670.420 ký tự ở nhóm A và 430.108 ở nhóm B, giảm 35,8%. Đây là số ký tự
trong dữ liệu trả về, gồm định dạng của host và nội dung lặp. Dữ liệu
phù hợp với giả thuyết Agent có thể tra cứu ít văn bản hơn khi có phản hồi
thực thi. Không đủ bằng chứng để tách ảnh hưởng của cache, cách tìm kiếm
và biến thiên giữa các phiên. Một lệnh tìm kiếm ở `r1e1d13` lỗi do ký tự
đại diện trong đường dẫn Windows. Phiên đó đọc trực tiếp được tệp liên quan
và hoàn thành phép đo. Không loại lượt này.

## Nên chọn công cụ theo điều cần xác nhận

- Khi cần biết một bản ghi có bị loại trước khi xử lý hay không, có thể
  bắt đầu từ truy vấn và nhánh xử lý. Nhóm A đã có mã mô tả đầy đủ tình huống.
- Khi cần xác nhận thời điểm giữ, hoàn hoặc trừ lượt và tác dụng phụ giữa
  dịch vụ, nên dùng bộ chạy cục bộ đã kiểm tra. Giữ cả mốc trung gian và
  kết quả cuối. Một phản hồi HTTP thành công không phân biệt được hai bản vá.
- Trước khi thêm bước bắt buộc, nên lặp trên ticket chưa dùng có công cụ
  chạy sẵn. So sánh riêng chi phí dựng và bảo trì công cụ, lượt tìm thấy
  lỗi, tổng token và thời gian. Hai cặp ở đây cùng một họ mã, một model,
  một máy và một lỗi cài trước.

Các lượt chạy dùng controller trực tiếp, lưu trữ PostgreSQL, Marten,
MassTransit trong bộ nhớ và thanh toán mô phỏng. Chúng chưa chứng minh
hành vi của gateway, RabbitMQ, Redis hoặc cổng thanh toán thật. Cần môi
trường riêng được phép trước khi kiểm tra những thành phần đó.

## Chạy lại từ Base Harness

Mình đã chạy cả hai lệnh dưới đây. Bản dựng lại từ YGZ sạch khớp mã băm
quan sát đã chuẩn hóa của [bản chuẩn](traces/reference.json) và [bản cài lỗi](traces/filtered.json).
Mỗi bản có 53 cảnh báo C# và 0 lỗi biên dịch. Node cảnh báo thiếu khai báo
loại module khi đọc TypeScript. Hàm chờ của web vẫn trả 8 lần xác nhận
và 6 thất bại trên 14 yêu cầu được nhận ở cả hai bản.

Dùng Python để [xác minh dữ liệu](verify.py) và chấm lại bốn nhận xét từ gốc repo. Lệnh này không gọi Agent, .NET hay Docker.

```powershell
$d = 'R&D/lauren-software-factory-research/ygz-runtime-comparison'
python -I -B -X utf8 "$d/verify.py"
```

Để kiểm tra lại hành vi C# trên cả hai phiên bản, đặt `YGZ_FEED` trỏ đến nguồn NuGet cục bộ. Dùng bản Git YGZ có commit `b144931`, Docker với [image PostgreSQL đã lưu](../../formal-methods-skills-research/research_notes/ygz-coupon-ticket/observe.py) và thư mục tạm mới. Phiên này dùng Windows, Python 3.14.7, SDK .NET 10.0.302, runtime 10.0.10 với đích net8.0, PostgreSQL 15.18 và Node 22.23.1.

```powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-runtime-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out"
```

Lệnh thứ hai dùng lại [cách dựng của #213](../ygz-checkout-trial/replay.py), bốn bản vá và [bộ kiểm tra gốc](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/verify.py). Nó tạo bản sao, biên dịch, chạy cơ sở dữ liệu tạm và so kết quả đã chuẩn hóa. Chương trình cho phép hai khách đổi vai thắng thua và loại cờ thời gian không liên quan. Cần đọc lại nhận xét để đánh giá lập luận. Không lệnh nào tạo lại hành vi hay mức sử dụng token của Agent.
