# YGZ Catalog · Hai lệnh cùng mua được sản phẩm cuối cùng

**Hãy kiểm tra số hàng được nhận bán cùng với tồn kho và số đã bán.**
Ở YGZ `b144931`, hai lệnh trừ cùng đơn vị cuối đều báo thành công.
MongoDB chỉ lưu một lần bán. Nếu chỉ kiểm tra tồn kho có âm hay không,
cả hai phiên bản đều có vẻ đúng.

Trong [thử nghiệm #216](../../../harness-improvements/1220-ygz-inventory-runtime-verification.md) ngày 20/12/2026,
cả tám nhận xét đã lưu đều đánh giá đúng phiên bản và chỉ ra cơ chế.
Agent có Runtime Verification bổ sung được lịch sử đọc, ghi và kết quả
thực tế của 67 lệnh mỗi phiên. Nhóm này dùng nhiều hơn 10,9% tổng token
đến khi nộp và chậm hơn trung bình 6,72 giây. Ba phiên gặp lỗi trả lời
sau khi lưu nhận xét, nên thiếu số liệu trọn phiên.

| Bằng chứng | A · Đọc mã | B · Đọc mã và chạy MongoDB |
| --- | ---: | ---: |
| Bài lưu kết luận đúng, có giải thích | 4/4 | 4/4 |
| Tiêu chí nghiệp vụ có dẫn chứng | 16/16 | 16/16 |
| Báo lỗi sai | 0 | 0 |
| Có dữ liệu thực thi mới | 0/4 | 4/4 |
| Phiên đạt theo bộ chấm | 3/4 | 2/4 |
| Phiên chưa kết luận vì lỗi trả lời | 1/4 | 2/4 |
| Tổng token đến khi nộp | 1.239.051 | 1.374.592 |
| Đầu vào chưa cache cộng đầu ra đến khi nộp | 139.664 | 135.898 |
| Giây trung bình từ khi mở phiên tới lúc nộp | 59,84 | 66,56 |

**Quyết định** — Giữ công cụ trong R&D để tái hiện lỗi đồng thời khi cần
xác định chính xác dữ liệu đã lưu. Chưa có lý do đưa nó vào mọi ticket.

## Tồn kho không âm vẫn có thể bán vượt số hàng

Trong YGZ `b144931`, hai consumer `OrderConfirmedIntegrationEventHandler`
và `OrderPaidIntegrationEventHandler` đều gửi `DeductQuantityCommand`.
Thử nghiệm bắt đầu ở `DeductQuantityHandler.Handle`. Mỗi lệnh là một đơn
khác nhau với một mặt hàng thường. Hai SKU cùng thuộc một mẫu sản phẩm.
Mỗi lượt bắt đầu với `TotalSold` là 2 và 3, `OverallSold` là 5.

| Tình huống | Mã YGZ gốc | Bản đối chứng |
| --- | --- | --- |
| Tuần tự, mua 2, 2, 1 từ SKU có 3 và mua 5 từ SKU có 4 | Chấp nhận lệnh thứ nhất và thứ ba. Bán 3, tổng mẫu lên 8 | Giống mã gốc |
| Còn 1, hai lệnh cùng mua 1 | Cả hai thành công. Kho về 0 nhưng số đã bán chỉ tăng 1 | Một thành công, một báo thiếu |
| Còn 6, bốn lệnh cùng mua 1 | Cả bốn thành công. Kho còn 5, số đã bán của SKU là 3 | Kho còn 2, số đã bán là 6 |
| Còn 5, ba lệnh mua 3, 2 và 1 | Nhận cả 6 đơn vị. Ghi nhận ở SKU chỉ 1, 2 hoặc 3 tùy lượt ghi cuối | Hai lệnh thành công. Có thể bán tổng cộng 3, 4 hoặc 5 |
| Hai SKU đều còn 4, mỗi SKU bán 2 | Kho cả hai còn 2, từng SKU đúng. Tổng mẫu lên 7, thiếu 2 | Tổng mẫu lên 9 |
| Còn 2, sáu lệnh cùng mua 1, chỉ đồng bộ lúc bắt đầu | Cả sáu thành công trong năm lượt chạy ban đầu | Đúng hai thành công mỗi lượt |

Bảng dùng dữ liệu [chạy trước trên mã gốc](traces/pinned.json) và
[bản đối chứng](traces/guarded.json). Các giá trị có thể có ở tình huống
mua 3, 2 và 1 được suy từ thứ tự thực thi. Không giả định đơn đến trước
sẽ thắng. Bốn tình huống giữa bảng chạy ba lần mỗi tình huống.

## Vì sao có lệnh báo thành công nhưng số liệu bị thiếu

Trong `Services/Catalog/YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs`,
handler đọc SKU, kiểm tra số có sẵn rồi gọi `SKU.DeductQuantity`.
Phương thức này trừ tồn và cộng số bán trên đối tượng đã đọc. Handler
đọc mẫu sản phẩm, cộng số đã bán một lần trên đối tượng và ghi mẫu đó
hai lần, trước và sau khi ghi SKU.

`MongoRepository.UpdateAsync` ở
`Services/Catalog/YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs`
gọi `ReplaceOneAsync` theo ID. Hai lệnh có thể thay cùng một tài liệu bằng
hai ảnh chụp cũ. Nếu cả hai ghi cùng giá trị, lần ghi sau có thể cho
`ModifiedCount = 0`. Repository trả `false`. Theo phép chuyển kiểu trong
`Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Abstractions/Result/Result.cs`,
`Result<bool>` lúc đó có `IsSuccess = true` và `Response = false`.
Handler bỏ qua kết quả ghi mẫu đầu, kiểm tra `IsFailure` ở hai lần ghi
còn lại rồi trả `true`.

Kiểm tra thêm `Response` vẫn chưa đủ. Trong [lượt mixed đầu của ia0e33a](traces/ia0e33a.json),
cả ba lần ghi SKU đều trả `true`, nhưng kho từ 5 chỉ xuống 3 dù các lệnh
nhận tổng cộng 6. Mỗi lần ghi thực sự đã thay đổi tài liệu. Lần ghi sau
vẫn có thể xóa tác động của lần trước.

[Bản đối chứng](capture.py) dùng điều kiện ID và `AvailableInStock >= quantity`
trong cùng một `UpdateOneAsync` với hai phép `$inc` trên SKU. Nếu không
khớp tài liệu nào, lệnh trả lỗi thiếu hàng. Chỉ khi khớp mới tăng
`OverallSold` bằng một `$inc` riêng. Phép cộng này bảo toàn cả hai lần bán
trên hai SKU cùng mẫu trong các tình huống đã chạy.

## Cách bố trí đối chứng

[Đề bài](ticket.md), [cách chấm](rubric.json), [quy trình](protocol.md)
và [mã băm đầu vào](lock.json) được chốt trước phiên đầu tiên. Trong mỗi
cặp, A đọc mã và B có thêm quyền chạy `python -I -B probe.py` một lần.
448 tệp chung khớp từng byte, gồm [dữ liệu](Observer/scenarios.json),
[bộ quan sát](Observer/Observe.cs) và nguồn ứng dụng. 133 tệp bổ sung ở B
gồm trình chạy và bản dựng. Cả hai có thể đạt điểm tối đa. Không cung cấp
nhãn phiên bản, đáp án, kết quả trước hay lịch sử Git.

[Bốc thăm](draw.json) chọn thứ tự phiên bản trong khối đầu. Khối thứ hai
đảo thứ tự phiên bản và đảo nhóm mở trước cho từng phiên bản. Tám phiên
Codex mới cùng model và mức suy luận. Mỗi phiên có thư mục riêng trên cùng
máy, không kế thừa hội thoại và có sáu phút để nộp một nhận xét tối đa 300
từ. Phân tách bằng hướng dẫn và kiểm tra lại lệnh, thư mục và mã băm.
Người điều phối biết phân nhóm và đọc từng bài để đánh giá lập luận.

Mỗi lần chạy có 67 lệnh chia thành 18 lượt. Mỗi lượt dùng các ID mới.
Bộ quan sát gọi trực tiếp handler với repository riêng cho mỗi yêu cầu.
Các lần đọc, ghi, chuyển đổi BSON và truy vấn lại đều qua MongoDB.
Bốn tình huống đồng bộ giữ kết quả đọc SKU đến khi tất cả đã đọc SKU,
rồi làm tương tự với mẫu sản phẩm. Cách này tạo ra lịch chạy hợp lệ
với nhiều yêu cầu cùng nhìn thấy số ban đầu. Lượt chạy tự do chỉ mở
cùng lúc, không trì hoãn các lần đọc.

[Bộ chấm độc lập](grade.py) thử các thứ tự xử lý tuần tự cho từng
nhóm lệnh đồng thời, tối đa 720 thứ tự với sáu lệnh. Nó kiểm tra danh
sách chấp nhận và từ chối theo ID, số lượng đã bán theo SKU, tồn kho và
tổng của mẫu. Nếu nhận quá số có sẵn, phép trừ cho kết quả âm là dấu
hiệu mâu thuẫn. Không yêu cầu cơ sở dữ liệu lưu số âm.

## Kết quả của bốn cặp

Tất cả đã đọc ticket, dùng đúng thư mục, nộp một lần trong hạn và giữ
nguyên đầu vào. Không có câu hỏi lặp lại. Cả bốn Agent đọc mã nêu rõ
đâu là suy luận. Cả bốn Agent có công cụ chạy đúng một lần và đọc dữ liệu
mới. Cả hai nhóm đều giải thích được sự khác biệt giữa kết quả ghi ở
repository và kết quả chấp nhận đơn của handler.

| Cặp | Phiên bản | Phiên A | Phiên B và dữ liệu | Kết luận A và B | Token A | Token B | Giây A | Giây B |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | Gốc | i0327bb | [ia0e33a](traces/ia0e33a.json) | FAIL | 404.893 | 462.756 | 69,773 | 79,746 |
| 2 | Có điều kiện | if80ea6 | [iadbd8c](traces/iadbd8c.json) | PASS | 281.885 | 326.784 | 58,004 | 63,190 |
| 3 | Có điều kiện | i527799 | [ifdee5a](traces/ifdee5a.json) | PASS | 282.710 | 311.355 | 58,419 | 60,845 |
| 4 | Gốc | i24463d | [ia4001b](traces/ia4001b.json) | FAIL | 269.563 | 273.697 | 53,169 | 62,457 |

Bảng dùng [bài đã lưu](runs.json) và [bản ghi sử dụng đầu tiên sau khi nộp](metrics.json).
Mỗi bài có từ 227 đến 278 từ. Ở hai phiên B trên mã gốc, cả mười lượt
chạy tự do đều nhận sáu lệnh mua một đơn vị từ kho chỉ có hai. Ở hai
phiên B trên bản đối chứng, mỗi phiên ghi nhận 39 lệnh thành công và
28 lệnh báo thiếu. Một số yêu cầu thất bại từ bước đọc, số còn lại
không khớp điều kiện khi ghi. Phân bổ này phụ thuộc lịch thực thi.

### Phiên trả lời và bài đã lưu

Nền tảng báo lỗi khi trả lời cuối ở `ia0e33a`, `if80ea6` và `ia4001b`.
Cả ba đã ghi bài và có số liệu lúc nộp trước lỗi. Hai phiên có công cụ
trong số này đã chạy thành công và lưu dữ liệu. Không chạy thay thế.
[Bộ chấm phiên](scores.json) giữ trạng thái lỗi, với 5 PASS, 0 FAIL
và 3 INCONCLUSIVE trên tám phiên. Đánh giá nghiệp vụ dùng bài nộp đầu
theo quy trình đã chốt. Có đủ tám bài, không suy ra tám phiên hoàn tất.

### Token và thời gian

Tính tới lần nộp, B dùng nhiều hơn 135.541 tổng token và chậm hơn A
trong cả bốn cặp. Tổng token tăng 9,2% trên mã gốc và 13,0% trên bản
đối chứng. Đầu vào chưa cache cộng đầu ra giảm 3.766 token (2,7%) chung,
giảm 12,0% trên mã gốc và tăng 8,4% trên bản đối chứng. Hai phép tính
khác nhau vì tổng token đã bao gồm đầu vào có cache.

Một lần gọi công cụ mất trung bình 3,95 giây, gồm khởi động và dọn
MongoDB. Từ khi bắt đầu phân công mỗi cặp đến khi nộp, A mất trung bình
69,34 giây và B mất 76,20 giây. Chi phí dựng công cụ, điều phối, dựng
bản sao và chạy lại độc lập nằm ngoài số liệu của Agent.

Chỉ cặp 3 có đủ số liệu trọn phiên ở cả hai bên. A dùng 320.056 và B
355.720 token. Với ba phiên lỗi, trường `tokens` chỉ là bộ đếm cuối
quan sát được. Trường `full_usage_available` là `false`. Không cộng
các số này thành tổng trọn phiên để so sánh chi phí.

[#214](../ygz-runtime-comparison/README.md) dùng mốc trọn phiên trên
Checkout. [#215](../ygz-revenue-runtime/README.md) ghi nhận tổng token
tăng 5,3% ở mốc nộp đầu nhưng giảm 1,8% khi tính trọn phiên. Với #216,
mốc nộp đầu có số liệu đầy đủ và tăng 10,9%. Không gộp ba thí nghiệm.
Hai lần lặp mỗi phiên bản chưa đủ để dự báo hiệu quả trên repo khác.

## Phạm vi áp dụng và bước kiểm tra tiếp theo

Chạy lại từ bản sao sạch tái hiện [1/18 lượt đạt trên mã gốc](pinned-grading.json)
và [18/18 trên bản đối chứng](guarded-grading.json). Mỗi bản dựng có
56 cảnh báo, 0 lỗi. Con số 17 lượt không đạt gồm các lần lặp với cùng
cơ chế. Đây không phải tỷ lệ lỗi sản xuất.

- Dùng phân tích mã để lần theo điều kiện ghi, cách chuyển kết quả và
  chỉ ra lịch thực thi có thể làm mất cập nhật. Dùng bộ chạy khi cần
  kiểm tra lệnh nào thực sự được chấp nhận và số liệu lưu sau cùng.
- Phạm vi dừng ở lệnh trừ tồn. Lần chạy sử dụng MongoDB độc lập, bỏ qua
  cập nhật cache chatbot và không đi qua message broker. Một lệnh báo
  thành công chưa chứng minh một đơn mua hàng được hoàn tất. Để đánh giá
  toàn luồng, cần quan sát phản hồi và cách xử lý thất bại ở consumer.
- Bản đối chứng ghi SKU rồi mới ghi mẫu. Nếu tiến trình dừng giữa hai
  bước, tổng mẫu có thể bị thiếu. Trước khi sử dụng thực tế, thử ngắt
  đúng giữa hai lần ghi và phát lại cùng ID đơn. So sánh cách dùng giao
  dịch MongoDB trên replica set với cơ chế xử lý lặp theo ID và đối soát.
  Kiểm tra cả đơn nhiều mặt hàng và hàng đã giữ cho khuyến mãi khi mở rộng
  phạm vi.
- Với đánh giá Agent tiếp theo, giữ bài nộp tại chỗ và đo riêng bước
  trả lời qua nền tảng. Chỉ so sánh trọn phiên khi có đủ số liệu cả cặp.
  Không dùng kết quả này để bật Runtime Verification mặc định.

## Chạy lại từ gốc Base Harness

[Chương trình kiểm tra](verify.py) xác minh đầu vào đã chốt, chấm lại
từng lịch chạy, đối chiếu lần nộp, cách cộng token và [điểm phiên](scores.json).
Lệnh này chạy hoàn toàn trên các tệp đã lưu. Nó kiểm tra tính nhất quán
của các kết quả và phần chấm của người đọc. Muốn đánh giá lập luận, cần
đọc [các nhận xét](runs.json). Hành vi Agent và chi phí không thể được
tái tạo chỉ từ các tệp trên.

~~~powershell
$d = 'R&D/lauren-software-factory-research/ygz-inventory-runtime'
python -I -B -X utf8 "$d/verify.py"
~~~

Để chạy lại hành vi C#, cần Git có YGZ ở `b144931`, Docker chạy Linux
containers, nguồn NuGet cục bộ và image MongoDB Community 8.0.40 như
[trình chạy](probe.py.txt) chỉ định. Đặt `YGZ_FEED` trỏ đến thư mục gói
đã chuẩn bị. Máy thử dùng Python 3.14.7, SDK .NET 10.0.302 và runtime
10.0.10 cho đích net8.0. Nếu cần tải lại image đã dùng, lệnh là
`docker pull mongo@sha256:409c6c0c62512e19f2b24460e17d5114ed147d555ef4b782d72c902cb816c81c`.

~~~powershell
$out = Join-Path ([IO.Path]::GetTempPath()) ('ygz-stock-' + [guid]::NewGuid())
python -I -B -X utf8 "$d/verify.py" --ygz 'mock-sources/YGZ-Microservices-Multitenancy' --feed "$env:YGZ_FEED" --feed "$HOME/.nuget/packages" --out "$out"
~~~

Lệnh dựng mỗi phiên bản từ 344 tệp đầu vào và 192 gói đã có. Mỗi lần
chạy tạo một container với dữ liệu tạm, mật khẩu ngẫu nhiên và cổng
trên localhost rồi hủy container. Chương trình giữ bản dựng và dữ liệu
trong `$out`. Có thể thay đổi đơn thắng, thứ tự ghi và kết quả chạy tự do
giữa các lần. Bộ kiểm tra đánh giá lại từng lượt theo tiêu chí đã chốt.
