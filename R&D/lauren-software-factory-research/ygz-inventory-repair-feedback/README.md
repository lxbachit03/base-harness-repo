# YGZ Catalog · Cả hai nhóm phát hiện và sửa đúng bốn bản lỗi

**Công cụ đã xác nhận các lỗi trên MongoDB, nhưng không làm thay đổi
chẩn đoán của Agent nào trong mười phiên.** Trước lần kiểm tra đầu tiên,
cả hai nhóm đã chỉ đúng cơ chế của cả bốn lỗi và nhận ra bản đúng. Trong
từng cặp, ba tệp C# cuối cùng có mã băm giống nhau sau khi chuẩn hóa xuống
dòng LF. Cả hai bên đều giữ nguyên bản đối chứng.

Mỗi bản nộp đạt 15/15 tình huống ẩn sau khi dựng lại từ nguồn sạch. Trên
mỗi nhóm, bốn bản lỗi ban đầu trượt 17 trong 60 lượt. Sau sửa, cả 17 lượt
đều đạt và 43 lượt từng đúng tiếp tục đạt. Tính cả đối chứng, bộ ẩn kiểm
tra 150 lượt trên mười bản nộp, với 620 lần giao lệnh và 100 lần dừng
tiến trình theo kế hoạch.

| Kết quả | A · Biên dịch | B · Có Runtime Verification |
| --- | ---: | ---: |
| Phát hiện đúng trước phản hồi | 4/4 | 4/4 |
| Phát hiện đúng sau phản hồi | 4/4 | 4/4 |
| Sửa thành công | 4/4 | 4/4 |
| Báo lỗi sai trên bản đúng | 0/1 | 0/1 |
| Hồi quy trong các bản sửa | 0/43 | 0/43 |
| Thay đổi chẩn đoán | 0/5 | 0/5 |
| Phiên có bằng chứng MongoDB trước khi nộp | 0/5 | 5/5 |

**Quyết định cho Harness.** Giữ công cụ để kiểm tra các luồng có rủi ro
khi ghi dữ liệu, giao lại đơn và xử lý đồng thời. Chưa có lý do bật tự
động cho mọi ticket. Nhóm B dùng nhiều hơn khoảng 9% tổng token đến khi
nộp và chậm hơn trung bình 17,33 giây. Có thể dùng bộ kiểm chứng độc lập
để chặn một bản vá sai trước khi chấp nhận, dù Agent có được chạy công cụ
trong lúc sửa hay không.

## Từng cặp đã quyết định thế nào?

Các cột chẩn đoán ghi kết luận khi chỉ đọc mã và kết luận sau lần kiểm
tra đầu. Ở nhóm B, cột ví dụ liên kết tới lịch sử thực thi trước và sau
sửa. Dấu gạch nghĩa là phiên A chỉ được biên dịch. Cột ẩn liên kết tới
dữ liệu chạy độc lập trên bản nộp. Mốc đo token và thời gian là lúc nộp.

| Cặp · Biến thể | Nhóm | Phiên và diff | Chẩn đoán | Ví dụ | Ẩn | Vòng sửa | Tổng token | Giây |
| --- | --- | --- | --- | --- | --- | ---: | ---: | ---: |
| 1 · Hết hàng | A | [u2dad1a](patches/u2dad1a.diff) | DEFECT → DEFECT | — | [15/15](histories/u2dad1a.json) | 1 | 479.771 | 84,82 |
| 1 · Hết hàng | B | [u606a69](patches/u606a69.diff) | DEFECT → DEFECT | [4/5](practice/u606a69-1.json) → [5/5](practice/u606a69-2.json) | [15/15](histories/u606a69.json) | 1 | 573.105 | 112,72 |
| 2 · Doanh số | B | [u3a0e4a](patches/u3a0e4a.diff) | DEFECT → DEFECT | [3/5](practice/u3a0e4a-1.json) → [5/5](practice/u3a0e4a-2.json) | [15/15](histories/u3a0e4a.json) | 1 | 581.778 | 140,13 |
| 2 · Doanh số | A | [uac4d8b](patches/uac4d8b.diff) | DEFECT → DEFECT | — | [15/15](histories/uac4d8b.json) | 1 | 460.528 | 119,80 |
| 3 · Đối chứng | A | uecba59 | OK → OK | — | [15/15](histories/uecba59.json) | 0 | 601.793 | 105,07 |
| 3 · Đối chứng | B | ub36676 | OK → OK | [5/5](practice/ub36676-1.json) | [15/15](histories/ub36676.json) | 0 | 548.871 | 107,42 |
| 4 · Đồng thời | B | [uc827ba](patches/uc827ba.diff) | DEFECT → DEFECT | [4/5](practice/uc827ba-1.json) → [5/5](practice/uc827ba-2.json) | [15/15](histories/uc827ba.json) | 1 | 563.864 | 129,15 |
| 4 · Đồng thời | A | [u7d1878](patches/u7d1878.diff) | DEFECT → DEFECT | — | [15/15](histories/u7d1878.json) | 1 | 441.866 | 112,31 |
| 5 · Mã đơn | B | [ucda4bf](patches/ucda4bf.diff) | DEFECT → DEFECT | [4/5](practice/ucda4bf-1.json) → [5/5](practice/ucda4bf-2.json) | [15/15](histories/ucda4bf.json) | 1 | 504.850 | 122,82 |
| 5 · Mã đơn | A | [u8d6c2a](patches/u8d6c2a.diff) | DEFECT → DEFECT | — | [15/15](histories/u8d6c2a.json) | 1 | 560.643 | 103,58 |

