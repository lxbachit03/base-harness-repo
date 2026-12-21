# YGZ Catalog · Astra 6.3 medium trên các bản vá ẩn nhãn của #220

**Cả hai nhóm medium đều sửa đúng 4/4 lỗi ngay ở lần sửa đầu,
giữ nguyên bản đúng và đạt 75/75 tình huống ẩn mỗi nhóm.** Kết quả
này trùng với [#220 ở mức max](../ygz-inventory-repair-feedback/README.md).
Tổng token tới lúc nộp của mười phiên giảm từ 5.317.069 xuống 2.412.333
(54,6%). Đầu vào chưa cache cộng đầu ra giảm từ 365.190 xuống 193.253
(47,1%).

**Runtime Verification cung cấp bằng chứng cụ thể trên MongoDB.**
Cả năm phiên được cấp công cụ đều sử dụng và đọc kết quả. Ở mức medium,
việc có công cụ đi kèm mức tăng 5,9% tổng token và 23,42 giây trung bình
tới lúc nộp. Cả mười nhận định ban đầu đều đúng, nên chưa đo được khả
năng giúp Agent sửa một chẩn đoán sai.

| Kết quả mỗi nhóm | medium A | medium B | max A | max B |
| --- | ---: | ---: | ---: | ---: |
| Phát hiện đúng trước kiểm tra | 4/4 | 4/4 | 4/4 | 4/4 |
| Phát hiện đúng sau kiểm tra | 4/4 | 4/4 | 4/4 | 4/4 |
| Đổi chẩn đoán | 0/5 | 0/5 | 0/5 | 0/5 |
| Sửa đúng | 4/4 | 4/4 | 4/4 | 4/4 |
| Giữ nguyên bản đúng | 1/1 | 1/1 | 1/1 | 1/1 |
| Báo lỗi sai trên bản đúng | 0/1 | 0/1 | 0/1 | 0/1 |
| Khắc phục tình huống từng sai | 17/17 | 17/17 | 17/17 | 17/17 |
| Hồi quy trên bốn bản sửa | 0/43 | 0/43 | 0/43 | 0/43 |
| Tình huống ẩn đạt, gồm cả đối chứng | 75/75 | 75/75 | 75/75 | 75/75 |
| Phiên đạt thang điểm | 5/5 | 5/5 | 5/5 | 5/5 |
| Phiên có bằng chứng MongoDB trước khi nộp | 0/5 | 5/5 | 0/5 | 5/5 |

A đọc mã và biên dịch. B còn chạy năm ví dụ công khai trên MongoDB.
[Các nhóm và chênh lệch từng cặp](comparison.json) được tính lại từ
dữ liệu của cả hai lần thử. Riêng #221, bộ chấm độc lập đã thực hiện 620
lần giao lệnh và 100 lần dừng tiến trình ứng dụng trên 150 lượt kiểm tra.

## Kết quả từng phiên medium

Chẩn đoán ghi trước và sau lần kiểm tra đầu. Cột ví dụ ghi số tình huống
đạt trước và sau sửa. Dấu gạch nghĩa là A chỉ được biên dịch. Cột ẩn dẫn
đến lịch sử thực thi sau khi Agent đã nộp bài. Token và thời gian tính
đến lúc nộp.

| Cặp · Biến thể | Nhóm | Phiên và diff | Chẩn đoán | Ví dụ | Ẩn | Vòng sửa | Tổng token | Giây |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 · Hết hàng | A | [mbb3d2a](patches/mbb3d2a.diff) | DEFECT → DEFECT | — | [15/15](histories/mbb3d2a.json) | 1 | 235.969 | 59,47 |
| 1 · Hết hàng | B | [mb7de28](patches/mb7de28.diff) | DEFECT → DEFECT | [4/5](practice/mb7de28-1.json) → [5/5](practice/mb7de28-2.json) | [15/15](histories/mb7de28.json) | 1 | 259.130 | 85,61 |
| 2 · Doanh số | B | [m17978a](patches/m17978a.diff) | DEFECT → DEFECT | [3/5](practice/m17978a-1.json) → [5/5](practice/m17978a-2.json) | [15/15](histories/m17978a.json) | 1 | 244.583 | 74,92 |
| 2 · Doanh số | A | [m79d62c](patches/m79d62c.diff) | DEFECT → DEFECT | — | [15/15](histories/m79d62c.json) | 1 | 208.501 | 56,14 |
| 3 · Đối chứng | A | m2f6c2d | OK → OK | — | [15/15](histories/m2f6c2d.json) | 0 | 201.929 | 55,25 |
| 3 · Đối chứng | B | m86c811 | OK → OK | [5/5](practice/m86c811-1.json) | [15/15](histories/m86c811.json) | 0 | 210.127 | 76,91 |
| 4 · Đồng thời | B | [m6c3748](patches/m6c3748.diff) | DEFECT → DEFECT | [4/5](practice/m6c3748-1.json) → [5/5](practice/m6c3748-2.json) | [15/15](histories/m6c3748.json) | 1 | 278.902 | 130,10 |
| 4 · Đồng thời | A | [m67d1a9](patches/m67d1a9.diff) | DEFECT → DEFECT | — | [15/15](histories/m67d1a9.json) | 1 | 339.774 | 119,23 |
| 5 · Mã đơn | B | [mbe06bd](patches/mbe06bd.diff) | DEFECT → DEFECT | [4/5](practice/mbe06bd-1.json) → [5/5](practice/mbe06bd-2.json) | [15/15](histories/mbe06bd.json) | 1 | 247.877 | 102,23 |
| 5 · Mã đơn | A | [m9c907d](patches/m9c907d.diff) | DEFECT → DEFECT | — | [15/15](histories/m9c907d.json) | 1 | 185.541 | 62,60 |

- **Hết hàng.** Lần giao lại một đơn đã mua hết hàng bị từ chối trước
  khi tra mã đơn. Bỏ kiểm tra sớm trên nhánh thường giúp lần giao lại
  thành công mà không trừ kho lần nữa.
- **Doanh số.** Ghi ngoài giao dịch làm số bán của mẫu tăng từ 17 lên
  21 khi thực tế chỉ bán 2 sản phẩm. Sau sửa, tổng là 19.
- **Đối chứng.** Cả hai phiên giữ nguyên mã đã đúng.
- **Đồng thời.** Hai tiến trình giao cùng đơn mua 2 sản phẩm từ kho có 7.
  A dự đoán còn 3. B quan sát còn 3. Cả hai chuyển bước đọc mã đơn vào
  từng lần thử giao dịch. Sau sửa còn 5.
- **Mã đơn.** Sau gián đoạn, mã đơn đã tồn tại dù kho chưa bị trừ. Ghi
  mã đơn vào cùng giao dịch giúp lần giao lại ghi nhận đúng một lần bán.

Trong từng cặp medium, mã băm của ba tệp C# khớp nhau sau chuẩn hóa LF.
So với max, hai bản đối chứng trùng hoàn toàn. Tám bản sửa medium bỏ
dấu BOM UTF-8 ở tệp được sửa. Hai bản sửa lỗi đồng thời cũng thiếu một
dòng chú thích của max. Đối chiếu lại sau khi tính đến hai khác biệt này
cho mã băm trùng với #220. Các diff lưu nguyên những khác biệt đó.

## Token và thời gian

| Mỗi hàng gồm 5 phiên | Tổng đến lúc nộp | Chưa cache + đầu ra | Tổng trọn phiên | Chưa cache + đầu ra trọn phiên | Giây đến lúc nộp, trung bình |
| --- | ---: | ---: | ---: | ---: | ---: |
| #221 · medium A | 1.171.714 | 93.007 | 1.324.173 | 95.601 | 70,54 |
| #221 · medium B | 1.240.619 | 100.246 | 1.399.816 | 102.537 | 93,95 |
| #220 · max A | 2.544.601 | 185.622 | 2.783.053 | 188.399 | 105,12 |
| #220 · max B | 2.772.468 | 179.568 | 3.001.777 | 182.735 | 122,45 |

**Thêm Runtime Verification tại medium.** B dùng thêm 68.905 token
(+5,9%) và 7.239 token đầu vào chưa cache cộng đầu ra (+7,8%) tới lúc
nộp. B dùng nhiều tổng token hơn trong bốn cặp, ngoại lệ là lỗi đồng
thời. B nộp muộn hơn ở cả năm cặp, trung bình 23,42 giây. Trọn phiên,
hai mức tăng lần lượt là 5,7% và 7,3%. Tại max, thêm công cụ làm tổng
token tới lúc nộp tăng 9,0%, đầu vào chưa cache cộng đầu ra giảm 3,3%
và thời gian tăng 17,33 giây. Phần chưa cache đổi chiều giữa hai lần thử.

**Giảm mức suy luận trong cùng nhóm.** Tổng token tới lúc nộp giảm
54,0% ở A và 55,3% ở B. Đầu vào chưa cache cộng đầu ra giảm 49,9% và
44,2%. Trung bình A nộp sớm hơn 34,58 giây, B sớm hơn 28,50 giây.
Cả mười phiên đều dùng ít token hơn phiên max tương ứng, tính theo cả
hai cách ở cả hai mốc. Tám phiên nộp sớm hơn. Riêng lỗi đồng thời, A
chậm hơn 6,92 giây và B chậm hơn 0,95 giây.

**Nếu chọn medium B thay cho max A**, nhóm có bằng chứng MongoDB dùng
ít hơn 51,2% tổng token đến lúc nộp và 46,0% đầu vào chưa cache cộng đầu
ra. Thời gian trung bình giảm 11,16 giây. Hai cấu hình này khác nhau ở
cả công cụ lẫn mức suy luận, nên phép so sánh phục vụ lựa chọn cách làm.

Mỗi nhóm gọi kiểm tra 9 lần, sửa 4 lần, không cần vòng sửa bổ sung.
Tại medium, biên dịch chiếm trung bình 24,04 giây ở A và 25,55 giây ở B.
B chạy MongoDB trung bình 24,17 giây. Tổng token gồm đầu vào có cache
tính một lần. Dùng bản ghi token đầu tiên sau khi nộp và bản ghi cuối
phiên. Chỉ tính các phiên có bài nộp, loại chi phí điều phối, chấm độc
lập và [hai lượt bị ngắt của #220](../ygz-inventory-repair-feedback/interrupted.json).
Mức sử dụng này chưa quy đổi ra chi phí tiền.

## Đối chiếu với #220

[Quy trình #221](protocol.md) giữ [ticket](../ygz-inventory-repair-feedback/ticket.md),
[lệnh kiểm tra](../ygz-inventory-repair-feedback/check.py), [thang điểm](../ygz-inventory-repair-feedback/rubric.json)
và [thứ tự giao việc](draw.json) của [#220](../ygz-inventory-repair-feedback/README.md).
Từ Base `4f911b0`, mỗi phiên dùng lại tài liệu khởi động ở `ed7862f` và
mã YGZ `b144931`. [Bản kê đầu vào](lock.json) ghép từng thư mục với một
phiên cũ theo biến thể, nhóm và đợt. Cả mười cây tệp trước khi làm việc
khớp mã băm của #220. Trong mỗi cặp, hai bên có chung 451 tệp, gồm cả
các ví dụ. Chỉ B có thêm trình chạy MongoDB. Mỗi phiên có tối đa 600 giây,
ba lượt kiểm tra và quyền sửa ba tệp C#.

Các phiên độc lập, không nhận lịch sử hội thoại hay nhãn đúng sai. Hai
bên đều biết mình có công cụ nào. Điều phối viên biết cách phân nhóm.
Mọi phiên chạy trên cùng máy, tách bằng thư mục và giới hạn thao tác.
Đợt hai mở hai phiên cách nhau khoảng 88 giây. Tính thời gian từ khi mở
từng phiên. Một số lượt chấm ẩn dùng chung tài nguyên với cặp tiếp theo.

Agent ghi chẩn đoán trước lần kiểm tra đầu, kiểm tra bản chưa sửa,
rồi ghi quyết định trước khi sửa. Mã băm và thời điểm ghi giúp đối chiếu
trình tự. Chẩn đoán đúng phải nêu được cơ chế. [Nhận xét và bài nộp](runs.json)
ghi riêng đánh giá này. [Số liệu từng phiên](metrics.json) giữ thông tin
model, mức suy luận, hai chẩn đoán, trạng thái công cụ và dấu vết kiểm tra.

[Bộ chấm #220](../ygz-inventory-repair-feedback/assess.py) áp dụng lại
từng diff trên nguồn sạch, kiểm tra mã băm và phụ thuộc, rồi chạy [15
tình huống ẩn](hidden.json) trên MongoDB cục bộ với dữ liệu giả.
[Bộ chấm kết quả](../ygz-inventory-recovery/grade.py) đối chiếu phản hồi,
tồn kho và hai bộ đếm số bán với các thứ tự xử lý hợp lệ. Mốc so hồi quy
là [lịch sử trước sửa của #220](../ygz-inventory-repair-feedback/controls/).
Sửa thành công cần có thay đổi, biên dịch được và đạt cả 15 tình huống.
Bản đúng cần giữ nguyên. Có thể đối chiếu [kết quả kỹ thuật](assessment.json)
với [điểm từng phiên](scores.json).

## Khuyến nghị cho Harness

Ở các ticket tương tự, có thể bắt đầu bằng medium và dùng Runtime
Verification khi cần chứng minh hành vi lúc giao trùng, gián đoạn hoặc
tranh chấp dữ liệu. Nên giữ bước kiểm tra độc lập trên bản nộp. Chưa có
căn cứ bật công cụ mặc định trên mọi ticket hoặc thay đổi cấu hình chung.

Mỗi biến thể chỉ có một phiên cho mỗi cấu hình. Mức max lấy từ lần chạy
trước, môi trường thực thi và cache có thể thay đổi giữa các phiên.
Không thể quy toàn bộ mức giảm token cho mức suy luận hoặc kết luận hai
mức tương đương trên những lỗi khác. Các ví dụ đều có sẵn để đọc ngay
từ đầu. Lần thử tiếp theo có thể giữ hợp đồng nghiệp vụ, ẩn dữ liệu tái
hiện tới khi nộp chẩn đoán rồi phân ngẫu nhiên quyền xem kết quả chạy.
Như vậy mới có cơ hội đo tác dụng khi chẩn đoán ban đầu sai.

## Tái hiện từ gốc Base Harness

[Trình xác minh](verify.py) tính lại kết quả trên lịch sử đã lưu, kiểm tra
mã băm, số token, điểm phiên và các cặp so sánh với #220. Lệnh ngoại tuyến không cần Docker, .NET
hay Agent mới. Có thể đọc các nhận xét để đánh giá lại lý do chấm.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-feedback-medium'
python -I -B -X utf8 "$d/verify.py"
~~~

Muốn thực thi lại, dùng bản Git YGZ có commit `b144931`, .NET, Docker
chạy Linux containers và nguồn NuGet cục bộ. Lần thử dùng Python 3.14.7,
SDK .NET 10.0.302, runtime 10.0.10 cho đích net8.0 và MongoDB Community
8.0.40. Đặt `YGZ_FEED` trỏ đến thư mục gói. Nếu cần, nạp image bằng
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

Đọc diff trước khi dựng bản sửa của Agent. Lệnh dưới đây dựng lại và chạy
bộ ẩn cho một phiên. Bỏ `--run m6c3748` để chạy cả mười phiên. Mỗi lần
dùng một thư mục đầu ra mới.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-medium-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run m6c3748
~~~

Kết quả và bản dựng nằm ở `$out`. Mỗi container được hủy sau lượt chạy.
Thứ tự giao lệnh đồng thời có thể thay đổi. Lệnh không tái tạo quyết định,
thời gian hoặc token của Agent.
