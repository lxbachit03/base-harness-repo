# YGZ Catalog · Phục hồi khi dừng giữa hai lần ghi và xử lý đơn trùng

**Cả tám Agent đều tạo được bản vá đạt 11/11 tình huống ẩn ngay từ
lần kiểm tra đầu.** Bốn Agent được dùng Runtime Verification còn xác
nhận được kết quả trên MongoDB trước khi nộp. Không có bản đầu sai để
đánh giá khả năng tự sửa nhờ phản hồi.

Điểm đáng chú ý nằm ở thời điểm đọc lại dữ liệu. Bảy bản dùng giao dịch
để cả tồn kho, doanh số và mã đơn được ghi cùng nhau. Một bản dùng cơ
chế hoàn tất phần việc còn thiếu khi nhận lại đơn. Bản này để lại số liệu
lệch tạm thời ở 4/8 điểm dừng nhưng đều khôi phục đúng sau khi nhận lại
đơn. Nếu nghiệp vụ yêu cầu báo cáo đúng cả trong khoảng chờ gửi lại, ưu
tiên giao dịch và kiểm tra riêng tiêu chí đó.

Nhóm có công cụ dùng ít hơn 25,0% tổng token đến khi nộp và nhanh hơn
trung bình 80,29 giây. Một cặp chiếm 88,3% chênh lệch token. Nên giữ
Runtime Verification cho các ticket cần xác nhận hành vi sau lỗi. Chưa
đủ căn cứ áp dụng mặc định hoặc dự báo tiết kiệm token cho dự án khác.

## Kết quả từng phiên

Cột mã mở diff của bản nộp. Chỉ phiên `r7f10ac` có bản đầu khác bản
nộp. Các phân số mở dữ liệu chạy thật. Dấu gạch ở cột công khai nghĩa
là Agent chỉ biên dịch. Thời gian và token trong bảng dừng ở lần nộp.

| Cặp | Nhóm | Mã bản vá | Công khai | Ẩn · đầu | Ẩn · nộp | Sửa thêm | Tổng token | Giây |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | B | [r52e243](patches/r52e243.diff) | [4/4](practice/r52e243-1.json) | [11/11](histories/r52e243-first.json) | [11/11](histories/r52e243-final.json) | 0 | 833.209 | 208,73 |
| 1 | A | [rfbff4b](patches/rfbff4b.diff) | — | [11/11](histories/rfbff4b-first.json) | [11/11](histories/rfbff4b-final.json) | 0 | 758.842 | 215,54 |
| 2 | B | [rc1af44](patches/rc1af44.diff) | [4/4](practice/rc1af44-1.json) | [11/11](histories/rc1af44-first.json) | [11/11](histories/rc1af44-final.json) | 0 | 671.678 | 189,09 |
| 2 | A | [r7f10ac](patches/r7f10ac.diff) · [đầu](patches/r7f10ac-v1.diff) | — | [11/11](histories/r7f10ac-first.json) | [11/11](histories/r7f10ac-final.json) | 1 | 1.530.324 | 379,01 |
| 3 | A | [rc1c8fd](patches/rc1c8fd.diff) | — | [11/11](histories/rc1c8fd-first.json) | [11/11](histories/rc1c8fd-final.json) | 0 | 764.558 | 248,07 |
| 3 | B | [racec02](patches/racec02.diff) | [4/4](practice/racec02-1.json) | [11/11](histories/racec02-first.json) | [11/11](histories/racec02-final.json) | 0 | 651.431 | 179,38 |
| 4 | A | [r58a385](patches/r58a385.diff) | — | [11/11](histories/r58a385-first.json) | [11/11](histories/r58a385-final.json) | 0 | 832.989 | 258,65 |
| 4 | B | [r6bee8b](patches/r6bee8b.diff) | [4/4](practice/r6bee8b-1.json) | [11/11](histories/r6bee8b-first.json) | [11/11](histories/r6bee8b-final.json) | 0 | 757.426 | 202,91 |

