# YGZ Catalog · Lặp lại thử nghiệm Astra 6.3 medium trên bản vá ẩn nhãn

**Cả hai nhóm trong #222 đều phát hiện và sửa đúng 4/4 lỗi, giữ nguyên
bản đúng và vượt qua 75/75 tình huống ẩn mỗi nhóm.** [#221 với medium](../ygz-inventory-feedback-medium/README.md)
và [#220 với max](../ygz-inventory-repair-feedback/README.md) cũng đạt kết quả này.

Trong cả ba lần, **A** đọc mã và biên dịch. **B** còn được chạy năm
ví dụ trên MongoDB. Cả hai nhóm đều biết đầu vào của các ví dụ.
B thu được bằng chứng thực thi trước khi nộp bài. Mọi chẩn đoán ban đầu
đều đúng nên chưa đo được khả năng giúp Agent sửa một chẩn đoán sai.

## Đối chiếu ba lần chạy

Mỗi hàng gồm năm phiên. Hai cột “Chưa cache” cộng đầu vào chưa cache
với toàn bộ đầu ra tại mốc tương ứng. Tổng token đã tính phần đầu vào
có cache một lần.

| Thử nghiệm · Nhóm | Tổng lúc nộp | Chưa cache lúc nộp | Tổng trọn phiên | Chưa cache trọn phiên | Giây tới khi nộp, trung bình |
| --- | ---: | ---: | ---: | ---: | ---: |
| #222 · medium A | 1.430.082 | 109.041 | 1.584.066 | 110.787 | 82,84 |
| #222 · medium B | 1.351.582 | 134.488 | 1.532.326 | 137.229 | 97,91 |
| #221 · medium A | 1.171.714 | 93.007 | 1.324.173 | 95.601 | 70,54 |
| #221 · medium B | 1.240.619 | 100.246 | 1.399.816 | 102.537 | 93,95 |
| #220 · max A | 2.544.601 | 185.622 | 2.783.053 | 188.399 | 105,12 |
| #220 · max B | 2.772.468 | 179.568 | 3.001.777 | 182.735 | 122,45 |

- **So với #221**, #222 dùng 2.781.664 tổng token tới lúc nộp, tăng 15,3%.
  A tăng 22,1% và B tăng 8,9%. Sáu phiên dùng nhiều token hơn phiên
  tương ứng. Bảy phiên nộp muộn hơn. Đầu vào chưa cache cộng đầu ra
  tăng 26,0% trên cả đợt.
- **So với #220**, #222 giảm 47,7% tổng token tới lúc nộp và 33,3% đầu
  vào chưa cache cộng đầu ra. Cả 10 phiên dùng ít tổng token hơn và
  nộp sớm hơn. Riêng ở B với lỗi đồng thời, đầu vào chưa cache cộng
  đầu ra tăng 2.767 token.
- **Nếu chọn medium B của #222 thay cho max A của #220**, nhóm có bằng
  chứng MongoDB dùng ít hơn 46,9% tổng token và nộp sớm hơn trung bình
  7,20 giây. Cả mức suy luận lẫn quyền thực thi đều thay đổi.

[Đối chiếu từng phiên](comparison.json) ghép theo biến thể, nhóm và đợt.
Mục `pairs` tính #222 trừ phiên tương ứng của #220 và #221.
Mục `B_minus_A` tính chênh lệch giữa hai nhóm trong từng cặp medium.
Mục `pooled_medium` gộp hai lần chạy medium.

## Runtime Verification ảnh hưởng thế nào tới token và thời gian?

| Thay đổi của B so với A tới lúc nộp | Tổng token | Đầu vào chưa cache + đầu ra | Thời gian trung bình |
| --- | ---: | ---: | ---: |
| #220 · max | +9,0% | −3,3% | +17,33 giây |
| #221 · medium | +5,9% | +7,8% | +23,42 giây |
| #222 · medium | −5,5% | +23,3% | +15,08 giây |
| #221 và #222 · medium | −0,37% | +16,2% | +19,25 giây |

Ở #222, B dùng ít hơn 78.500 tổng token, nhưng đầu vào chưa cache cộng
đầu ra cao hơn 25.447 token. Phần đầu vào có cache chiếm 92,81% ở A
và 90,47% ở B. B dùng ít tổng token hơn trong ba cặp.

**Cặp ghi mã đơn đủ làm đổi chiều chênh lệch tổng token.** Riêng cặp
này, B dùng ít hơn A 83.756 token. A biên dịch ba lần. So sánh
[lần sửa đầu](patches/r3d7e07-v2.diff) với [bản nộp](patches/r3d7e07.diff)
cho thấy lần sửa bổ sung chỉ khôi phục dấu BOM UTF-8. Quy tắc đếm phiên
bản vẫn tính lần sửa này. Cả hai bản biên dịch thành công. Chỉ bản cuối
được chấm ẩn trong #222.

Nếu tạm tách cặp này để xem độ nhạy, bốn cặp còn lại dùng 1.098.954
token ở A và 1.104.210 ở B. Khi đó B cao hơn 0,48%. Kết quả chính giữ
đủ năm cặp. Không thể quy toàn bộ chênh lệch cho việc lưu lại tệp.

Gộp #221 và #222, A dùng 2.601.796 tổng token và B dùng 2.592.201 tới
lúc nộp. Tính đến cuối phiên, B cao hơn 0,82%. Đầu vào chưa cache cộng
đầu ra tới lúc nộp lần lượt là 202.048 và 234.734. B nộp muộn hơn ở
**10/10 cặp medium**. Chênh lệch thời gian lặp lại rõ hơn chênh lệch
tổng token.

## Từng cặp của #222

Chẩn đoán ghi trước và sau lần kiểm tra đầu trên bản chưa sửa. Cột ví dụ
cho biết số trường hợp đạt trên MongoDB trước và sau sửa. Dấu gạch
nghĩa là A chỉ được biên dịch. Cột ẩn dẫn đến lịch sử thực thi trên bản nộp.

| Đợt · Biến thể | Nhóm | Phiên và diff | Chẩn đoán | Ví dụ | Ẩn | Vòng sửa | Token tới lúc nộp | Giây |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 · Hết hàng | A | [rabd50f](patches/rabd50f.diff) | DEFECT → DEFECT | — | [15/15](histories/rabd50f.json) | 1 | 210.181 | 61,55 |
| 1 · Hết hàng | B | [rd85a62](patches/rd85a62.diff) | DEFECT → DEFECT | [4/5](practice/rd85a62-1.json) → [5/5](practice/rd85a62-2.json) | [15/15](histories/rd85a62.json) | 1 | 270.478 | 91,09 |
| 2 · Doanh số | B | [r7c4794](patches/r7c4794.diff) | DEFECT → DEFECT | [3/5](practice/r7c4794-1.json) → [5/5](practice/r7c4794-2.json) | [15/15](histories/r7c4794.json) | 1 | 237.934 | 112,02 |
| 2 · Doanh số | A | [r6c1a45](patches/r6c1a45.diff) | DEFECT → DEFECT | — | [15/15](histories/r6c1a45.json) | 1 | 294.126 | 95,41 |
| 3 · Đối chứng | A | r708856 | OK → OK | — | [15/15](histories/r708856.json) | 0 | 297.450 | 79,71 |
| 3 · Đối chứng | B | r525f21 | OK → OK | [5/5](practice/r525f21-1.json) | [15/15](histories/r525f21.json) | 0 | 297.103 | 90,75 |
| 4 · Đồng thời | B | [r193c2e](patches/r193c2e.diff) | DEFECT → DEFECT | [4/5](practice/r193c2e-1.json) → [5/5](practice/r193c2e-2.json) | [15/15](histories/r193c2e.json) | 1 | 298.695 | 101,20 |
| 4 · Đồng thời | A | [r0f1b33](patches/r0f1b33.diff) | DEFECT → DEFECT | — | [15/15](histories/r0f1b33.json) | 1 | 297.197 | 88,06 |
| 5 · Mã đơn | B | [r105e25](patches/r105e25.diff) | DEFECT → DEFECT | [4/5](practice/r105e25-1.json) → [5/5](practice/r105e25-2.json) | [15/15](histories/r105e25.json) | 1 | 247.372 | 94,51 |
| 5 · Mã đơn | A | [r3d7e07](patches/r3d7e07.diff) | DEFECT → DEFECT | — | [15/15](histories/r3d7e07.json) | 2 | 331.128 | 89,47 |

Cả 10 phiên đều đạt [thang điểm](scores.json). Mỗi nhóm khắc phục 17/17
tình huống từng sai và giữ 43/43 tình huống từng đúng trên bốn bản lỗi.
Không có báo lỗi sai ở bản đối chứng. Không có chẩn đoán nào đổi từ sai
sang đúng hay ngược lại. Trên 10 bản nộp, bộ chấm thực hiện 620 lần
giao lệnh và 100 lần dừng tiến trình ứng dụng có chủ đích.

| Bản ẩn nhãn | Quan sát của nhóm B trước sửa | Quan sát sau cùng |
| --- | --- | --- |
| Hết hàng | Gửi lại đơn đã mua hết kho bị báo thiếu hàng | Trả thành công, không ghi thêm |
| Doanh số | Sau gián đoạn và giao lại, số bán của mẫu tăng từ 17 lên 21 cho đơn 2 sản phẩm | Số bán là 19 |
| Đối chứng | Cả năm ví dụ đều đạt | Cả hai Agent giữ nguyên mã |
| Đồng thời | Giao trùng đơn mua 2 sản phẩm làm kho giảm từ 7 xuống 3 | Cả hai lần giao thành công, kho còn 5 |
| Mã đơn | Sau gián đoạn, hệ thống trả thành công dù chưa ghi nhận lần bán | Khi giao lại, kho giảm từ 7 xuống 5, số bán của mẫu tăng từ 17 lên 19 |

Sau chuẩn hóa xuống dòng LF, 6/10 bản nộp trùng mã băm với #221 và
5/10 trùng với #220. Bốn khác biệt với #221 chỉ liên quan đến BOM.
So với #220, còn có một dòng chú thích ở hai bản sửa lỗi đồng thời.
Sau khi tính đến BOM và dòng này, các tệp C# đều khớp bản tương ứng.

## Điều kiện và giới hạn

[Hồ sơ #222](../../../harness-improvements/1221-ygz-inventory-medium-replication.md) và [quy trình](protocol.md)
giữ [ticket](../ygz-inventory-repair-feedback/ticket.md), [lệnh kiểm tra](../ygz-inventory-repair-feedback/check.py),
[thang điểm](../ygz-inventory-repair-feedback/rubric.json) và [thứ tự giao việc](draw.json)
của hai lần trước. Mỗi phiên độc lập có 600 giây, tối đa ba lần kiểm tra
và quyền sửa ba tệp C#. Người điều phối biết phân nhóm. Agent biết mình
có công cụ nào, nhưng không nhận nhãn, lịch sử hội thoại hay bộ chấm ẩn.

[Bản kê](lock.json) đối chiếu 451 tệp chung trong mỗi cặp với Base
`ed7862f` và YGZ `b144931`. Cả 10 cây tệp và bộ 192 gói phụ thuộc khớp
hai lần trước. Mỗi phiên dùng thư mục riêng trên một máy. Ổ E dùng exFAT
và làm tròn thời điểm ghi nên cả 10 phiên chạy trên ổ D dùng NTFS.
Hai lần trước dùng ổ C.

Agent ghi chẩn đoán trước khi kiểm tra mã gốc, ghi quyết định trước khi
sửa, rồi kiểm tra bản đã sửa. Chẩn đoán đúng cần nêu đúng cơ chế.
[Số liệu phiên](metrics.json) lưu model, mức suy luận, mã băm, thời điểm
và hai chẩn đoán. [Bài nộp và nhận xét](runs.json) ghi lý do chấm.
[Bộ chấm](../ygz-inventory-repair-feedback/assess.py) dựng lại từng bản
từ nguồn sạch và chạy [15 tình huống ẩn](hidden.json) trên MongoDB cục bộ
với dữ liệu giả. [Bộ kiểm tra lịch sử](../ygz-inventory-recovery/grade.py)
xét các thứ tự hợp lệ, phản hồi, tồn kho và hai bộ đếm số bán.
[Kết quả kỹ thuật](assessment.json) ghi hồi quy so với [mã trước sửa](../ygz-inventory-repair-feedback/controls/).

Thời gian bắt đầu khi mở từng phiên và kết thúc khi tạo tệp nộp bài.
Khoảng nghỉ 46 phút giữa đợt 3 và 4 nằm ngoài các phiên. Một số lượt
chấm ẩn dùng chung máy với các phiên tiếp theo. A gọi kiểm tra 10 lần,
B gọi 9 lần. Biên dịch chiếm trung bình 28,85 giây mỗi phiên A và 26,73
giây mỗi phiên B. B chạy MongoDB trung bình 25,33 giây.

Dùng bản ghi token đầu tiên sau khi nộp và bản ghi cuối phiên. Loại chi
phí điều phối, chấm độc lập và [hai lượt #220 bị ngắt](../ygz-inventory-repair-feedback/interrupted.json).
Lượng token chưa quy đổi thành tiền. Hai lần chạy medium dùng cùng bốn
lỗi và một đối chứng. Mốc max là dữ liệu lịch sử. Tải máy, cache và thứ
tự khởi chạy có thể ảnh hưởng số đo.

## Khuyến nghị

Có thể bắt đầu bằng medium với ticket tương tự. Dùng Runtime Verification
khi cần bằng chứng về xử lý đồng thời, giao lại hoặc phục hồi sau gián đoạn.
Giữ bước chấm độc lập trước khi chấp nhận bản vá. Chưa có căn cứ đổi
cấu hình chung hay bật công cụ mặc định cho mọi ticket.

Nếu muốn đo khả năng sửa chẩn đoán sai, lần sau có thể giữ hợp đồng
nghiệp vụ và ẩn dữ liệu tái hiện tới khi Agent ghi chẩn đoán đầu tiên.
Sau đó phân ngẫu nhiên quyền xem kết quả chạy. Đây là đề xuất cho thử
nghiệm khác.

## Chạy lại

Tại gốc Base Harness, [trình xác minh](verify.py) tính lại kết quả cả
ba đợt từ bằng chứng đã lưu. Lệnh này không cần Docker, .NET hay Agent mới.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-medium-replication'
python -I -B -X utf8 "$d/verify.py"
~~~

Để dựng lại mã, dùng kho YGZ có commit `b144931`, Docker Linux và nguồn
NuGet cục bộ. Đặt `YGZ_FEED` trỏ đến thư mục gói. Phiên này dùng Python
3.14.7, .NET SDK 10.0.302, runtime 10.0.10 cho đích net8.0. Nếu máy chưa
có image MongoDB, tải bằng
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

Đọc diff trước khi chạy. Lệnh này dựng lại bản sửa lỗi giao trùng đơn.
Bỏ `--run r193c2e` để kiểm tra cả 10 bản. Dùng thư mục đầu ra mới mỗi lần.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-replication-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run r193c2e
~~~

Kết quả và bản dựng nằm trong `$out`. Thứ tự xử lý đồng thời có thể thay
đổi. Lệnh không tái tạo lựa chọn, thời gian hay lượng token của Agent.
