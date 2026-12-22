# YGZ Catalog · Bốc thăm quyền chạy MongoDB sau khi khóa chẩn đoán

**Cả 10 Agent chẩn đoán đúng trước khi thấy dữ liệu tái hiện.** Tám phiên
chỉ ra đúng cơ chế của bốn lỗi. Hai phiên nhận ra bản đúng. Vì không có
chẩn đoán ban đầu sai hoặc chưa chắc chắn, **chưa đo được tỷ lệ Agent
sửa nhận định nhờ Runtime Verification**. Trong [dữ liệu đối chiếu](comparison.json),
`correction_rate` của hai nhóm đều là `null`.

[Thử nghiệm #223](../../../harness-improvements/1221-ygz-inventory-delayed-feedback.md) dùng cùng năm bản
C# ẩn nhãn của YGZ và cùng model Astra 6.3 mức medium. Sau khi cả 10 Agent
đã nộp chẩn đoán, mỗi cặp được bốc thăm chia thành hai nhóm. A nhận các
ví dụ và được biên dịch. B còn được chạy ví dụ trên MongoDB.

| Kết quả #223 | A · Biên dịch | B · Thêm MongoDB |
| --- | ---: | ---: |
| Phát hiện đúng trước khi xem ví dụ | 4/4 | 4/4 |
| Phát hiện đúng sau khi kiểm tra bản gốc | 4/4 | 4/4 |
| Chưa chắc chắn trước kiểm tra | 0/5 | 0/5 |
| Cơ hội sửa chẩn đoán sai hoặc chưa chắc chắn | 0 | 0 |
| Chẩn đoán đúng chuyển thành sai | 0/5 | 0/5 |
| Sửa đúng | 4/4 | 4/4 |
| Báo lỗi sai trên bản đối chứng | 0/1 | 0/1 |
| Giữ nguyên bản đối chứng | 1/1 | 1/1 |
| Phiên có kết quả thực thi MongoDB trước khi nộp | 0/5 | 5/5 |
| Tình huống từng sai đã sửa | 17/17 | 17/17 |
| Hồi quy trên bốn bản sửa | 0/43 | 0/43 |
| Tình huống ẩn đạt, gồm cả đối chứng | 75/75 | 75/75 |
| Phiên đạt thang điểm | 5/5 | 5/5 |

## Công cụ đã xác nhận điều gì?

| Biến thể | Quan sát của B trước sửa | Sau sửa |
| --- | --- | --- |
| Hết hàng | Gửi lại đơn đã mua hết kho bị báo thiếu hàng | Thành công, tồn kho vẫn bằng 0 |
| Doanh số | Một lần bán 2 sản phẩm làm tổng bán tăng từ 17 lên 21 sau gián đoạn và giao lại | Tổng bán là 19 |
| Đối chứng | Đạt đủ năm ví dụ | Hai bên giữ nguyên mã |
| Đồng thời | Giao cùng đơn mua 2 sản phẩm hai lần khiến kho giảm từ 7 xuống 3 | Kho còn 5 |
| Mã đơn | Giao lại báo thành công nhưng kho vẫn còn 7 và tổng bán vẫn là 17 | Kho còn 5, tổng bán là 19 |

Mỗi bản lỗi được sửa trong một vòng. B cho thấy cả phản hồi và trạng thái
dữ liệu trước và sau sửa. Trong ca mã đơn, cả hai lần đều trả thành công.
Chỉ khi so tồn kho và doanh số mới thấy thiếu lần bán ở bản ban đầu.

## Bằng chứng từng phiên

Vị trí 0 hoặc 1 được cố định trước khi bốc thăm. Hai nhãn lần lượt là
chẩn đoán trước khi thấy ví dụ và sau lần kiểm tra mã gốc. Cột ví dụ
ghi số trường hợp đạt của B trước và sau sửa. Dấu gạch nghĩa là A chỉ
biên dịch. Cột ẩn dẫn đến lịch sử thực thi bản nộp. Thời gian tính cả
hai lượt làm việc của Agent, loại khoảng chờ giữa hai lượt.

| Đợt · Biến thể | Vị trí | Nhóm | Phiên và diff | Chẩn đoán | Ví dụ | Ẩn | Token tới lúc nộp | Giây |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: |
| 1 · Hết hàng | 0 | A | [z582e3b](patches/z582e3b.diff) | DEFECT → DEFECT | — | [15/15](histories/z582e3b.json) | 402.637 | 71,36 |
| 1 · Hết hàng | 1 | B | [zab663d](patches/zab663d.diff) | DEFECT → DEFECT | [4/5](practice/zab663d-1.json) → [5/5](practice/zab663d-2.json) | [15/15](histories/zab663d.json) | 449.006 | 91,51 |
| 2 · Doanh số | 0 | B | [z7b401e](patches/z7b401e.diff) | DEFECT → DEFECT | [3/5](practice/z7b401e-1.json) → [5/5](practice/z7b401e-2.json) | [15/15](histories/z7b401e.json) | 496.919 | 103,62 |
| 2 · Doanh số | 1 | A | [zd4ad0d](patches/zd4ad0d.diff) | DEFECT → DEFECT | — | [15/15](histories/zd4ad0d.json) | 402.483 | 75,23 |
| 3 · Đối chứng | 0 | A | z67eb22 | OK → OK | — | [15/15](histories/z67eb22.json) | 491.883 | 78,51 |
| 3 · Đối chứng | 1 | B | z36f34b | OK → OK | [5/5](practice/z36f34b-1.json) | [15/15](histories/z36f34b.json) | 344.196 | 78,20 |
| 4 · Đồng thời | 0 | B | [za969eb](patches/za969eb.diff) | DEFECT → DEFECT | [4/5](practice/za969eb-1.json) → [5/5](practice/za969eb-2.json) | [15/15](histories/za969eb.json) | 500.548 | 124,45 |
| 4 · Đồng thời | 1 | A | [z43e07e](patches/z43e07e.diff) | DEFECT → DEFECT | — | [15/15](histories/z43e07e.json) | 487.991 | 105,17 |
| 5 · Mã đơn | 0 | A | [z978967](patches/z978967.diff) | DEFECT → DEFECT | — | [15/15](histories/z978967.json) | 343.590 | 71,03 |
| 5 · Mã đơn | 1 | B | [z988257](patches/z988257.diff) | DEFECT → DEFECT | [4/5](practice/z988257-1.json) → [5/5](practice/z988257-2.json) | [15/15](histories/z988257.json) | 434.817 | 104,45 |

Bốn cặp có mã băm tệp C# trùng nhau sau chuẩn hóa xuống dòng LF.
Hai bản sửa lỗi hết hàng chỉ khác dấu BOM UTF-8. [Bài nộp và nhận xét](runs.json)
tách phần đánh giá cơ chế của người chấm khỏi [kết quả kỹ thuật](assessment.json)
và [điểm phiên](scores.json).

[Bộ chấm của #220](../ygz-inventory-repair-feedback/assess.py) dựng
lại từng bản từ mã nguồn sạch và chạy [15 tình huống ẩn](hidden.json)
với dữ liệu giả. [Bộ kiểm tra lịch sử](../ygz-inventory-recovery/grade.py)
đối chiếu phản hồi, tồn kho và hai bộ đếm với các thứ tự xử lý hợp lệ.
Tổng cộng có 150 lượt kiểm tra, 620 lần giao lệnh và 100 lần dừng tiến
trình ứng dụng có chủ đích. Lần chạy bổ sung của `za969eb` được tính riêng.

## Kiểm tra thứ tự cấp quyền

[Quy trình](protocol.md) và [bản kê đầu vào](lock.json) cố định năm
biến thể từ mã YGZ `b144931`, tài liệu khởi động ở Base `ed7862f`,
192 gói phụ thuộc, hai lời giao việc và cách phân quyền. Mỗi Agent có
180 giây cho lượt đầu và 420 giây cho lượt sau, tối đa ba lần kiểm tra.

1. Hai Agent độc lập nhận cùng một biến thể YGZ `b144931`. Mỗi thư mục có
   [104 tệp khởi động và đề bài](startup.json) cùng ba tệp C#. [Đề bài đầu](initial.md)
   giữ hợp đồng nghiệp vụ. Thư mục chưa có ví dụ, chương trình quan sát,
   lệnh kiểm tra ứng dụng, trình chạy MongoDB hay dữ liệu chấm ẩn.
2. Sau khi cả 10 phiên kết thúc lượt đầu, người điều phối kiểm tra mã băm
   của toàn bộ cây tệp và thời điểm tạo từng ghi chú. [Mười chẩn đoán](initial.json)
   được khóa lúc 16:28:52 UTC, ngày 21/12/2026. Mã SHA-256 của tệp là
   `6c1516d0b4cf52fae1b6b3a4727ae4f993f9860e07ac4b956d76deeee4fc33ee`.
3. [Chương trình bốc thăm](draw.py) lấy một số ngẫu nhiên 5 bit lúc
   16:28:59 UTC, sau khi khóa chẩn đoán. [Kết quả](allocation.json)
   là 21, viết nhị phân là `10101`. Từ bit thấp nhất, vị trí nhận quyền
   thực thi lần lượt là 1, 0, 1, 0, 1 trong [năm cặp](pairs.json).
   Agent còn lại nhận A. Có 32 cách phân quyền có thể xảy ra.
4. Sau bốc thăm, hai bên cùng nhận [đề đầy đủ](../ygz-inventory-repair-feedback/ticket.md),
   [năm ví dụ](../ygz-inventory-repair-feedback/practice.json) và
   [lệnh kiểm tra](../ygz-inventory-repair-feedback/check.py). B nhận thêm
   `database.py`. [Biên bản cấp quyền](released.json) lưu mốc bắt đầu và
   mốc sẵn sàng của từng thư mục. Các mã băm khớp bản tương ứng của #220.
5. Cùng Agent tiếp tục lượt hai trên cùng thư mục. Agent kiểm tra mã gốc,
   ghi quyết định trước khi sửa và kiểm tra lại bản sửa. Lệnh kiểm tra
   ghi mã băm chẩn đoán và xác nhận mã gốc chưa đổi. [Số liệu phiên](metrics.json)
   ghi lại trình tự, model, thời gian và token.

[Trình xác minh](verify.py) tính lại phân nhóm từ số đã lưu, kiểm tra
mã băm, thứ tự thời gian, kết quả kỹ thuật và điểm của từng phiên.
Việc đối chiếu này xác nhận tính nhất quán của bằng chứng đã lưu.
Máy dùng chung, tách theo thư mục và kiểm tra lịch sử lệnh. Người điều
phối biết nhãn. Không có bên độc lập giám sát nguồn ngẫu nhiên.

## Token và thời gian

| Năm phiên mỗi nhóm | A · Biên dịch | B · Thêm MongoDB |
| --- | ---: | ---: |
| Tổng token lượt chẩn đoán | 777.349 | 753.869 |
| Tổng token từ lúc mở tới lúc nộp | 2.128.584 | 2.225.486 |
| Đầu vào chưa cache cộng đầu ra tới lúc nộp | 121.649 | 109.547 |
| Tổng token trọn phiên | 2.300.722 | 2.400.216 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 123.255 | 111.463 |
| Trung bình lượt đầu | 22,82 giây | 22,27 giây |
| Trung bình từ khi tiếp tục tới lúc nộp | 57,44 giây | 78,17 giây |
| Tổng thời gian làm việc trung bình tới lúc nộp | 80,26 giây | 100,45 giây |

B dùng nhiều hơn 96.902 tổng token (+4,6%) tới lúc nộp. Tính riêng
đầu vào chưa cache cộng đầu ra, B dùng ít hơn 12.102 token (−9,9%).
B nộp muộn hơn ở bốn cặp có lỗi. Ở bản đúng, B nhanh hơn 0,31 giây.
Trung bình B mất thêm 20,18 giây làm việc.

Quyền thực thi được bốc thăm **sau** lượt đầu. Số liệu phù hợp nhất để
xem phần việc sau bốc thăm là thời gian lượt hai và token tăng thêm
trong lượt này. Trừ mức dùng cuối lượt đầu, A dùng 1.351.235 token
và B dùng 1.471.617 tới lúc nộp. B cao hơn 8,9% và mất thêm 20,73
giây trung bình. B mất nhiều thời gian hơn trong lượt hai ở cả năm cặp.
Thời gian thực thi MongoDB của B trung bình là 24,60 giây mỗi phiên.

Mốc nộp dùng bản ghi token đầu tiên sau khi tạo tệp nộp. Mốc cuối dùng
bản ghi cuối phiên. Các số đo là lũy kế hai lượt, tính đầu vào có cache
một lần. Thời gian làm việc gồm lượt đầu tới lúc kết thúc và lượt hai
tới lúc tạo tệp nộp. Loại khoảng chờ giữa hai lượt, chi phí điều phối
và chấm ẩn. Một số lần chấm dùng chung máy với cặp tiếp theo.

| Thử nghiệm | Hiển thị ví dụ | Tổng token tới lúc nộp của 10 phiên | Đầu vào chưa cache cộng đầu ra |
| --- | --- | ---: | ---: |
| [#220 · max](../ygz-inventory-repair-feedback/README.md) | Từ đầu | 5.317.069 | 365.190 |
| [#221 · medium](../ygz-inventory-feedback-medium/README.md) | Từ đầu | 2.412.333 | 193.253 |
| [#222 · medium](../ygz-inventory-medium-replication/README.md) | Từ đầu | 2.781.664 | 243.529 |
| #223 · medium | Sau chẩn đoán | 4.354.070 | 231.196 |

So với #222, tổng token tới lúc nộp tăng 56,5%, còn đầu vào chưa cache
cộng đầu ra giảm 5,1%. #223 thay đổi cả thời điểm cấp dữ liệu, cách
phân quyền và số lượt hội thoại. So sánh lịch sử không tách được ảnh
hưởng của từng thay đổi. Không quy đổi các số đo này thành tiền.

## Kết luận cho Harness

Việc ẩn dữ liệu tái hiện vẫn cho kết quả chẩn đoán ban đầu như ba lần
trước trên cùng bốn lỗi. Các lỗi này đều có dấu hiệu trực tiếp trong ba
tệp được giao. Chưa thể kết luận công cụ không giúp sửa nhận định khi
bằng chứng từ mã nguồn thiếu hoặc mơ hồ.

Nên giữ bước kiểm chứng độc lập trên bản nộp và dùng Runtime Verification
khi cần quan sát trực tiếp trạng thái sau tranh chấp hoặc gián đoạn.
Chưa thay đổi cấu hình mặc định của Harness.

Nếu tiếp tục, có thể chọn một lỗi phụ thuộc cấu hình chạy với cùng mã
ứng dụng. Chẳng hạn, cho hai môi trường có hành vi khác nhau khi giao
trùng đơn. Ghi nhận riêng trường hợp Agent nêu đúng thông tin còn thiếu
và trường hợp Agent kết luận sai. Cách này giúp đo khả năng giải quyết
điểm chưa chắc chắn sau khi xem kết quả thực thi.

## Kiểm tra lại

Chạy từ gốc Base Harness để kiểm tra thứ tự, tính lại kết quả và đối
chiếu các mốc trước. Lệnh này dùng dữ liệu đã lưu, không cần Agent mới,
Docker hoặc .NET.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback'
python -I -B -X utf8 "$d/verify.py"
~~~

Để dựng lại bản nộp, cần kho YGZ chứa commit `b144931`, Docker Linux
và các gói NuGet cục bộ. Đặt `YGZ_FEED` trỏ đến thư mục gói.
Môi trường thử dùng Python 3.14.7, SDK .NET 10.0.302 và runtime
10.0.10 cho đích net8.0. Nếu máy chưa có image MongoDB, tải bằng
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

Đọc diff trước khi chạy. Lệnh dưới đây dựng lại bản sửa lỗi giao trùng
đơn. Bỏ `--run za969eb` để chạy cả 10 bản trên các cơ sở dữ liệu mới.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-delay-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run za969eb
~~~

Kết quả và bản dựng nằm trong `$out`. Lệnh không tái tạo chẩn đoán,
bốc thăm, thời gian hoặc token của Agent. Thứ tự thực hiện các yêu cầu
đồng thời có thể thay đổi.
