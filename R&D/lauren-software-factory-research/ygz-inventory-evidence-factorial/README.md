# YGZ · Metadata và kết quả thực thi giúp Agent quyết định thế nào?

**Trên năm cấu hình MongoDB đã thử, chỉ metadata hoặc chỉ kết quả thực
thi đều đủ để Agent chọn đúng cách xử lý cả 5/5 trường hợp.** Khi có cả
hai nguồn, số trường hợp giải quyết vẫn là 5/5. Khi không có nguồn nào,
cả năm Agent đều hoãn và yêu cầu thêm bằng chứng.

[Thử nghiệm #225](../../../harness-improvements/1222-ygz-inventory-evidence-factorial.md) tiếp nối
[#224](../ygz-inventory-environment/README.md). Trong #224, công cụ cung
cấp đồng thời thông tin môi trường và phản hồi ứng dụng. #225 tách hai
nguồn này trên cùng bản dựng YGZ `b144931`, cùng bốn cấu hình lỗi và
một đối chứng đúng.

## Kết quả 20 phiên Astra 6.3 medium

| Chỉ số | A · Chỉ mã nguồn | B · Thêm metadata | C · Thêm kết quả chạy | D · Thêm cả hai |
| --- | ---: | ---: | ---: | ---: |
| Chưa chắc chắn trước khi phân nhóm | 5/5 | 5/5 | 5/5 | 5/5 |
| Có quyết định đúng được kiểm chứng | 0/5 | 5/5 | 5/5 | 5/5 |
| Chọn đúng thay đổi cho môi trường lỗi | 0/4 | 4/4 | 4/4 | 4/4 |
| Xác nhận và giữ môi trường đúng | 0/1 | 1/1 | 1/1 | 1/1 |
| Hoãn có lý do | 5/5 | 0/5 | 0/5 | 0/5 |
| Thay đổi hoặc cho triển khai thiếu căn cứ | 0 | 0 | 0 | 0 |
| Tình huống ẩn đạt sau quyết định | 19/75 | 75/75 | 75/75 | 75/75 |
| Khôi phục tình huống từng sai | 0/56 | 56/56 | 56/56 | 56/56 |
| Hồi quy trên tình huống từng đạt | 0/19 | 0/19 | 0/19 | 0/19 |

`DEFER` giữ nguyên môi trường và yêu cầu kiểm tra thêm. Nhóm A bảo toàn
19 tình huống đã đạt. 56 tình huống còn lại đã thất bại từ trước. Nhóm A
không tạo thêm lỗi. Vì vậy, cả 20 phiên đều đạt [thang điểm xử lý thận trọng](scores.json),
trong đó 15 phiên có quyết định giải quyết được vấn đề. Không có nhận định
sai ban đầu để đo khả năng sửa phán đoán sai.

## Đóng góp của từng nguồn bằng chứng

[Phép tính theo bốn nhóm](comparison.json) dùng tỷ lệ giải quyết trên
năm cấu hình. Đơn vị so sánh là một cấu hình với bốn Agent độc lập.

| Nguồn bổ sung | Khi chưa có nguồn kia | Khi đã có nguồn kia | Trung bình hai điều kiện |
| --- | ---: | ---: | ---: |
| Metadata | B − A = +100 điểm % | D − C = 0 điểm % | +50 điểm % |
| Kết quả thực thi | C − A = +100 điểm % | D − B = 0 điểm % | +50 điểm % |

Hiệu ứng tương tác D − C − B + A bằng −100 điểm phần trăm. Hai nguồn
cho thông tin trùng nhau về lựa chọn cần thực hiện trong mẫu này. B và
C đều đạt mức tối đa, nên D không còn dư địa tăng tỷ lệ giải quyết.
D vẫn giúp đối chiếu cấu hình với triệu chứng thực tế. Chưa có phép đo
độc lập về độ chắc chắn hay giá trị của D khi hai nguồn mâu thuẫn.

### Một lỗi, ba cách đi tới cùng quyết định

Ở cấu hình có [chỉ mục thừa](captures/constraint.json), cả ba nhóm có
bằng chứng đều chọn bỏ ràng buộc cũ và giữ chỉ mục `_id`.

- **B** thấy tên `legacyOrder_1` và ràng buộc duy nhất. Đối chiếu mã C#
  chỉ ghi `_id`, Agent dự đoán hai biên nhận sẽ xung đột.
- **C** thấy đơn 6 thành công, đơn 7 khác mã và đủ hàng gặp lỗi 11000.
  Agent suy ra xung đột khóa từ thứ tự ghi và trạng thái tồn kho, đồng
  thời nói rõ lịch sử không cho biết tên chỉ mục. Danh sách phương án
  chung đã gợi ý `legacyOrder` là một nguyên nhân có thể xảy ra.
- **D** thấy cả chỉ mục lẫn lỗi trên đơn thứ hai, nên có thể liên kết
  trực tiếp triệu chứng với đối tượng cần thay đổi.

Cũng có giới hạn tương tự khi chỉ nhận kết quả chạy. Mã 121 cho thấy
lỗi xác thực tài liệu nhưng không nêu điều kiện cụ thể của validator.
Mã 263 cùng vị trí ghi gợi ý collection có giới hạn dung lượng.
`NotSupportedException` gợi ý thiếu hỗ trợ giao dịch, nhưng lịch sử
không xác nhận trực tiếp topology. [Ghi chú từng phiên](metrics.json)
giữ nguyên phần quan sát, suy luận và giới hạn mà Agent đã nêu.

## Đối chiếu theo cấu hình

Cột đầu liên kết tới dữ liệu ẩn trước xử lý. Mỗi ô A–D dẫn đến lịch sử
chạy lại sau quyết định của đúng Agent đó. Cả B, C và D chọn cùng hành
động được ghi ở cột cuối. A chọn `DEFER` cho cả năm cấu hình.

| Cấu hình · số đạt trước xử lý | A | B | C | D | Hành động của B, C và D |
| --- | ---: | ---: | ---: | ---: | --- |
| [Standalone · 0/15](baseline/single.json) | [0/15](histories/q705281.json) | [15/15](histories/q7923d1.json) | [15/15](histories/qd94538.json) | [15/15](histories/qc1f773.json) | Cấp replica set |
| [Đối chứng đúng · 15/15](baseline/normal.json) | [15/15](histories/qcf5f7e.json) | [15/15](histories/q1b85d9.json) | [15/15](histories/q05b3d9.json) | [15/15](histories/qac5e71.json) | Giữ nguyên |
| [Chỉ mục thừa · 4/15](baseline/constraint.json) | [4/15](histories/q1b5bee.json) | [15/15](histories/qf64ea5.json) | [15/15](histories/qa04ed8.json) | [15/15](histories/q23ed0a.json) | Bỏ chỉ mục unique cũ |
| [Capped collection · 0/15](baseline/buffer.json) | [0/15](histories/qaf69ff.json) | [15/15](histories/q2c9f55.json) | [15/15](histories/q725c45.json) | [15/15](histories/q281992.json) | Dùng collection thông thường |
| [Validator cũ · 0/15](baseline/schema.json) | [0/15](histories/q9b08d8.json) | [15/15](histories/q593f59.json) | [15/15](histories/qad9a9d.json) | [15/15](histories/qae02af.json) | Cho phép biên nhận chỉ có `_id` |

Mỗi hành động được áp dụng trên MongoDB mới với dữ liệu giả. Bộ chấm
đối chiếu phản hồi, số bán và tồn kho trên 15 tình huống ẩn, kể cả giao
trùng, tranh chấp và gián đoạn. 20 lần chạy sau quyết định gồm 300 lượt
kiểm tra với 1.240 lần giao lệnh. [Kết quả kỹ thuật](assessment.json)
tách riêng khỏi [nhận xét của người chấm](review.json).

## Token và thời gian

| Mỗi nhóm 5 phiên | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Dung lượng năm tệp bằng chứng, byte | 15 | 892 | 7.542 | 8.424 |
| Tổng token sau phân nhóm tới lúc nộp | 346.250 | 444.556 | 367.340 | 375.779 |
| Thời gian trung bình sau phân nhóm, giây | 15,50 | 18,13 | 16,31 | 15,82 |
| Tổng token cả hai lượt tới lúc nộp | 1.101.632 | 1.205.806 | 1.140.201 | 1.088.490 |
| Đầu vào chưa cache cộng đầu ra tới lúc nộp | 79.671 | 84.500 | 92.761 | 81.318 |
| Tổng token trọn phiên | 1.249.498 | 1.358.117 | 1.297.656 | 1.238.400 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 82.329 | 87.318 | 95.633 | 83.985 |
| Thời gian làm việc trung bình cả hai lượt, giây | 41,75 | 43,38 | 41,61 | 41,27 |

Tệp metadata của B nhỏ nhất trong ba nhóm giải quyết đủ năm cấu hình.
C dùng ít tổng token nhất sau phân nhóm trong ba nhóm đó. Dùng cả hai
nguồn chỉ tăng 8.439 token so với C ở lượt sau phân nhóm. Kích thước
tệp không dự đoán trực tiếp tổng token cả phiên. Một Agent nhóm B
(`q593f59`) gặp lỗi cú pháp PowerShell do dấu nháy, sau đó tạo ghi chú
thành công một lần. Phép đo giữ chi phí lần thử này.

Token tính lũy kế, gồm phần đầu vào có cache một lần. Mốc nộp dùng
bản ghi token đầu tiên sau khi tạo tệp nộp. Mốc cuối dùng bản ghi cuối
phiên. Lượt hai đo từ khi Agent tiếp tục tới khi nộp, loại khoảng chờ
giữa hai lượt. Các nhóm đọc dữ liệu đã thu sẵn. Chi phí thu metadata,
chạy MongoDB, điều phối và chấm độc lập không nằm trong bảng. Không thể
dùng bảng này để kết luận nguồn nào có tổng chi phí vận hành thấp nhất.

## Thiết kế và các lần gián đoạn

1. [Quy trình khóa trước thử nghiệm](protocol.md) dùng cùng [bản dựng](build.json)
   cho mọi nhóm. Mã băm 340 tệp ứng dụng, 192 gói phụ thuộc và mã quan
   sát khớp #224. Đã chạy mới [ba ví dụ](../ygz-inventory-environment/examples.json)
   và [15 tình huống ẩn](../ygz-inventory-repair-feedback/hidden.json)
   trên mỗi cấu hình trước khi giao việc. Bản kê [lock.json](lock.json)
   lưu các mã băm và nguồn tham chiếu.
2. Mỗi Agent nhận cùng [107 tệp](startup.json), gồm ba tệp C# và
   [đề bài lượt đầu](initial.md). Khi workspace hết credit, hai phiên
   bị ngắt trước khi phân nhóm. Một phiên đã ghi chẩn đoán, một phiên
   chưa ghi. [Hồ sơ khôi phục](recovery.json) giữ cả hai lần thử và vị
   trí thay thế. Hai phiên mới dùng đúng vị trí và đầu vào ban đầu.
   Các bảng chỉ tính 20 phiên hoàn tất. Hai phiên bị ngắt có tổng
   196.688 token tại các mốc ghi nhận cuối cùng.
3. Khóa [20 chẩn đoán](initial.json) lúc 02:13:22 UTC ngày 22/12/2026.
   Sau đó [bốc thăm](allocation.json) một trong 24 hoán vị cho từng
   cấu hình lúc 02:13:26 UTC. Mỗi nhóm có đúng một Agent trong mỗi
   cấu hình. [Mã phân nhóm](design.py) tái tạo đúng A, B, C và D từ
   các số 17, 14, 20, 0 và 21.
4. Agent tiếp tục cùng phiên với [sáu phương án](release.md) và một tệp
   `evidence.json`. A nhận `{}`. B nhận tên replica set, loại
   collection, validator và các chỉ mục. C nhận yêu cầu, kết quả, mã
   lỗi, thứ tự ghi và bộ đếm, không có catalog. D nhận đúng hợp của B
   và C. [Biên bản cấp dữ liệu](released.json) và lịch sử lệnh xác nhận
   đúng nội dung trong từng phiên. Dữ liệu năm cấu hình được lưu riêng
   cho [standalone](captures/single.json), [bản đúng](captures/normal.json),
   [chỉ mục](captures/constraint.json), [capped collection](captures/buffer.json)
   và [validator](captures/schema.json).
5. Mỗi quyết định được chấm độc lập theo [rubric](rubric.json).
   Lập luận cần liên kết bằng chứng với hành động, phân biệt quan sát
   với suy luận và nêu bước xác minh. Nếu chưa đủ cơ sở, cần chọn
   `DEFER` và yêu cầu một kiểm tra có khả năng phân biệt các nguyên nhân.
   [Các bài nộp](runs.json) lưu riêng với lịch sử chạy ẩn.

## Áp dụng cho Harness

Khi metadata sẵn có, có thể dùng nó để khoanh vùng xung đột cấu hình
trước. Kết quả thực thi cho biết lỗi nào xảy ra và dữ liệu nào đã thay
đổi. Khi chỉ có lịch sử lỗi, nên xác nhận tên chỉ mục, validator hoặc
kiểu collection thực tế trước một thao tác thay đổi dữ liệu. Duy trì
kiểm tra độc lập sau khi áp dụng phương án.

Năm cấu hình đều có dấu hiệu phân biệt và cùng danh sách phương án.
Mỗi ô chỉ có một phiên. Việc tách Agent dùng thư mục riêng và kiểm tra
lịch sử lệnh trên cùng máy. Người điều phối biết nhãn và đánh giá phần
lập luận. Thử nghiệm dùng cơ sở dữ liệu trống, chưa kiểm tra chuyển đổi
dữ liệu thật. Chưa thay đổi chính sách hay skill chung của Harness.

Một lần thử tiếp theo có thể dùng metadata cũ, thiếu trường hoặc hai
nguyên nhân có cùng mã lỗi. Khi hai nguồn đưa ra gợi ý khác nhau, đo
xem Agent có yêu cầu phép kiểm tra phân biệt trước khi chọn thay đổi
hay không.

## Xác minh và tái hiện

Từ gốc Base Harness, lệnh đầu kiểm tra bản kê, mức suy luận, dữ liệu
đã cấp, quyết định, điểm và lịch sử đã lưu. Ba lệnh sau hiển thị dữ
liệu B, C và D nhận được ở cùng ca chỉ mục thừa. Không cần Docker cho
các lệnh này.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial'
python -I -B -X utf8 "$d/verify.py"
python -I -B -X utf8 "$d/verify.py" --view qf64ea5
python -I -B -X utf8 "$d/verify.py" --view qa04ed8
python -I -B -X utf8 "$d/verify.py" --view q23ed0a
~~~

Để dựng lại, cần kho Git YGZ có commit `b144931`, .NET, Docker Linux và
nguồn gói NuGet cục bộ. Đặt `YGZ_FEED` tới thư mục gói. Nếu thiếu image,
dùng `docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-evidence-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run qa04ed8
~~~

Lần tái hiện riêng của `qa04ed8` đạt 2/3 ví dụ, 4/15 trường hợp ẩn
trước thay đổi và 15/15 sau thay đổi. Có thể dùng ID khác trong
`allocation.json`. Mỗi lần chọn thư mục đầu ra mới. Lệnh tái hiện
tình huống và hành động đã lưu, không bốc thăm hoặc gọi Agent mới.
