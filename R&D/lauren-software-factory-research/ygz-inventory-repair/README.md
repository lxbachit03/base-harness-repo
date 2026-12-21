# YGZ Catalog · Cả tám Agent đều sửa được lỗi trừ tồn kho đồng thời

**Runtime Verification giúp Agent kiểm tra số liệu ngay khi sửa.**
Trong mẫu này, bốn bản vá ở mỗi nhóm đều vượt qua bộ chấm ẩn ngay từ
phiên bản đầu được kiểm tra. Không phát hiện khác biệt về số bản vá đúng
hay số vòng sửa. Bốn phiên có công cụ còn cung cấp kết quả chạy trước
khi nộp.

Ở [thử nghiệm #217](../../../harness-improvements/1220-ygz-inventory-repair-comparison.md) ngày 20–21/12/2026,
nhóm B dùng ít hơn 15,4% tổng token đến lúc nộp và 14,3% khi tính trọn
phiên. Thời gian nộp trung bình ngắn hơn 8,97 giây. Chênh lệch token tập
trung ở hai cặp cuối. Giữ công cụ để kiểm tra khi cần bằng chứng thực thi.
Chưa đủ cơ sở áp dụng mặc định cho mọi ticket.

## Kết quả từng bản vá

Liên kết ở cột bản vá mở diff C# đã nộp. Hai liên kết tiếp theo mở dữ
liệu của hai lần chấm ẩn riêng biệt, mỗi lần có 22 lượt. Số token và
thời gian trong bảng dừng ở lần nộp đầu.

| Cặp | Nhóm | Bản vá | Lượt đạt mỗi lần chạy | Lần kiểm tra | Sửa thêm | Tổng token | Giây |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | A | [pa6aa99](patches/pa6aa99.diff) | [22/22](histories/pa6aa99-1.json) · [22/22](histories/pa6aa99-2.json) | 1 | 0 | 568.410 | 119,72 |
| 1 | B | [p6e1dc9](patches/p6e1dc9.diff) | [22/22](histories/p6e1dc9-1.json) · [22/22](histories/p6e1dc9-2.json) | 1 | 0 | 560.234 | 101,95 |
| 2 | A | [pa5917d](patches/pa5917d.diff) | [22/22](histories/pa5917d-1.json) · [22/22](histories/pa5917d-2.json) | 1 | 0 | 632.451 | 117,20 |
| 2 | B | [pcb7a2e](patches/pcb7a2e.diff) | [22/22](histories/pcb7a2e-1.json) · [22/22](histories/pcb7a2e-2.json) | 1 | 0 | 632.058 | 122,63 |
| 3 | B | [p59de2b](patches/p59de2b.diff) | [22/22](histories/p59de2b-1.json) · [22/22](histories/p59de2b-2.json) | 1 | 0 | 493.758 | 109,54 |
| 3 | A | [p68a195](patches/p68a195.diff) | [22/22](histories/p68a195-1.json) · [22/22](histories/p68a195-2.json) | 1 | 0 | 688.298 | 124,15 |
| 4 | B | [pb43f46](patches/pb43f46.diff) | [22/22](histories/pb43f46-1.json) · [22/22](histories/pb43f46-2.json) | 1 | 0 | 519.087 | 113,47 |
| 4 | A | [pd322fe](patches/pd322fe.diff) | [22/22](histories/pd322fe-1.json) · [22/22](histories/pd322fe-2.json) | 1 | 0 | 717.000 | 122,40 |

Tất cả tám bản vá đều giữ phép kiểm tra có đủ hàng trong chính lệnh ghi
SKU. MongoDB so khớp ID và số lượng còn lại, rồi trừ `AvailableInStock`
và tăng `TotalSold` bằng cùng một `UpdateOneAsync`. Nếu không khớp, lệnh
trả lỗi thiếu hàng. Chỉ sau khi khớp mới cộng `OverallSold` trên mẫu
sản phẩm. Các nhánh khuyến mãi vẫn gọi `DeductReservedQuantity`.

Có một khác biệt ngoài giả định của ticket. Ba bản vá `pa5917d`,
`pcb7a2e` và `pb43f46` không kiểm tra kết quả khớp tài liệu khi ghi
mẫu. Năm bản còn lại trả lỗi nếu mẫu không tồn tại. Ngay cả khi báo lỗi,
SKU vẫn có thể đã được trừ. Cần kiểm chứng phục hồi nếu mẫu bị xóa hay
ghi thất bại. Bộ chấm giả định mẫu luôn có sẵn và cả hai lần ghi đều có
thể thực hiện.

[Bài nộp và đánh giá](runs.json), [kết quả ẩn](assessment.json) và
[điểm của bộ chấm](scores.json) lưu riêng. Đã kiểm tra phạm vi thay đổi
và đọc từng diff. Tất cả Agent dùng đúng thư mục, đọc đề bài, nộp đúng
hạn và chỉ thay ba tệp được phép. Mỗi lần biên dịch trong phiên có 56
cảnh báo ngoài ba tệp ấy và không có lỗi. Không phiên nào sửa mã sau khi
đã thấy đầu ra từ trình kiểm tra. Vì thế chưa đo được khả năng dùng phản
hồi thực thi để sửa một bản vá sai.

Kết quả chấm cuối là 8 PASS, 0 FAIL và 0 INCONCLUSIVE cho tám phiên
đã nộp. Cả 352 lượt ẩn, gồm 1.568 lệnh trên tám bản vá và hai lần chạy
mỗi bản, đều đạt. Đây là các lượt lặp của cùng một bộ tiêu chí.

Khi chấm, tên trường `model` trong [quy ước gốc](rubric.json) trùng
với trường tên mô hình AI mà bộ chấm dành riêng. Lần gọi đó bị từ chối
trước khi tính điểm. [Bản dùng khi chấm](scoring-rubric.json) đổi duy
nhất khóa tra cứu số bán của mẫu sản phẩm thành `model_sales`. Lệnh
kiểm tra so trực tiếp hai bản, yêu cầu giữ nguyên ID, toán tử, giá trị
và toàn bộ các tiêu chí còn lại.

## Chi phí và số vòng sửa

| Chỉ số của bốn phiên mỗi nhóm | A · Biên dịch | B · Có Runtime Verification |
| --- | ---: | ---: |
| Lượt kiểm tra trong khi sửa | 4 | 4 |
| Phiên bản đã chỉnh được kiểm tra | 4 | 4 |
| Vòng sửa bổ sung | 0 | 0 |
| Tình huống MongoDB công khai đã chạy | 0 | 28 |
| Tổng token đến khi nộp | 2.606.159 | 2.205.137 |
| Đầu vào chưa cache cộng đầu ra đến khi nộp | 208.599 | 197.797 |
| Tổng token trọn phiên | 2.845.031 | 2.439.041 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 210.513 | 199.995 |
| Giây trung bình từ lúc mở phiên đến khi nộp | 120,86 | 111,90 |
| Giây trung bình để biên dịch trong phiên | 11,89 | 12,14 |
| Giây trung bình chạy MongoDB trong phiên | Không chạy | 3,65 |

Dùng [số liệu từng phiên](metrics.json) của host. Mốc nộp là bản ghi sử
dụng đầu tiên sau khi tạo tệp ghi chú. Tổng token tích lũy tính đầu vào
có cache một lần. Đầu vào chưa cache cộng đầu ra giảm 5,2% ở mốc nộp và
5,0% khi tính trọn phiên. Chưa tính thành tiền. Thời gian nộp tính theo
thời điểm tạo tệp, bao gồm thời gian biên dịch và chạy ví dụ. Tính từ lúc
phân công chung, trung bình là 130,36 giây ở A và 121,66 giây ở B.
Chi phí điều phối, chuẩn bị, hai phiên bị gián đoạn và chấm độc lập nằm
ngoài các cột này.

**Phần lớn chênh lệch tập trung ở hai cặp cuối.** Tới lúc nộp, B dùng
ít hơn 8.569 token (0,7%) ở hai cặp mở A trước, và ít hơn 392.453 token
(27,9%) ở hai cặp mở B trước. Hai cặp sau đóng góp 97,9% của mức giảm
401.022 token. B dùng ít tổng token hơn đến lúc nộp ở cả bốn cặp, nhưng
ở cặp 2 chỉ ít hơn 393 token và lại dùng nhiều hơn 5.202 khi tính trọn
phiên. B nhanh hơn ở ba cặp. Chưa thể tách tác động của thứ tự mở phiên,
cache và biến thiên cách làm với chỉ bốn cặp.

## Giới hạn và khuyến nghị

Tình huống này có điều kiện đúng sai rõ ràng và hướng sửa quen thuộc trong
MongoDB. Cả hai nhóm đều có mã nguồn của bộ quan sát và biết trước yêu
cầu nhiều tiến trình. Mức chênh token hay thời gian ở bốn cặp cùng model
không dự báo chi phí ở dự án khác.

Đây là thử nghiệm ở `DeductQuantityHandler`, với lệnh riêng biệt, một
mặt hàng thường, SKU và mẫu sản phẩm có sẵn. Không đo message broker,
đơn nhiều mặt hàng, khuyến mãi, cache, sự cố máy chủ hoặc phát lại đơn.
Hành vi nhánh khuyến mãi được xem xét qua diff. Bộ chấm ẩn chỉ thực thi
đơn thường.

Tồn kho và số đã bán của SKU thay đổi trong cùng một lệnh ghi. Tổng của
mẫu được ghi riêng. Nếu tiến trình dừng sau khi trừ tồn, tổng của mẫu có
thể thiếu. Nếu cùng một đơn được gửi lại, số lượng có thể bị trừ lần nữa.
Trước khi áp dụng vào sản phẩm, nên thử ngắt giữa hai lần ghi và gửi lại
cùng ID đơn. Kiểm tra khả năng phục hồi và cơ chế ngăn xử lý trùng.

Trong Harness, nên dùng công cụ khi cần xác nhận trạng thái đã lưu hoặc
kiểm tra một giả thuyết khó quyết định bằng cách đọc mã. Nếu mục tiêu là
đo công cụ có giúp sửa sai hay không, phép thử tiếp theo nên lưu bản vá
đầu trước khi cung cấp phản hồi thực thi rồi so với bản cuối trên cùng bộ
chấm ẩn. Không chuyển các bản vá nghiên cứu vào YGZ hoặc đặt yêu cầu
chạy mặc định từ kết quả này.

## Phép so sánh

[Thử nghiệm #216](../ygz-inventory-runtime/README.md) cho thấy Agent đọc mã
và Agent có công cụ đều tìm đúng lỗi. Trong [#217](../../../harness-improvements/1220-ygz-inventory-repair-comparison.md),
mỗi Agent phải tự sửa mã nguồn. Phép đo chính là bản vá có hoạt động
trên dữ liệu và lịch thực thi chưa từng được xem hay không.

Cả hai nhóm bắt đầu từ YGZ `b144931`. [Ticket](ticket.md) yêu cầu xử lý
các lệnh mua độc lập, mỗi đơn mua một mặt hàng thường. Chỉ cho phép sửa
`DeductQuantityHandler.cs`, `IMongoRepository.cs` và `MongoRepository.cs`.
Phải giữ cách gọi hiện có và nhánh khuyến mãi. Các Agent có cùng model
và mức suy luận, không có lịch sử hội thoại, mã tham chiếu hay Git của YGZ.

| Điều kiện | A · Biên dịch | B · Biên dịch và thực thi |
| --- | --- | --- |
| Mã nguồn, đề bài, bộ thu thập và dữ liệu ví dụ | 450 tệp chung | 450 tệp chung |
| Số lần chạy `python -I -B check.py` tối đa | 3 | 3 |
| Phản hồi sau mỗi lần biên dịch thành công | Nhật ký biên dịch | Nhật ký và 7 lượt chạy MongoDB |
| Thời gian tối đa và ghi chú nộp | 600 giây, 160 từ | 600 giây, 160 từ |
| Mã và dữ liệu chấm ẩn khi sửa | Không được xem | Không được xem |

[Trình kiểm tra](check.py) chụp ba tệp trước mỗi lần biên dịch. Một phiên
bản đã thay đổi được tính là một vòng chỉnh sửa. Vòng từ thứ hai trở đi
là sửa tiếp, kể cả khi chỉ cải thiện cách viết. Biên dịch lặp cùng một
phiên bản chỉ tăng số lần gọi. Nếu bản nộp khác bản kiểm tra cuối, ghi
nhận thêm một vòng và đánh dấu chưa kiểm tra bản cuối. Không suy đoán số
lần chỉnh từng dòng giữa hai lần gọi.

[Quy trình](protocol.md), [phân nhóm](draw.json), [tiêu chí](rubric.json)
và [mã băm đầu vào](lock.json) được chốt trước khi chạy. Hai cặp đầu
mở A trước, hai cặp sau mở B trước. Người điều phối biết phân nhóm.
Mỗi phiên có một bản sao riêng trên cùng máy, được cách ly bằng hướng
dẫn và kiểm tra lại lệnh, tệp đầu vào và mã băm. Cặp mới không nhận
kết quả từ các cặp trước.

### Hai lượt bị ngắt

Ngày 20/12/2026, nền tảng báo hết hạn mức khi cặp đầu đang làm việc.
Cả hai đã chỉnh mã nhưng chưa nộp. Phiên A chưa biên dịch. Phiên B đã
chạy bảy ví dụ. Giữ [hai lần thử](interrupted.json) và bản sửa dở
[của A](patches/p794292.diff) và [của B](patches/pe282a7.diff). Bộ đếm
cuối ghi nhận 333.572 và 420.886 token. Sau khi người dùng yêu cầu tiếp
tục ngày 21/12, [quyết định chạy lại](recovery.md) được lưu trước khi
giao lại cả cặp cho hai phiên mới. [Mã băm](recovery.json) của các bản
sao thay thế khớp với đầu vào ban đầu. Tách hai lượt gián đoạn khỏi
bốn cặp có bài nộp.

## Chấm lại bản vá

[Trình dựng](experiment.py) trích mã YGZ từ Git vào thư mục mới, áp dụng
đúng phần thay đổi của từng Agent và so mã băm các tệp sau khi chuẩn hóa
xuống dòng LF. Trình chấm giới hạn `core.autocrlf=false` trong tiến trình
áp dụng bản vá. Cách này tránh việc Git trên Windows tự đổi sang CRLF.
[Trình chấm](assess.py) biên dịch lại và chạy mỗi bản hai lần, mỗi lần
trên một container MongoDB riêng. Không tái sử dụng bản dựng của Agent.

[Bảy ví dụ công khai](practice.json) chạy trong một tiến trình.
[Bộ chấm ẩn](hidden.json) gồm 98 lệnh chia thành 22 lượt cho mỗi lần chạy.

- Hai lượt tuần tự kiểm tra đơn bị từ chối, bán hết hàng và kho rỗng.
- Mười lăm lượt có lịch phối hợp kiểm tra bốn lệnh chỉ đủ cho một,
  tổng mua vừa hết hàng, hai SKU chung mẫu, số lượng khác nhau và các
  lệnh xen kẽ trên cả hai SKU.
- Năm lượt chỉ đồng bộ lúc bắt đầu, để các tiến trình tự tranh chấp khi ghi.

Trong 20 lượt đồng thời, [hai tiến trình C#](Bridge.cs) chia lệnh theo
chỉ số chẵn và lẻ. Cả hai cùng kết nối tới dữ liệu của lượt đó.
Bộ quan sát giữ ngắn hạn các lần đọc theo ID để nhiều yêu cầu có thể
nhìn thấy cùng số dư. Bản vá có thể bỏ qua lần đọc, nên việc chấm dựa
vào kết quả lệnh và trạng thái đã lưu. Khi cả hai tiến trình kết thúc
ghi, bộ quan sát đọc lại SKU và mẫu sản phẩm từ MongoDB.

[Bộ kiểm tra độc lập của #216](../ygz-inventory-runtime/grade.py) liệt kê
thứ tự tuần tự hợp lệ. Nó đối chiếu lệnh được chấp nhận và lỗi thiếu
hàng, tồn kho và số bán theo SKU, cùng tổng số bán của mẫu. Không đòi
hỏi đơn nào phải thắng. Trước khi giao ticket, [mã gốc](controls/pinned.json)
đạt 2/22 lượt và [bản đối chứng #216](controls/guarded.json) đạt 22/22.
[Trình chạy công khai trên mã gốc](controls/practice.json) cũng tái hiện
lỗi. Không cung cấp các kết quả này cho Agent.

## Chạy lại từ gốc Base Harness

Dùng Python để kiểm tra [chứng cứ đã lưu](verify.py). Chương trình đối
chiếu mã băm đã chốt, câu trả lời, chi phí, các lần kiểm tra và kết quả
lưu trong [histories/](histories/). Lệnh này không chạy lại Agent, biên
dịch hay gọi Docker. Nó đánh giá lại các phép tính trên dữ liệu đã lưu.
Đọc diff và ghi chú để kiểm tra nhận định về chất lượng bản vá.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-repair'
python -I -B -X utf8 "$d/verify.py"
~~~

Muốn kiểm chứng lại hành vi, cần Git có YGZ `b144931`, .NET, Docker với
Linux containers, nguồn NuGet cục bộ và image MongoDB đã chốt. Máy thử
dùng Python 3.14.7, SDK .NET 10.0.302, runtime 10.0.10 cho đích net8.0,
192 gói NuGet và MongoDB Community 8.0.40. Đặt `YGZ_FEED` trỏ đến thư
mục chứa gói. Khi cần nạp image đã dùng, lệnh là
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-repair-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run pa6aa99
~~~

Bỏ `--run pa6aa99` để dựng lại cả tám bản. Dùng `$out` mới cho mỗi lệnh.
Kiểm tra nội dung diff trước khi biên dịch mã do Agent viết. Container
mỗi lần dùng thông tin đăng nhập ngẫu nhiên, cổng localhost và dữ liệu
tạm. Bản dựng và kết quả chạy nằm ở `$out`. Nếu lịch thực thi thay đổi,
đơn thắng có thể thay đổi theo. Trình kiểm tra so kết quả nghiệp vụ.