[Bộ chấm phiên](scores.json) ghi nhận 8 PASS trên tám bài đã nộp.
Đã đối chiếu [ghi chú](runs.json), từng bản vá và [kết quả kiểm tra](assessment.json).
Mỗi nhóm có 44/44 lượt đạt ở bản đầu và 44/44 ở bản nộp. Tổng cộng là
176 lượt tình huống, 752 lần giao lệnh và 128 lần dừng chủ động, tính
cả các lần lặp của cùng mã. Tất cả điểm dừng dự kiến đều được kích hoạt.

Bốn phiên B chạy đủ bốn ví dụ công khai mỗi phiên và giữ nguyên bản đầu.
Nhóm A có một lần chỉnh sau khi biên dịch thành công. Phiên `r7f10ac`
thêm nhánh trả kết quả sớm cho đơn đã xử lý và thay đổi cách tra cứu
bản ghi khi nhiều tiến trình tranh ghi. Cả hai phiên bản đều đạt 11/11
và đều để lại bốn trạng thái tạm thời chưa nhất quán. Ở phiên `r58a385`
một lệnh tra cứu mã nguồn lỗi. Agent tìm lại được thông tin và biên dịch
thành công. Không loại lượt này.

Không có tình huống chuyển từ trượt sang đạt sau khi nhận phản hồi.
Cũng không có tình huống bản đầu đạt nhưng bản nộp trượt. Để đo trực
tiếp khả năng sửa sai, lần tiếp theo có thể cấp cùng một bản vá đã qua
biên dịch nhưng còn lỗi đã xác nhận cho cả hai nhóm, sau đó chỉ cấp kết
quả thực thi cho một nhóm.

## Cùng một kết quả sau phục hồi, khác trạng thái lúc bị ngắt

Trong tình huống `between-last`, một đơn mua cả 6 đơn vị còn lại của SKU
thứ hai. Số bán của SKU lúc đầu là 3 và tổng của mẫu là 17. Tiến trình
bị dừng ngay khi MongoDB xác nhận lệnh ghi SKU. Sau đó hai tiến trình mới
lần lượt gửi lại đúng đơn đó.

