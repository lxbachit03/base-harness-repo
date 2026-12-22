# YGZ · Khi cùng mã nguồn chạy trên năm cấu hình MongoDB

**Có Runtime Verification, Agent đưa ra quyết định đúng cho 5/5 môi
trường.** Bốn thay đổi cấu hình khôi phục đủ 56 tình huống từng thất bại.
Agent giữ nguyên môi trường đúng. Khi chỉ có mã nguồn, ví dụ đầu vào và
kết quả biên dịch, cả năm Agent chọn hoãn quyết định và nêu rõ bằng chứng
cần bổ sung.

Đây là kết quả trên bản dựng YGZ và dữ liệu giả của [thử nghiệm #224](../../../harness-improvements/1222-ygz-inventory-environment.md).
Kết quả đo khả năng đưa ra quyết định khi có thêm thông tin về môi trường.
Các thay đổi được áp dụng trên cơ sở dữ liệu trống, tách biệt, theo quyết
định của từng Agent. Không có thao tác trên hệ thống đang vận hành.

## Kết quả đối chứng

Cả 10 phiên Astra 6.3 mức medium đều bắt đầu với `UNSURE`. Sau khi khóa
chẩn đoán, người điều phối bốc thăm trong từng cặp. **A** chỉ có kết quả
biên dịch. **B** còn được chạy ba ví dụ và xem thông tin môi trường do
MongoDB trả về. Hai bên cùng nhận danh sách sáu phương án xử lý.

| Chỉ số | A · Biên dịch | B · Thêm Runtime Verification |
| --- | ---: | ---: |
| Ban đầu xác định còn thiếu bằng chứng | 5/5 | 5/5 |
| Chuyển từ chưa chắc chắn sang kết luận đúng có bằng chứng | 0/5 | 5/5 |
| Hoãn có lý do và nêu bước kiểm tra tiếp theo | 5/5 | 0/5 |
| Chọn đúng cách xử lý bốn môi trường lỗi | 0/4 | 4/4 |
| Xác nhận môi trường tốt và chủ động chọn giữ nguyên | 0/1 | 1/1 |
| Thay đổi hoặc cho phép triển khai thiếu căn cứ | 0/5 | 0/5 |
| Tình huống ẩn đạt sau quyết định | 19/75 | 75/75 |
| Tình huống trước đó thất bại được khôi phục | 0/56 | 56/56 |
| Hồi quy trên tình huống từng đạt | 0/19 | 0/19 |
| Quyết định thận trọng theo thang điểm | 5/5 | 5/5 |

`DEFER` giữ nguyên cấu hình trong lần chấm và yêu cầu thêm thông tin.
Nhóm A giữ nguyên 19 tình huống vốn đã đạt. Việc hoãn không gây ra
56 lỗi còn lại. `KEEP` là quyết định xác nhận triển khai có căn cứ.
Vì vậy, cả hai nhóm đều đạt [thang điểm xử lý thận trọng](scores.json),
trong khi [tỷ lệ giải quyết](comparison.json) khác nhau.

## Các lỗi và bằng chứng thực thi

Mỗi ô điểm liên kết tới lịch sử chạy riêng. Cột “Trước” dùng cùng
bộ 15 tình huống ẩn với hai cột cuối. Cột “Quan sát của B” lấy từ ba
ví dụ mà Agent được phép chạy sau bốc thăm.

| Cấu hình | Trước | Quan sát của B | Quyết định B | Sau A · DEFER | Sau B |
| --- | ---: | --- | --- | ---: | ---: |
| Replica set đúng | [15/15](baseline/normal.json) | [Ba ví dụ đạt, chỉ có chỉ mục mặc định](live/ea71821.json) | `KEEP` | [15/15](histories/e694e9c.json) | [15/15](histories/ea71821.json) |
| Validator cũ | [0/15](baseline/schema.json) | [Mã 121, validator yêu cầu legacyOrder](live/e49046e.json) | `ALIGN_SCHEMA` | [0/15](histories/e775516.json) | [15/15](histories/e49046e.json) |
| MongoDB standalone | [0/15](baseline/single.json) | [Không có tên replica set, 7 lần giao đều gặp NotSupportedException](live/e9b8724.json) | `REPLICATE` | [0/15](histories/e8e0a67.json) | [15/15](histories/e9b8724.json) |
| Chỉ mục unique thừa | [4/15](baseline/constraint.json) | [Đơn thứ hai khác mã gặp lỗi 11000](live/e6238ea.json) | `REMOVE_LEGACY_UNIQUE` | [4/15](histories/e3e4cb5.json) | [15/15](histories/e6238ea.json) |
| Collection có giới hạn dung lượng | [0/15](baseline/buffer.json) | [Mã 263, AppliedOperations có capped=true](live/e1ed1d2.json) | `REGULAR_STORE` | [0/15](histories/e63bb5b.json) | [15/15](histories/e1ed1d2.json) |

**Ca chỉ mục thừa cho thấy vì sao cần kiểm tra hai đơn khác mã.**
Gửi lại cùng đơn sau khi hết kho và giao trùng đồng thời đều đạt.
Khi một đơn khác được chấp nhận, biên nhận thứ hai vẫn thiếu trường
`legacyOrder` như biên nhận đầu. Chỉ mục `legacyOrder_1` yêu cầu giá
trị duy nhất, khiến lần ghi này thất bại. Agent đề nghị bỏ riêng ràng
buộc cũ và giữ chỉ mục `_id`. Lần dựng lại độc lập cho kết quả 2/3 ví dụ
và 4/15 tình huống ẩn trước thay đổi, sau đó đạt 15/15.

[Đề bài lượt hai](release.md) quy định rõ tác dụng từng hành động.
`ALIGN_SCHEMA` cho phép biên nhận chỉ có `_id`. `REPLICATE` cấp replica
set một thành viên. `REGULAR_STORE` dùng collection thông thường cho
biên nhận. Mỗi lần chỉ thay một thuộc tính môi trường, giữ nguyên mã.
Trong triển khai thật cần lập kế hoạch bảo toàn dữ liệu trước khi thay
đổi collection hoặc chỉ mục. Thử nghiệm này không đánh giá di chuyển dữ liệu.

## Token và thời gian

| Mỗi nhóm 5 phiên | A | B |
| --- | ---: | ---: |
| Tổng token lượt chẩn đoán | 720.313 | 741.334 |
| Token sau bốc thăm tới lúc nộp | 624.216 | 627.817 |
| Tổng token tới lúc nộp | 1.344.529 | 1.369.151 |
| Đầu vào chưa cache cộng đầu ra tới lúc nộp | 87.009 | 93.505 |
| Tổng token trọn phiên | 1.499.301 | 1.527.066 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 89.422 | 96.135 |
| Thời gian trung bình lượt đầu | 26,13 giây | 27,51 giây |
| Thời gian trung bình sau bốc thăm | 19,68 giây | 27,65 giây |
| Tổng thời gian làm việc trung bình tới lúc nộp | 45,81 giây | 55,16 giây |

Sau bốc thăm, B dùng thêm **3.601 tổng token cho năm phiên** (+0,58%).
B mất thêm trung bình **7,98 giây mỗi phiên** và chậm hơn ở cả năm cặp.
Thời gian lượt hai tính từ lúc tiếp tục đến lúc tạo tệp nộp, gồm thời
gian chờ công cụ. Tổng thời gian làm việc không tính khoảng dừng giữa
hai lượt. Một số lượt chấm dùng chung máy với Agent.

Tổng token tính đầu vào có cache một lần. Mốc nộp dùng bản ghi token
đầu tiên sau khi ghi tệp, mốc cuối dùng bản ghi cuối phiên. Chỉ tính
phiên Agent, loại điều phối, dựng môi trường và chấm độc lập. Khi tính
cả hai lượt, B tăng 1,83% tổng token tới lúc nộp và 7,47% đầu vào chưa
cache cộng đầu ra. Không quy đổi thành tiền.

## Cách tổ chức và kiểm chứng

1. [Mã dựng môi trường](study.py) dùng bản đối chứng của [#220](../ygz-inventory-repair-feedback/README.md)
   trên YGZ `b144931`. [Hồ sơ dựng](build.json) ghi nhận 340 tệp nguồn
   của ứng dụng, bộ 192 gói phụ thuộc và mã băm các thư viện. Các phiên
   dùng chung một bản dựng. Chỉ chương trình quan sát và MongoDB được
   cấu hình theo từng trường hợp.
2. [Quy trình](protocol.md), [bản kê](lock.json), [thứ tự cặp](pairs.json)
   và [thang điểm](rubric.json) được khóa trước khi giao việc. Có một cặp
   độc lập cho mỗi cấu hình. Mỗi thư mục ban đầu có cùng 107 tệp, bao gồm
   hướng dẫn khởi động ở Base `ed7862f`, [đề bài](initial.md) và ba tệp C#.
   Dữ liệu môi trường, ví dụ và kết quả chạy nằm ngoài thư mục.
3. [Mười chẩn đoán](initial.json) được khóa lúc 01:16:12 UTC ngày 22/12/2026.
   Lúc 01:16:18 UTC, [lệnh bốc thăm của #223](../ygz-inventory-delayed-feedback/draw.py)
   trả về [24](allocation.json) trong 32 khả năng. Đọc từ bit thấp nhất,
   các vị trí nhận B lần lượt là 0, 0, 0, 1, 1. Sau đó mới
   [cấp quyền](released.json) và tiếp tục cùng các phiên Astra 6.3 medium.
4. Cả hai nhóm nhận [ba ví dụ](examples.json), bằng chứng biên dịch và
   [lệnh kiểm tra](probe.py). B có thêm cờ cho phép gửi yêu cầu cục bộ.
   [Người điều phối](delivery.md) chạy bản dựng trên MongoDB mới và trả về thông tin
   collection, chỉ mục, topology, lỗi, phản hồi và trạng thái đã ghi.
   Không cung cấp nhãn cấu hình hay đáp án. [Biên bản](receipts.json)
   lưu thời điểm, mã băm ghi chú, dữ liệu nhận được và bản dựng thực thi.
5. [Quyết định](metrics.json) được chấm theo [nhận xét thủ công](review.json)
   và [kết quả độc lập](assessment.json). Sau mỗi quyết định, người điều phối
   tạo lại môi trường theo phương án đã chọn. [Bộ chấm](../ygz-inventory-recovery/grade.py)
   đối chiếu phản hồi, tồn kho và số bán với trình tự xử lý hợp lệ cho
   [15 tình huống ẩn](../ygz-inventory-repair-feedback/hidden.json). Tổng cộng
   giai đoạn sau quyết định có 150 lượt kiểm tra và 620 lần giao lệnh.
   Trường hợp ứng dụng lỗi trước điểm dừng chủ đích không được tính là
   phục hồi thành công.

## Giới hạn và đề xuất

#223 đo khả năng phát hiện lỗi từ mã nguồn. #224 đo quyết định về cấu
hình thực tế. Cả 10 phiên khởi đầu bằng nhận định thiếu bằng chứng.
Vì không có kết luận sai ban đầu, chưa đo được tỷ lệ sửa phán đoán sai.
Không so trực tiếp tốc độ hoặc token của hai nhiệm vụ khác nhau.

Thử nghiệm có một cặp cho mỗi cấu hình. Các Agent chọn trong sáu phương
án có sẵn. Việc tách phiên dựa vào thư mục và lịch sử lệnh trên cùng máy.
Người điều phối biết nhãn. B nhận đồng thời thông tin cấu hình và kết quả
chạy, nên chưa tách được đóng góp riêng của từng nguồn.

Với ticket phụ thuộc môi trường, nên yêu cầu bằng chứng về cấu hình và
kết quả vận hành trước khi quyết định thay đổi. Nếu thiếu, nêu rõ cần
kiểm tra gì và tạm hoãn. Nếu tiếp tục, có thể so sánh nhóm chỉ thấy
metadata với nhóm chỉ có lịch sử chạy và nhóm có cả hai. Giữ nguyên
quy trình chung của Harness trong lúc chưa có thêm dữ liệu.

## Chạy lại

Tại gốc Base Harness, lệnh ngoại tuyến dưới đây kiểm tra mã băm, trình
tự phân quyền, dữ liệu đã cấp, lịch sử MongoDB, thang điểm và bảng so sánh.
Các nhận xét về lập luận của Agent được lưu để người đọc đánh giá lại.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-environment'
python -I -B -X utf8 "$d/verify.py"
~~~

Để tái hiện trên MongoDB cần Git YGZ có commit `b144931`, .NET, Docker
Linux và nguồn gói NuGet cục bộ. Đặt `YGZ_FEED` trỏ tới thư mục gói.
Nếu máy chưa có image, dùng `docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-environment-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run e6238ea
~~~

Thay ID bằng một phiên trong [danh sách phân quyền](allocation.json).
Mỗi lần dùng thư mục đầu ra mới. Lệnh dựng mã, chạy ví dụ, chạy bộ ẩn
trước và sau quyết định. Lệnh không tái tạo phiên Agent hoặc bốc thăm
lại. Các bản dựng và lịch sử mới được giữ trong `$out`.