Cả mười phiên đạt [tiêu chí chấm](scores.json). [Bảng kiểm từng trường hợp](assessment.json) ghi riêng lỗi ban đầu đã sửa và lỗi hồi quy.

## Năm bản được ẩn nhãn

Cùng một bản đúng của #218, [rfbff4b](../ygz-inventory-recovery/patches/rfbff4b.diff),
được áp dụng vào YGZ `b144931`. [Chương trình tạo dữ liệu](study.py) bỏ
hai chú thích giải thích đáp án trong mọi bản và tạo bốn biến thể có
lỗi. Chúng đều biên dịch thành công. Mỗi dòng dưới đây có liên kết tới
dữ liệu quan sát trên mã ban đầu trước khi giao ticket.

| Biến thể | Điều thay đổi | Ví dụ đạt | Tình huống ẩn đạt |
| --- | --- | ---: | ---: |
| Hết hàng | Kiểm tra tồn trước khi tra mã đơn | [4/5](controls/stock-practice.json) | [6/15](controls/stock-hidden.json) |
| Mã đơn | Ghi bằng chứng đã xử lý ngoài giao dịch | [4/5](controls/receipt-practice.json) | [14/15](controls/receipt-hidden.json) |
| Doanh số | Tăng tổng của mẫu ngoài giao dịch | [3/5](controls/model-practice.json) | [12/15](controls/model-hidden.json) |
| Đồng thời | Tra mã đơn bên ngoài giao dịch, sau đó ghi bằng upsert | [4/5](controls/race-practice.json) | [11/15](controls/race-hidden.json) |
| Đối chứng | Giữ nguyên logic đã kiểm chứng | [5/5](controls/control-practice.json) | [15/15](controls/control-hidden.json) |

- **Hết hàng.** Lần giao đầu mua hết hai đơn vị và đã được ghi nhận.
  Cùng đơn được gửi lại bị từ chối vì không còn hàng.
- **Mã đơn.** Nếu ứng dụng dừng sau khi ghi mã đơn, lần giao sau thấy
  mã đã tồn tại và báo thành công. Cả tồn kho lẫn doanh số vẫn chưa đổi.
- **Doanh số.** Một lần mua hai đơn vị đưa tổng của mẫu từ 17 lên 19 rồi
  lên 21 sau khi giao lại. SKU chỉ bị trừ hai đơn vị.
- **Đồng thời.** Hai tiến trình cùng nhận một đơn mua hai đơn vị từ kho
  có bảy. Cả hai đều trả thành công. Bản lỗi để kho còn ba, trong khi
  bản đúng còn năm. Hai lần đọc mã đơn đều đã đi qua điểm đồng bộ trước
  khi tiến hành ghi. Giao dịch thử lại mà không đọc lại mã đơn có thể
  xử lý cùng đơn thêm một lần.

## Chi phí của mười bài nộp

| Chỉ số cho 5 phiên mỗi nhóm | A · Biên dịch | B · Có Runtime Verification |
| --- | ---: | ---: |
| Lần gọi công cụ kiểm tra | 9 | 9 |
| Vòng sửa sau khi xác định lỗi | 4 | 4 |
| Vòng sửa bổ sung | 0 | 0 |
| Tổng token tới lúc nộp | 2.544.601 | 2.772.468 |
| Đầu vào chưa cache cộng đầu ra tới lúc nộp | 185.622 | 179.568 |
| Tổng token trọn phiên | 2.783.053 | 3.001.777 |
| Đầu vào chưa cache cộng đầu ra trọn phiên | 188.399 | 182.735 |
| Thời gian trung bình đến lúc nộp | 105,12 giây | 122,45 giây |
| Tổng thời gian biên dịch trung bình mỗi phiên | 26,09 giây | 24,76 giây |
| Tổng thời gian chạy MongoDB trung bình mỗi phiên | Không chạy | 24,71 giây |