| Phiên bản và thời điểm đọc lại | Tồn SKU | Số đã bán của SKU | Tổng của mẫu | Phản hồi |
| --- | ---: | ---: | ---: | --- |
| [#217 sau khi dừng](controls/negative.json) | 0 | 9 | 17 | Chưa có |
| #217 sau hai lần gửi lại | 0 | 9 | 17 | Hai lỗi thiếu hàng |
| [rfbff4b sau khi dừng](histories/rfbff4b-final.json) | 6 | 3 | 17 | Chưa có |
| rfbff4b sau hai lần gửi lại | 0 | 9 | 23 | Hai lần thành công |
| [r7f10ac sau khi dừng](histories/r7f10ac-final.json) | 0 | 9 | 17 | Chưa có |
| r7f10ac sau hai lần gửi lại | 0 | 9 | 23 | Hai lần thành công |

[rfbff4b](patches/rfbff4b.diff) lưu mã đơn cùng với cả hai lần cập nhật
trong một giao dịch. Khi tiến trình dừng trước lúc commit, bên đọc chỉ
thấy dữ liệu cũ. Lần thử lại hoàn tất giao dịch. Các lần sau đọc được
mã đơn đã xử lý nên trả thành công dù kho đã trống.

[r7f10ac](patches/r7f10ac.diff) lưu số lượng trước khi bán vào một bản
ghi cố định. Mỗi lần ghi kiểm tra giá trị cũ để tránh cộng hoặc trừ lại.
Sau khi dừng giữa hai bước, tiến trình mới thấy tồn kho đã thay đổi và
chỉ ghi tiếp tổng của mẫu. Ở bản nộp, dữ liệu lệch tạm thời tại 4 trong
8 điểm dừng. Sau khi gửi lại, cả 11 tình huống đều đúng. Nếu không có
lần gửi lại thì không có bằng chứng số liệu sẽ tự phục hồi. Cách này
còn dựa vào giả định kho chỉ giảm và tổng đã bán chỉ tăng.

## Token, thời gian và thay đổi sau phản hồi

| Chỉ số cho 4 phiên mỗi nhóm | A · Chỉ biên dịch | B · Có Runtime Verification |
| --- | ---: | ---: |
| Số lần kiểm tra khi sửa | 5 | 4 |
| Lượt chạy công khai trong khi sửa | 0 | 16 |
| Vòng sửa thêm | 1 | 0 |
| Tổng token đến khi nộp | 3.886.713 | 2.913.744 |
| Đầu vào chưa cache cộng đầu ra đến khi nộp | 265.672 | 221.454 |
| Tổng token trọn phiên | 4.156.388 | 3.154.073 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 268.444 | 224.988 |
| Thời gian trung bình tới lúc nộp | 275,32 giây | 195,03 giây |
| Tổng thời gian biên dịch trung bình mỗi phiên | 13,08 giây | 12,05 giây |
| Thời gian chạy MongoDB trung bình mỗi phiên | Không chạy | 12,54 giây |

Cả bốn phiên B nộp nhanh hơn phiên A cùng cặp. Đến lúc nộp, B dùng ít hơn
972.969 token, giảm 25,0%. Khi tính trọn phiên, chênh lệch là 1.002.315
token, giảm 24,1%. Đầu vào chưa cache cộng đầu ra giảm lần lượt 16,6% và
16,2%. Cặp 1 đi ngược chiều về tổng token. B dùng nhiều hơn 74.367 token
đến khi nộp dù nhanh hơn gần 7 giây.

**Cặp 2 chiếm 88,3% mức giảm tổng token đến khi nộp.** Phiên A của cặp
đó sử dụng cơ chế phục hồi từng bước và kiểm tra hai phiên bản. Nếu tạm
bỏ cả cặp để xem độ nhạy, B dùng ít hơn 4,9% tổng token tới khi nộp và
5,0% khi tính trọn phiên. Thời gian trung bình ngắn hơn 43,75 giây.
Số liệu chính vẫn giữ nguyên cả bốn cặp.

Dùng [bộ đếm của host](metrics.json) ở sự kiện đầu tiên sau khi ghi
tệp nộp bài và ở cuối phiên. Tổng token tính đầu vào có cache một lần.
Thời gian tính từ khi mở phiên tới lúc nộp. Không tính chi phí điều phối,
dựng môi trường, hai phiên chưa nộp hay chạy bộ chấm ẩn vào chi phí của
Agent. Một phần quá trình chấm diễn ra trên cùng máy trong lúc cặp khác
làm việc. Tải máy, cách tiếp cận khác nhau và cỡ mẫu nhỏ đều có thể ảnh
hưởng kết quả. Không quy token thành tiền hay xem mức giảm này là hiệu
quả mặc định của công cụ.

## Giới hạn và đề xuất sử dụng

- Đơn trong thử nghiệm chỉ có một mặt hàng thường. Không có tình huống
  đổi nội dung khi dùng lại mã đơn, nhập thêm hàng, hủy đơn hoặc hoàn
  hàng. Không dùng kết quả này để quyết định chính sách cho các trường
  hợp đó. Cần chốt khóa xử lý và cách phát hiện nội dung thay đổi nếu
  mở rộng sang nhiều dòng hàng.
- Việc dừng ứng dụng được kích hoạt bằng phản hồi thật từ driver. MongoDB
  vẫn chạy. Chưa đo lỗi mạng, đổi primary, hỏng đĩa, giới hạn thời gian
  của broker hoặc gửi lại từ hệ thống thật. Trước khi đưa vào dự án,
  nên chạy lại với cách tạo client, phiên giao dịch, quyền tạo collection
  và thời hạn thực tế.
- Cần giữ bằng chứng đã xử lý đủ lâu để bao phủ cửa sổ gửi lại. Các bản
  vá trong thử nghiệm chưa có chính sách dọn dữ liệu này. Xóa quá sớm có
  thể làm một lần giao muộn trở thành giao dịch mới.
- Không yêu cầu Runtime Verification cho mọi ticket. Nên dùng khi cần
  quan sát hiệu ứng sau sự cố, xử lý trùng hoặc nhiều tiến trình cùng
  ghi. Nếu yêu cầu không cho phép số liệu lệch ngay cả trước khi gửi
  lại, cần đặt tiêu chí đó rõ ràng và chấm trạng thái ngay lúc dừng.

## Ticket và hai nhóm

[#218](../../../harness-improvements/1221-ygz-inventory-recovery-comparison.md) bắt đầu từ
[pa6aa99](../ygz-inventory-repair/patches/pa6aa99.diff), bản vá nhóm A
đầu tiên đã nộp ở [#217](../ygz-inventory-repair/README.md). Bản này
trừ tồn kho có điều kiện, sau đó mới tăng tổng số bán của mẫu sản phẩm.
Nó đã xử lý các đơn khác nhau cùng tranh mua, nhưng chưa ghi nhận đơn
nào đã được xử lý.

[Ticket](ticket.md) quy định một mã đơn đại diện cho một lần mua, một
mặt hàng thường và số lượng dương. Mọi lần gửi lại cùng mã đều có cùng
nội dung. Đơn đã nhận phải tiếp tục trả thành công kể cả khi đã hết hàng.
Đơn thiếu hàng không được thay đổi số liệu. Có thể xử lý đồng thời các
bản sao của cùng đơn và nhiều đơn khác nhau. Hệ thống sẽ gửi lại sau
khi tiến trình dừng cho đến khi nhận được phản hồi.

[Quy trình](protocol.md), [thang điểm](rubric.json), [phân nhóm](draw.json)
và [mã băm](lock.json) đã chốt trước khi giao việc. Bốn cặp dùng cùng
model, mức suy luận, đề bài và 451 tệp chung. Nhóm B mở trước trong cặp
1 và 2. Nhóm A mở trước trong cặp 3 và 4. Mỗi phiên có thư mục riêng,
không kế thừa hội thoại, lịch sử Git, bản kiểm soát hay bộ chấm ẩn.
Điều phối viên biết phân nhóm. Máy dùng chung được kiểm tra lại qua mã
băm, lệnh đã chạy và nội dung bản vá.

- **A** nhận mã C#, mã nguồn bộ quan sát, bốn tình huống ví dụ và phản
  hồi biên dịch ngoại tuyến.
- **B** nhận cùng đầu vào và thêm [trình chạy MongoDB](database.py).
  Khi biên dịch thành công, lệnh kiểm tra tự động chạy bốn tình huống
  rồi trả cả trạng thái trước và sau cùng phản hồi của từng lần gửi.

[Trình kiểm tra](check.py) lưu ba tệp C# trước khi cho Agent xem bất kỳ
phản hồi nào. Bản đầu là phiên bản hoàn chỉnh đầu tiên Agent đưa vào lệnh
kiểm tra, kể cả khi chưa biên dịch được. Một lần kiểm tra lại chỉ tính
là sửa tiếp nếu nội dung thay đổi. Phiên có tối đa ba lượt kiểm tra,
12 phút và một ghi chú tối đa 180 từ. Agent biết quyền chạy của mình
từ đầu. Không thể tách tác động của việc dự kiến có công cụ khỏi việc
đọc kết quả khi chạy.

### Vì sao phải xem cả bản đầu và bản nộp

Trong #217 không có Agent nào phải sửa lại sau khi xem kết quả kiểm tra.
Ở #218, phép so sánh chính là số bản đầu chưa đạt nhưng chuyển sang đạt
khi nộp. Nếu một bản đầu và một bản sau cùng vượt qua bộ kiểm chứng thì
có thay đổi về cách viết, nhưng chưa có bằng chứng tăng tính đúng đắn
trong phạm vi các trường hợp đã đo.

Mỗi bản được áp dụng vào cây nguồn sạch. Các tệp nộp được so mã băm
sau khi thống nhất xuống dòng LF, rồi biên dịch lại. Nếu mã đầu và mã
cuối giống hệt, hai lần chấm dùng cùng bản dựng, nhưng mỗi lần vẫn
khởi động một cơ sở dữ liệu mới. Người chấm kiểm tra thủ công phạm vi
đổi mã và đối chiếu ghi chú với các lệnh, dữ liệu và diff.

Ngày 21/12/2026, nền tảng hết hạn mức khi cặp 3 đang làm việc.
[Hai phiên bị ngắt](interrupted.json) chưa nộp bài. Phiên A chưa thay
mã và phiên B đã [sửa một phiên bản](patches/r96db37.diff) và chạy bộ
công khai. Bộ đếm cuối lần lượt là 526.085 và 508.924 token. Giữ riêng
hai lượt này, không cộng vào kết quả của bốn cặp đã nộp. Khi người
dùng yêu cầu tiếp tục, điều phối viên đã lưu [quyết định phục hồi](recovery.md),
tạo [hai thư mục thay thế](recovery.json), đối chiếu mã băm và chạy lại
nguyên cặp. Đề bài, bộ chấm và thứ tự mở phiên được giữ nguyên.

## Tạo gián đoạn và đo kết quả

[Trình dựng](lab.py) áp dụng bản vá #217 vào bản sao mã YGZ tại
`b144931`. Bộ quan sát dùng MongoDB Community 8.0.40, một thành viên
replica set trong Docker trên localhost, chỉ có dữ liệu giả. Hai repository
nhận một MongoDB client có theo dõi sự kiện. Trong YGZ thật, mỗi repository
tạo client riêng. Cần kiểm tra cách chia sẻ client và session khi tích hợp.
Thí nghiệm chỉ thay client để theo dõi lệnh ghi và giữ nguyên logic nghiệp
vụ của bản xuất phát.

[Mỗi lần giao đơn](Worker.cs) chạy trong tiến trình C# mới. Những lệnh
cùng đợt chờ khởi động xong rồi cùng nhận tín hiệu chạy. [Tiến trình điều
phối](Observe.cs) giữ kết nối riêng, kiểm tra mã thoát và đọc lại hai
SKU cùng mẫu sản phẩm sau mỗi đợt.

Có bốn cách tạo gián đoạn. Tiến trình xử lý thoát ngay sau lệnh ghi SKU
thành công, sau lệnh ghi mẫu thành công, sau lệnh ghi dữ liệu đầu tiên,
hoặc sau khi handler trả thành công nhưng trước khi chuyển phản hồi về.
Với ba cách đầu, tín hiệu đến từ driver khi MongoDB xác nhận lệnh ghi.
Một lệnh bên trong giao dịch có thể được xác nhận trước khi giao dịch
commit. Mã thoát 86 và tên điểm dừng cho phép phân biệt gián đoạn có
chủ đích với lỗi ứng dụng. Máy chủ vẫn chạy và có thể thu hồi giao dịch
bị bỏ dở. Thời hạn giao dịch trong môi trường thử là 5 giây.

[Bộ kiểm tra](grade.py) tính kết quả theo **mã đơn duy nhất**. Với các
lệnh đồng thời, nó xét mọi thứ tự tuần tự có thể khớp cả phản hồi và
dữ liệu sau khi ghi. Mỗi đợt đã xử lý xong phải trả đúng quyết định cho
từng mã đơn, trừ tồn và tăng số đã bán của từng SKU đúng một lần, đồng
thời bảo toàn tổng số bán của mẫu. Trạng thái khi dừng được ghi riêng.
Bộ chấm không bắt buộc giao dịch nếu một cơ chế khác cũng phục hồi được
đúng theo ticket. Khi có sai lệch, bộ chấm dừng tính điểm tình huống đó
ở bước sai đầu tiên. Lịch sử vẫn giữ các lần giao sau.

| Kiểm soát trước khi giao ticket | 4 ví dụ công khai | 11 tình huống ẩn |
| --- | ---: | ---: |
| Bản xuất phát #217 | [0/4](controls/base-dev.json) | [0/11](controls/negative.json) |
| [Bản dùng giao dịch và lưu mã đơn](reference.py) | [4/4](controls/dev-b.json) | [11/11](controls/positive.json) |

Trong ví dụ `between`, SKU còn 2 và mẫu đã bán 17. Bản xuất phát bị dừng
sau khi trừ 2. Lúc đó kho về 0 và tổng của mẫu vẫn là 17. Hai lần giao
lại đều báo thiếu hàng. Với bản kiểm soát, lần dừng để lại 2 và 17. Lần
giao lại hoàn tất một lần bán, đưa hai số về 0 và 19.

## Những điểm bộ chấm kiểm tra

| Nhóm | Tình huống ẩn | Điều phải quan sát |
| --- | --- | --- |
| Gửi lại | `serial`, `no-reply` | Giữ nguyên kết quả của đơn đã xử lý khi kho đã cạn, kể cả khi mất phản hồi và có đơn khác xen vào |
| Gián đoạn | `between-room`, `between-last`, `after-model`, `first-write`, `repeated-stop` | Phục hồi đơn khi còn hàng hoặc hết hàng, kể cả khi lần thử tiếp theo lại bị ngắt |
| Đồng thời | `same-last`, `two-skus`, `contend`, `restart-race` | Trùng mã không tăng số lượng bán, các đơn khác nhau cùng tranh hàng và hai SKU chung mẫu vẫn giữ đúng số liệu |

Một lượt chấm ẩn gồm 47 lần giao lệnh ở 39 bước, trong đó có tám lần
dừng chủ động. Tính đúng theo đơn và tính đúng theo số bán là hai yêu cầu
riêng. Trả lỗi thiếu hàng sau khi mất phản hồi vẫn sai dù kho còn đúng.
Ngược lại, mọi lần giao cùng báo thành công vẫn có thể sai nếu doanh số
tăng nhiều lần cho một đơn.

## Tái hiện kết quả

[Trình xác minh](verify.py) kiểm tra mã băm, ảnh chụp từng phiên bản,
kết quả trên [bộ công khai](practice.json) và [bộ ẩn](hidden.json), rồi
chấm lại lịch sử và tính số token. Chạy từ gốc Base Harness. Lệnh đầu
chỉ cần Python, không gọi Agent hay dịch vụ ngoài.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-recovery'
python -I -B -X utf8 "$d/verify.py"
~~~

Để thực thi lại, dùng Git có YGZ `b144931`, .NET và Docker chạy Linux
containers. Lần đo này dùng Python 3.14.7, SDK .NET 10.0.302, runtime
10.0.10 cho đích net8.0 và 192 gói NuGet. Đặt `YGZ_FEED` trỏ đến thư
mục chứa gói cục bộ. Nếu chưa có image đã chốt, lệnh nạp là
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

Đọc diff trước khi dựng mã của Agent. Lệnh sau thực thi cả bản đầu và
bản nộp của một phiên. Mỗi phiên bản dùng một replica set cục bộ mới,
cổng ngẫu nhiên trên localhost và dữ liệu tạm. Khi hai phiên bản có cùng
mã băm, chúng dùng lại bản dựng. Mỗi lần chạy có cơ sở dữ liệu riêng.
Kết quả nằm trong `$out` và các container được hủy sau khi chạy.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-recovery-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run r52e243
~~~

Đổi mã phiên hoặc bỏ `--run r52e243` để chạy cả tám phiên. Dùng thư mục
đầu ra mới mỗi lần. [Trình chấm](assess.py) so kết quả từng tình huống.
Nó cho phép thay đổi thứ tự nhận đơn. Không lệnh nào tái tạo được hành vi
Agent hay mức dùng token từ mã nguồn.
