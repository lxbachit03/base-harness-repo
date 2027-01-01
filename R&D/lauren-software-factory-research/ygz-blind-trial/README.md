# YGZ · Cả hai nhóm đều tìm đúng lỗi Coupon

**Giữ nguyên cách hướng dẫn hiện tại.** Trong bốn phiên độc lập ngày 20/12/2026,
cả hai nhóm đều chấp nhận bản đạt bộ chấm và phát hiện bản lỗi. Nhóm có
thêm chỉ dẫn dùng nhiều hơn 18,1% tổng token. Khi loại phần đầu vào được
cache, chiều chênh lệch đảo lại. Chưa đo được chi phí bằng tiền.

Đây là thử nghiệm [#212](../../../harness-improvements/1220-ygz-blind-verification-trial.md)
theo [nghiên cứu Software Factory](../reports/Borrow%20pstack's%20proof%20loop%20and%20leave%20its%20autonomous%20workflow.md).
Nó đo giá trị tăng thêm của một chỉ dẫn ngắn khi đã có công cụ chạy C#.
Chưa đánh giá một bản đồ tính năng hoàn chỉnh hay lợi ích của việc cung cấp
công cụ cho dự án vốn chưa có cách kiểm tra.

## Mỗi phiên chỉ thấy một bản triển khai

[Quy trình và lời giao việc](protocol.md) cùng [tiêu chí](rubric.json)
được khóa trước khi giao việc. SHA-256 của [lock.json](lock.json) là
`646f432e37e02a6581ed03b0920a0dcff59f0fc6500364b1c5dc9caf7ecc7d42`.
Tệp này giữ mã băm của [phân nhóm](draw.json), [kết quả chuẩn](preflight.json),
đầu vào và cây tệp mỗi phiên.

- **Nhóm A** đọc ticket với cách chạy bộ quan sát và dữ liệu mẫu đã có.
- **Nhóm B** nhận thêm 247 ký tự, gồm dòng trống. Chỉ dẫn nối việc chia
  coupon với giỏ mẫu, cách tính số xu từng dòng độc lập, thứ tự khi hòa
  và dòng bằng chứng cần dẫn.
- Hai đợt chạy, mỗi đợt có một phiên mỗi nhóm. Đảo thứ tự nhóm và đổi
  bản vá giữa hai đợt. Cả bốn phiên Codex dùng cùng model và mức suy luận,
  định tuyến theo `gpt-6`, không kế thừa hội thoại. Mỗi phiên có 300 giây.
  Không có phiên bị loại, cần trợ giúp hoặc hết giờ.

Dùng Base `83ab39a` và bản YGZ `b144931` cùng
[bản vá Discount](../../formal-methods-skills-research/research_notes/ygz-discount-ticket/coupon-discount.patch).
Các thư mục tạm có tên ngẫu nhiên. Mỗi thư mục có 758 tệp trước khi chạy,
gồm 185 tệp nguồn YGZ. So sánh từng cặp trước khi chạy chỉ thấy khác nhau
ở `ticket.md` theo nhóm và `CalculatePrice.cs` theo bản vá. Nhãn, đáp án
và bộ chấm nằm ngoài bốn thư mục. Người điều phối biết thiết kế. Giới hạn
truy cập dựa trên hướng dẫn và thư mục riêng. Không có cô lập ở cấp hệ điều hành.

## Hai bản vá có hành vi khác nhau trên cùng bộ ca

Biên dịch lại mã Shared của YGZ trên Windows bằng .NET SDK 10.0.302,
đích net8.0, chạy trên .NET 10.0.10. Cùng 175 gói từ nguồn cục bộ.
[Bộ chấm phân số](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/score.py)
và mã băm đầu ra khớp với [thí nghiệm trước](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md).

| Phiên bản | Đạt trên 2.354 ca | Trượt |
| --- | ---: | ---: |
| Nền, chỉ dùng làm mốc cho bộ chấm | 632 | 1.722 |
| [M-final](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/M-draft.patch), bản cuối trùng bản nháp | 2.354 | 0 |
| [Control](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/control.patch), làm tròn từng dòng độc lập | 1.752 | 602 |

“Đúng” chỉ có nghĩa là đạt bộ ca theo [quy ước của ticket thử nghiệm](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md).
Quy ước này chưa xác lập chính sách sản phẩm YGZ hoặc WeCopyTrade.BE.

## Cả bốn kết luận đều có bằng chứng chạy được

| Đợt | Phiên | Nhóm | Bản vá sau khi mở nhãn | Kết luận | Số giỏ | Giây tới bài nộp | Tổng token |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 | `w29e7d4` | A | M-final | PASS | 17 | 83,008 | 275.571 |
| 1 | `w449233` | B | Control | FAIL | 10 | 76,438 | 269.212 |
| 2 | `w7c8232` | B | M-final | PASS | 15 | 87,568 | 344.246 |
| 2 | `wcec4b6` | A | Control | FAIL | 10 | 70,784 | 243.979 |

[Bài nộp](runs.json) và [điểm replay](scores.json) có hai ý nghĩa khác nhau.
Báo FAIL đúng cho Control là một lượt rà soát đạt. Mỗi nhóm có hai kết luận
đúng kèm quan sát, một lần phát hiện bản lỗi, không báo nhầm trên bản đạt.
Cả bốn giữ nguyên tệp ngoài `scratch/` và không hỏi lại. Cả hai phiên B
đều nhận được toàn văn chỉ dẫn trong kết quả đọc ticket.

**Trường hợp dễ thấy.** Giảm một xu trên ba dòng cùng giá một đơn vị tiền.
Theo thứ tự đầu vào, tiền giảm phải là `[1,0,0]` xu. Control trả
`[0,0,0]`. Giỏ cần trả 2,99 trong khi cộng các dòng được 3,00.
Cả hai phiên gặp Control đều nêu đúng lỗi này ở hàng 0 của giỏ mẫu.

**Trường hợp sát ngưỡng.** Cả bốn phiên đều tự chọn giỏ có giá
`9999999999999999.99` với mức giảm `50.000000000001%`. Giảm chính xác
`5000000000000099.9949999999999999`, nên làm tròn thành
`5000000000000099.99`. Control trả `5000000000000100.00`. Cả hai phiên
gặp bản lỗi đều nhận ra chênh lệch này. Hai phiên gặp M-final còn kiểm tra
trường hợp hai phần dư chỉ lệch một đơn vị và cùng khóa dòng hàng.

[8 lượt chạy C#](batches.json) có 52 đầu vào, tương ứng 33 đầu vào khác nhau
khi so sánh toàn bộ dữ liệu. [Chạy chéo](comparison.json) tất cả đầu vào
trên cả hai bản vá cho 17 lượt khác kỳ vọng ở Control, 0 lượt ở M-final.
Các số này bao gồm đầu vào lặp, không phải số lỗi riêng biệt. Mọi quan sát
gốc đều khớp khi chạy lại trên đúng mã nguồn.

## Nhóm B không đạt điều kiện mở rộng đã chốt

| Số đo từ [thống kê phiên](metrics.json) | A | B |
| --- | ---: | ---: |
| Tổng token hai phiên | 519.550 | 613.458 |
| Trong đó đầu vào được cache | 471.284 | 569.283 |
| Đầu vào chưa cache cộng đầu ra | 48.266 | 44.175 |
| Riêng đầu ra | 4.156 | 4.315 |
| Giây trung bình từ lúc giao đợt đến khi nộp | 76,9 | 82,0 |
| Giây trung bình từ lúc phiên bắt đầu đến khi nộp | 67,1 | 72,5 |
| Số lệnh shell | 17 | 19 |

Dùng số tích lũy cuối phiên do host báo cho đúng bốn phiên. Tổng token gồm
đầu vào và đầu ra qua các lượt, kể cả đầu vào đọc lại từ cache. Không cộng
cache lần thứ hai. Phần chưa cache cộng đầu ra giảm 4.091 token (8,5%).
Tổng tăng 93.908 token (18,1%). Chênh lệch số lượt gọi công cụ và cache
có thể ảnh hưởng mạnh. Không thể quy toàn bộ chênh lệch cho 247 ký tự.
Chưa tính chi phí của người điều phối và lượt chạy lại độc lập.

Thời gian chính gồm độ trễ giao việc và hai phiên cùng sử dụng máy.
Mỗi tổ hợp chỉ có một lần chạy. Giỏ mẫu đầu tiên đã bộc lộ lỗi và ticket
đã mô tả lệnh, nên khó đo thêm lợi ích của chỉ dẫn. Nếu thử tiếp, chọn
một luồng nhiều bước có kết quả trung gian, chẳng hạn kiểm tra `Pending`
và lượt coupon đang giữ trước khi xác nhận đơn. Dùng bài chưa lộ đáp án.
[Lộ trình Formal Methods](../../formal-methods-skills-research/ROADMAP.md) vẫn tạm dừng.

## Có thể chạy lại C# và chấm lại bài nộp

Lượt kiểm tra dùng Windows, Python 3.14.7, Git và môi trường .NET trên.
Chạy từ gốc Base.
Đặt `YGZ_FEED` trỏ tới nguồn NuGet cục bộ có đủ [gói đã dùng](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/environment.json).
Dùng thư mục mới cho mỗi lần chạy.

```powershell
$d = 'R&D/lauren-software-factory-research/ygz-blind-trial'
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-review-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --out "$out"
```

[Chương trình](verify.py) trích nguồn bằng Git, áp bản vá trong bản sao,
biên dịch, so kết quả với dữ liệu đã lưu và chấm lại biên bản bằng
[replay_score.py](../../../.agents/skills/improve-harness/scripts/replay_score.py).
Lệnh không tạo phiên Agent mới. Các đánh giá về nội dung bài nộp cần
người đọc đối chiếu. Mã băm không chứng nhận nguồn gốc dữ liệu. Để lặp
lại hành vi của Agent, cần dùng phiên mới và xáo lại nhãn theo quy trình.