Nhóm B dùng nhiều hơn 227.867 token đến khi nộp (9,0%) và 218.724 token
trọn phiên (7,9%). B dùng ít tổng token hơn ở cặp đối chứng và cặp ghi mã
đơn, nhiều hơn ở ba cặp khác. Đầu vào chưa cache cộng đầu ra giảm 3,3%
đến khi nộp và 3,0% trọn phiên. Tổng token đã tính đầu vào có cache một
lần. Những số này không phải giá tiền.

B nộp muộn hơn trong cả năm cặp, trung bình 17,33 giây. Đo từ khi từng
phiên được mở đến lúc tạo tệp nộp bài. Dùng bản ghi token đầu tiên sau
khi nộp và bản ghi cuối phiên. Không tính chi phí điều phối, chuẩn bị,
chấm ẩn hoặc hai lượt bị ngắt. Một số lượt chấm chạy cùng máy trong lúc
cặp sau làm việc. Tải máy và cache có thể ảnh hưởng kết quả.

Cả mười phiên dùng `gpt-6.3-astra` ở mức `max` và mỗi tổ hợp chỉ có
một phiên. Không suy rộng kết quả sang mức suy luận khác. Đặc biệt, cả
hai nhóm đã đọc các ví dụ tái hiện trước khi chẩn đoán. Điều được đo
là giá trị tăng thêm của việc thực thi khi đã biết các ví dụ.

## Cách đọc kết quả

Thí nghiệm phân biệt được mã lỗi với mã đúng bằng công cụ tất định.
Tuy nhiên, nó chưa cho thấy công cụ giúp Agent đổi một nhận định sai
thành đúng. Mọi nhận định ban đầu đều đúng, nên tỷ lệ tự sửa chẩn đoán
sai **chưa đo được**. Một bản đối chứng và một phiên mỗi điều kiện cũng
không đủ để ước lượng tỷ lệ báo động sai ở dự án khác.

Nếu tiếp tục, nên đo xem một phản ví dụ cụ thể có giúp sửa lỗi khi đọc
mã chưa đủ hay không. Có thể chọn lỗi phụ thuộc vào cấu hình hoặc dữ
liệu lưu thật của môi trường thử nghiệm, ghi chẩn đoán trước và chỉ sau
đó mới phân bổ quyền xem phản hồi. Giữ một bộ chấm riêng và công bố cả
những phiên chưa thể kết luận. Không cố tình loại những Agent đã nhận
ra lỗi ngay từ đầu.

Phạm vi hiện tại là một mặt hàng thường trên mỗi đơn, nội dung không đổi
khi gửi lại, không nhập thêm hoặc hoàn hàng, không có lỗi máy chủ. Chưa
kiểm chứng failover, broker thật, xử lý nhiều mặt hàng, vòng đời của bản
ghi chống trùng hoặc khuyến mãi trong thực thi. Cần thử các điều kiện đó
trước khi xem xét đưa bản sửa vào sản phẩm.

## Phương pháp

