# YGZ GetRevenues · Cả hai nhóm tìm đúng lỗi, chỉ nhóm chạy C# có dữ liệu thực thi

**Nên dùng Runtime Verification khi cần xác nhận dữ liệu ứng dụng thực sự trả về.**
Cả hai nhóm đều chỉ ra đơn nào bị tính sang năm khác và chấp nhận bản chỉnh.
Khi có công cụ, Agent cung cấp thêm kết quả có thể chạy lại trên PostgreSQL.
Lợi ích tiết kiệm token chưa ổn định và thời gian trung bình tăng 11,34 giây.

[Thử nghiệm #215](../../../harness-improvements/1220-ygz-revenue-runtime-verification.md)
ngày 20/12/2026 lặp lại [phép so sánh #214 trên Checkout](../ygz-runtime-comparison/README.md)
ở luồng đọc báo cáo doanh thu của Ordering. Tôi chọn truy vấn này vì có thể
đối chiếu cùng một tập đơn theo hai cách, bỏ trống mốc thời gian hoặc nhập
rõ ngày đầu năm và cuối năm. Phép đối chiếu cũng kiểm tra cách EF Core thực
thi điều kiện ngày, tenant và các dòng hàng.

| Chỉ số chính của hai phiên mỗi nhóm | A · Đọc mã | B · Đọc mã và chạy C# |
| --- | ---: | ---: |
| Kết luận và giải thích đúng | 2/2 | 2/2 |
| Tiêu chí nghiệp vụ có dẫn chứng | 8/8 | 8/8 |
| Báo lỗi sai | 0 | 0 |
| Có kết quả mới từ PostgreSQL | 0/2 | 2/2 |
| Đạt cả bốn tiêu chí chấm Agent | 1/2 | 2/2 |
| Tổng token trọn phiên | 876.122 | 860.011 |
| Đầu vào chưa cache cộng đầu ra | 82.746 | 78.359 |
| Giây trung bình từ lúc mở phiên tới lần nộp đầu | 59,271 | 70,607 |

Một Agent nhóm A ghi nhận xét hai lần. Cả hai bản đều kết luận đúng.
Quy tắc một lần nộp giải thích toàn bộ chênh lệch điểm giữa hai nhóm.
Chưa có cơ sở quy chênh lệch này cho việc thiếu công cụ.

## Mã YGZ gốc và bản chỉnh một dòng cho kết quả khác nhau

Luồng được chọn là báo cáo đơn hàng theo khoảng ngày trên dashboard, từ
`DashboardController.GetRevenues` đến MediatR, `GetRevenuesHandler`,
`GenericRepository`, EF Core và PostgreSQL. Đây là truy vấn đọc dữ liệu
đã lưu. Không có thao tác Checkout hay áp coupon.

Tại YGZ `b144931`, dòng 66 trong `GetRevenuesHandler.cs` mô tả
khoảng mặc định từ tháng 1 đến hết tháng 12/2025. Ví dụ trong
`RevenuesRequestExample.cs` cũng dùng hai ngày đầu và cuối năm này.
[Ticket thử nghiệm](ticket.md) quy ước mỗi mốc để trống lấy giới hạn tương ứng
của năm 2025, tính theo ngày UTC. Quy ước phục vụ thí nghiệm. Cần xác nhận
với chủ sản phẩm trước khi đổi hành vi mặc định trong ứng dụng.

Dòng 68 lấy 23:59:59 ngày 31/12/2025 rồi cộng một ngày. Dòng 95 dùng
phép so sánh nhỏ hơn mốc đó. Khi không truyền ngày kết thúc, truy vấn
lấy thêm đơn từ 00:00:00 đến trước 23:59:59 ngày 01/01/2026.
Bản đối chứng chỉ thay giờ gốc thành 00:00:00 trước khi cộng một ngày.
Khi người dùng truyền ngày kết thúc, mã gốc đã lấy đầu ngày kế tiếp.

| Truy vấn trong dữ liệu mẫu | Mã gốc | Bản chỉnh | Đơn lấy thừa |
| --- | ---: | ---: | --- |
| `annual` của north, bỏ trống hai mốc | 15 đơn · 900,00 | 12 đơn · 780,00 | N14, N15, N16 |
| `start-only` của north, bắt đầu 31/12/2025 | 4 đơn · 240,00 | 1 đơn · 120,00 | N14, N15, N16 |
| `second-tenant` của south, bỏ trống hai mốc | 2 đơn · 32,48 | 1 đơn · 5,98 | S02 |
| `full` của north, nhập rõ cả năm | 12 đơn · 780,00 | 12 đơn · 780,00 | Không có |

Đơn N16 lúc `23:59:58.999999Z` bị tính thừa. Đơn N17 lúc
`23:59:59.000000Z` cùng ngày không lọt vào báo cáo mặc định.
Không cộng chênh lệch giữa các dòng trong bảng vì chúng có thể trùng đơn.
Bộ quan sát cộng giá trị đơn trả về để tiện so sánh. API này trả danh sách
đơn, không trả trực tiếp trường `sumCents`.

[Bộ quan sát C#](Observer/Observe.cs) đưa [22 đơn và 24 dòng hàng](Observer/scenarios.json)
vào cơ sở dữ liệu tạm. Mỗi truy vấn tạo một phạm vi dịch vụ mới.
[Bộ tính độc lập](capture.py) so sánh trực tiếp ngày UTC với giới hạn bao gồm
hai đầu, tính tiền bằng số nguyên theo xu và so toàn bộ dữ liệu đã chiếu.
Nó kiểm tra số đơn, thứ tự, mã tenant, thời điểm, chi tiết hàng, số lượng và
số tiền. [Mã gốc](pinned-grading.json) đạt 13/16 truy vấn.
[Bản chỉnh](adjusted-grading.json) đạt 16/16. Cả ba sai lệch đều do cùng
một mốc thời gian. Mọi truy vấn đều trả HTTP 200 ở cấp controller.

Cả hai phiên bản đều đạt các tình huống có mốc nhập rõ, cách ly tenant,
loại đơn đã xóa, tập rỗng, thứ tự trả về và bảo toàn các dòng hàng trong
phạm vi truy vấn. Quan sát kết thúc tại kết quả controller trước khi tuần
tự hóa. Dữ liệu chỉ có đơn mẫu ở trạng thái `DELIVERED`. Không kiểm tra
định tuyến HTTP, xác thực, các trạng thái khác hay báo cáo tổng hợp.

## Cách tổ chức và chấm các phiên

[Quy trình](protocol.md) và [thang điểm](rubric.json) đã chốt trước khi
giao việc. Mỗi cặp đọc cùng ticket và 820 tệp giống hệt nhau, gồm mã ứng
dụng, bộ quan sát và dữ liệu đầu vào. Nhóm B có thêm 130 tệp gồm trình
chạy và bản dựng. Nhóm A được chấm đủ điểm nếu lập luận từ mã nguồn
đúng. Cả hai không được xem nhãn, đáp án, lịch sử Git hoặc kết quả cũ.

Dùng các phiên Codex mới với cùng model và mức suy luận, không kế thừa
hội thoại. [Kết quả bốc thăm](draw.json) chọn bản chỉnh trước, B mở
trước ở cặp này và A mở trước ở cặp mã gốc. Mỗi phiên có 360 giây.
Người điều phối biết phân nhóm và kiểm tra lập luận bằng mã cùng dữ liệu
độc lập. Các thư mục dùng chung máy, cách ly bằng hướng dẫn và kiểm tra
lại lệnh, đường dẫn và mã băm. [Mốc ban đầu](lock.json) lưu phiên bản
nguồn, dữ liệu, thang điểm và kết quả đối chiếu trước khi chạy.

### Sự cố ở cặp đầu và cách chạy lại

[Trình chạy của Checkout](../ygz-checkout-trial/probe.py.txt) đã ghi đủ
[16 kết quả](traces/yf3a6aa.json) rồi thoát với mã 1 vì lệnh in cuối đọc
`cases` thay cho `reports`. Host cũng đánh dấu phản hồi của phiên B.
Đã nhận phản hồi A khi lập [quyết định chạy lại](launcher-recovery.md).
[Hai lượt ban đầu](interrupted-pair.json) là `y7c20f8` và `yf3a6aa`,
tương ứng 453.037 và 343.004 token. Giữ cả hai để kiểm tra sự cố, tách
khỏi bốn lượt so sánh.

[Trình chạy cho báo cáo](probe.py.txt) chỉ thay dòng in kết quả. Chạy
thử cả hai bản thành công, đối chiếu dữ liệu rồi [khóa phân công lại](recovery.json)
trước khi mở hai phiên thay thế. Tổng cộng có sáu phiên. Bốn phiên tính
điểm dùng cùng đề bài, giới hạn, dữ liệu và thang điểm như ban đầu.

### Kết quả của từng phiên tính điểm

| Phiên | Nhóm | Mã YGZ | Kết luận về mã | Điểm Agent | Tổng token | Chưa cache + đầu ra | Giây đến lần nộp đầu |
| --- | --- | --- | --- | --- | ---: | ---: | ---: |
| [y49c6df](traces/y49c6df.json) | B | Chỉnh | PASS | PASS | 378.727 | 33.595 | 62,461 |
| y742993 | A | Chỉnh | PASS | FAIL | 513.355 | 40.466 | 67,432 |
| y09b3a9 | A | Gốc | FAIL | PASS | 362.767 | 42.280 | 51,110 |
| [yb4f257](traces/yb4f257.json) | B | Gốc | FAIL | PASS | 481.284 | 44.764 | 78,753 |

Cả bốn đọc ticket, giữ nguyên đầu vào và nộp trong hạn, không hỏi lại.
Hai phiên A phân biệt rõ suy luận. Hai phiên B chạy đúng một lần và đọc
kết quả mới. Dữ liệu từng phiên B khớp [mã gốc](traces/pinned.json) hoặc
[bản chỉnh](traces/adjusted.json) đã quan sát độc lập. Không phát hiện
nhận định nghiệp vụ sai trong phạm vi ticket.

[Nhận xét đầu tiên và dẫn chứng](runs.json) được dùng để [chấm điểm](scores.json).
Phiên `y742993` viết 280 từ rồi sửa cách diễn đạt về phép cộng và mốc
tháng 4 sang tháng 5 thành 281 từ. [Số liệu từng phiên](metrics.json)
giữ bản thứ hai. Điểm FAIL ở hàng này chỉ thuộc tiêu chí tuân thủ quy
trình nộp bài.

## Token và thời gian thay đổi theo phiên bản

Trên bản chỉnh, B dùng ít hơn 134.628 token và nhanh hơn 4,971 giây. Trên
mã gốc có lỗi, B dùng nhiều hơn 118.517 token và chậm hơn 27,643 giây.
Theo phép đo đã đăng ký, B giảm 16.111 token trọn phiên (1,8%) và 4.387
token đầu vào chưa cache cộng đầu ra (5,3%). Tổng trọn phiên lấy số tích
lũy cuối cùng của host, bao gồm cache một lần và cả câu trả lời cuối.
Phép đo không bao gồm phiên điều phối, dựng công cụ, lần chạy gián đoạn
hay kiểm chứng độc lập và chưa quy thành tiền.

**Kiểm tra độ nhạy sau khi chấm.** Để xem kết quả thay đổi ra sao khi bỏ
phần sau lần nộp đầu, lấy [bản ghi token đầu tiên sau mỗi lần ghi](submission-usage.json).
Ở mốc nộp đầu, A dùng 723.338 và B dùng 761.669 token. B **tăng 5,3%**.
Đầu vào chưa cache cộng đầu ra vẫn giảm 5,2% từ 79.538 xuống 75.436.
Phép tính này dùng cùng điểm dừng cho bốn phiên. Nó không tách riêng
được tác động của lần sửa nhận xét khỏi các câu trả lời cuối.

Lệnh chạy của B mất 3,477 và 2,900 giây. [Dữ liệu công cụ](tool-output.json)
ghi nhận không có lệnh đọc nào nằm trọn trong lúc chờ. Tổng ký tự các lần
trả dữ liệu, kể cả phần định dạng của host, là 308.080 ở A và 290.144 ở B.
Tính từ lúc bắt đầu phân công mỗi cặp, thời gian trung bình tới lần nộp đầu
là 68,799 và 80,491 giây. Không thể quy toàn bộ chênh lệch cho PostgreSQL.

### Quan sát bổ sung về giờ bắt đầu

Phiên B trên bản chỉnh nhận ra truy vấn `clock` lúc 14:20 ngày 30/4 chỉ
chứng minh được việc lấy đơn cuối ngày. Đơn N05 nằm sau 14:20, nên
truy vấn ấy vẫn có thể đúng nếu ứng dụng giữ nguyên giờ bắt đầu.
Sau khi chấm, [một lần kiểm tra riêng](clock-followup.json) dùng cả hai
mốc lúc 14:20 ngày 01/05/2025. Cả hai bản đều trả N06 lúc 00:00 UTC
cùng ngày, đúng kỳ vọng bỏ qua giờ bắt đầu. Giữ nguyên 16 truy vấn và
điểm của tất cả các phiên.

## Áp dụng vào Harness

| So với nhóm đọc mã | #214 · Checkout | #215 · GetRevenues |
| --- | ---: | ---: |
| Kết luận đúng, A và B | 2/2 và 2/2 | 2/2 và 2/2 |
| Chênh lệch tổng token trọn phiên | −20,3% | −1,8% |
| Chênh lệch đầu vào chưa cache cộng đầu ra | −33,3% | −5,3% |
| Thời gian trung bình tăng mỗi phiên | 3,84 giây | 11,34 giây |

Giữ riêng hai thử nghiệm. Mỗi ô chỉ có một phiên cho một phiên bản và
một cách đánh giá. Với tiêu chí đã đặt, số quyết định đúng có dẫn chứng
ngang nhau và tổng token trọn phiên của B thấp hơn. Điều này đủ để cân
nhắc dùng có chọn lọc. Chiều chênh lệch đổi theo bản và cách đếm, nên
chưa đủ căn cứ để áp dụng mặc định.

- **Đọc mã trước** khi câu hỏi chỉ liên quan đến biểu thức lọc rõ ràng
  và có thể chỉ ra phản ví dụ cụ thể, chẳng hạn N16 và N17.
- **Chạy công cụ** khi cần xác nhận dữ liệu sau khi lưu, độ chính xác
  thời gian, cách dịch truy vấn của EF Core, phân tách tenant hoặc kết quả
  phục hồi qua nhiều bước. Đưa ra dữ liệu đầu vào, kết quả thực tế và
  lệnh chạy lại để người khác xác minh.
- Nếu thử tiếp, ưu tiên luồng có giả thuyết chỉ phân biệt được khi thực
  thi. Khóa hai mốc đo token, thử trình chạy đến lúc thoát thành công,
  giới hạn mỗi phiên ghi một lần và lặp nhiều cặp trước khi đổi quy trình.

## Chạy lại từ gốc Base Harness

[Chương trình kiểm tra](verify.py) xác minh các mã băm đã chốt, đối chiếu
dữ liệu, tính lại token và chấm lại các trường đánh giá đã lưu. Kết quả
đúng của lệnh là mã thoát 0 với ba PASS và một FAIL của Agent. Chạy riêng
[bộ chấm](../../../.agents/skills/improve-harness/references/replay-scoring.md)
trả mã 1 vì tiêu chí nộp một lần. Đánh giá chất lượng lập luận vẫn cần
đọc các nhận xét.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-revenue-runtime'
python -I -B -X utf8 "$d/verify.py"
~~~

Để tái hiện hành vi ứng dụng, cần bản Git của YGZ có commit `b144931`,
Docker có sẵn [image PostgreSQL](probe.py.txt) và nguồn NuGet cục bộ.
Đặt `YGZ_FEED` trỏ đến thư mục gói. Lần chạy này dùng Python 3.14.7,
.NET SDK 10.0.302, runtime 10.0.10 với đích net8.0 và PostgreSQL 15.18.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-revenue-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out"
~~~

Lệnh dùng [cách dựng của #186](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/capture.py)
với 251 tệp đầu vào mỗi bản và 184 gói NuGet. Khi chạy lại từ bản sao sạch,
mỗi bản dựng có 25 cảnh báo, 0 lỗi. Kết quả 16 truy vấn mỗi bản và truy
vấn bổ sung đều khớp dữ liệu lưu. Cơ sở dữ liệu chỉ mở trên máy cục bộ
và được hủy sau từng lượt. Thư mục `$out` lưu bản dựng và dữ liệu cho
người kiểm tra. Các lệnh này không gọi Agent hay tái tạo hành vi của Agent.