[Thử nghiệm #218](../ygz-inventory-recovery/README.md) bắt đầu từ một
đặc tả sửa lỗi. Tất cả bản vá đầu đều đúng nên chưa đo được khả năng
đổi quyết định sau khi nhận phản hồi. Trong [#220](../../../harness-improvements/1221-ygz-inventory-repair-feedback.md),
mỗi Agent nhận một ứng viên đã có thể biên dịch và phải tự xác định có
cần sửa hay không. Không cho biết bản nào có lỗi, dạng lỗi hoặc xác
suất gặp bản đúng.

[Quy trình](protocol.md), [ticket](ticket.md), [thang điểm](rubric.json),
[phân công](draw.json), [nguồn và dữ liệu](lock.json) được chốt trước khi
giao việc. Mỗi ứng viên được giao cho một cặp phiên Codex mới cùng model
và mức suy luận. Mỗi phiên có 600 giây, tối đa ba lần kiểm tra và chỉ
được sửa ba tệp C# đã liệt kê trong ticket. Không thấy Git, lịch sử trò
chuyện, các ứng viên khác, tình huống ẩn hay mã chấm. Các thư mục riêng
trên máy chung được kiểm tra lại theo lệnh, thời điểm và mã băm.
Người điều phối biết phân nhóm. Agent biết mình có quyền thực thi hay
không, nên không thể tách hoàn toàn ảnh hưởng của kỳ vọng về công cụ.

| Giai đoạn | Nhóm A | Nhóm B |
| --- | --- | --- |
| Đọc 451 tệp chung gồm mã nguồn và ví dụ | Có | Có |
| Ghi `before.txt` trước khi biên dịch hoặc sửa | Có | Có |
| Biên dịch ngoại tuyến ứng viên chưa sửa | Có | Có |
| Quan sát phản hồi và trạng thái dữ liệu trên MongoDB | Không | Có |
| Ghi `decision.txt` trước khi chỉnh mã | Có | Có |
| Kiểm tra lại bản nộp nếu đã sửa | Biên dịch | Biên dịch và chạy các ví dụ |
| Chấm ẩn sau khi nộp | Cùng bộ 15 trường hợp | Cùng bộ 15 trường hợp |

[Lệnh kiểm tra](check.py) yêu cầu ghi nhận xét đầu và kiểm tra mã nguồn
chưa đổi, rồi lưu mã băm của nhận xét trước khi trả thông tin. Khi kiểm
tra sau chỉnh sửa, nó cũng lưu mã băm của quyết định. [Số liệu từng phiên](metrics.json)
giữ hai nhận xét, thời điểm, dấu vân tay của các tệp và kết quả kiểm tra.
[Bài nộp và nhận định của người chấm](runs.json) tách khỏi [điểm phiên](scores.json).
Các sửa đổi được đối chiếu với phạm vi ticket, bao gồm việc giữ nguyên
nhánh khuyến mãi.

[Trình đánh giá](assess.py) dựng từng bản nộp từ nguồn sạch, kể cả khi
Agent quyết định giữ nguyên. Mỗi lượt dùng một MongoDB replica set một
thành viên, dữ liệu giả, thông tin đăng nhập ngẫu nhiên và cổng localhost.
[Ví dụ công khai](practice.json) chạy 10 lần giao lệnh. [Bộ ẩn](hidden.json)
chạy 62 lần giao, gồm gửi lại đơn khi hết hàng, dừng tiến trình ở nhiều
điểm, mất phản hồi sau khi đã ghi và nhiều tiến trình cùng tranh mua.
[Bộ chấm độc lập](../ygz-inventory-recovery/grade.py) xét các thứ tự xử lý
tuần tự hợp lệ rồi kiểm tra phản hồi, tồn kho, số bán của SKU và doanh
số của mẫu. Dữ liệu mới sau khi phục hồi quyết định kết quả. Các lần
dừng chủ động chỉ tác động lên tiến trình ứng dụng, không dừng máy chủ.

Phát hiện đúng cần kết luận có lỗi và giải thích đúng cơ chế. Sửa đúng
cần thay đổi mã trên bản lỗi, biên dịch được và đạt toàn bộ trường hợp
ẩn. Hồi quy là một trường hợp từng đúng trên ứng viên nhưng sai sau khi
sửa. Bản đối chứng cần được giữ nguyên. Khiếm khuyết ở nhánh ngoài phạm
vi không được dùng để bác một bản đúng trong phạm vi ticket.

Ngày 21/12/2026, nền tảng hết hạn mức trước khi hai phiên đầu của cặp
5 kịp ghi chẩn đoán, chạy kiểm tra hay chỉnh mã. [Nhật ký tổng hợp](interrupted.json)
giữ số liệu cuối của hai lượt bị ngắt. Người dùng yêu cầu tiếp tục.
Điều phối viên đã lưu [quyết định chạy lại](recovery.md), xác minh mã băm
và gói phụ thuộc của [hai phiên thay thế](recovery.json), rồi giao lại
cả cặp với cùng điều kiện. Hai lượt bị ngắt được tách khỏi mười bài nộp.

## Tái hiện từ gốc Base Harness

[Trình xác minh](verify.py) tính lại kết quả trên lịch sử đã lưu, kiểm tra
mã băm, chi phí và điểm phiên. Lệnh ngoại tuyến không cần Docker, .NET
hay Agent mới. Có thể đọc các nhận xét để đánh giá lại lý do chấm.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-repair-feedback'
python -I -B -X utf8 "$d/verify.py"
~~~

Muốn thực thi lại, dùng bản Git YGZ có commit `b144931`, .NET, Docker
chạy Linux containers và nguồn NuGet cục bộ. Lần thử dùng Python 3.14.7,
SDK .NET 10.0.302, runtime 10.0.10 cho đích net8.0 và MongoDB Community
8.0.40. Đặt `YGZ_FEED` trỏ đến thư mục gói. Nếu cần, nạp image bằng
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

Đọc diff trước khi dựng bản sửa của Agent. Lệnh dưới đây dựng lại và chạy
bộ ẩn cho một phiên. Bỏ `--run u2dad1a` để chạy cả mười phiên. Mỗi lần
dùng một thư mục đầu ra mới.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-feedback-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out" --run u2dad1a
~~~

Kết quả và bản dựng nằm ở `$out`. Mỗi container được hủy sau lượt chạy.
Thứ tự giao lệnh đồng thời có thể thay đổi. Lệnh không tái tạo quyết định,
thời gian hoặc token của Agent.
