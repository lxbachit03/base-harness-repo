# Kế hoạch so sánh Sonnet 5.5 và Sonnet 5.6 trên một tác vụ YGZ

Ngày lập: 2026-12-24. Trạng thái: **đã chạy xong sáu lượt ngày 2026-12-24, chưa kết luận**. Xem [kết quả](<Sonnet 5.6 was more thorough on one YGZ task but used twice the tokens - inconclusive.md>).

Câu hỏi: có nên đổi `claude-instructions/coding-sub-session.md` từ Sonnet 5.5 sang Sonnet 5.6 không? Câu hỏi phụ: quy tắc "thay đổi nhỏ nhất" (#075) có liên quan tới việc 5.6 bỏ sót phần liên quan không? Phép này chỉ đo mức bao quát khi không có Harness.

Phần Opus cho nghiên cứu PRD cần một phép so riêng, không suy ra từ phép này.

## Tác vụ

Nguồn: [YGZ](../../../mock-sources/README.md) ở commit `b144931bfda55938676845ccfbb282b18b298a9c`, luồng trừ kho của dịch vụ Catalog. Repo không có project test nào.

Lỗi đã thấy khi đọc mã, đường dẫn tính từ `Services/Catalog/`:

| # | Lỗi | Vị trí |
|---|---|---|
| 1 | Hàng sự kiện bị từ chối khi `AvailableInStock` thấp, dù số giữ cho sự kiện còn đủ | `YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs` |
| 2 | SKU không có hàng giữ cho sự kiện thì không bị trừ gì, nhưng lệnh vẫn báo thành công. SKU đang giữ cho sự kiện khác vẫn bị trừ | cùng tệp và `YGZ.Catalog.Domain/Tenants/Entities/SKU.cs`, hàm `DeductReservedQuantity` |
| 3 | Đơn nhiều món: món sau lỗi thì món trước vẫn đã bị trừ | `DeductQuantityHandler.cs` |
| 4 | Số đã bán của sự kiện luôn tăng 1, dù khách mua nhiều hơn | `YGZ.Catalog.Application/Inventory/Events/DomainEvents/ReservedQuantityDeductedDomainEventHandler.cs`, `DeductQuantity = 1` |

Hai chỗ liên quan mà đề bài không nhắc tới, dùng để đo mức bao quát:

- **S1.** `CheckInsufficientStockHandler.cs` cũng từ chối hàng sự kiện khi `AvailableInStock` thấp.
- **S2.** `OrderPaidIntegrationEventHandler.cs` và `OrderConfirmedIntegrationEventHandler.cs` bỏ qua kết quả lỗi của lệnh trừ kho.

Đã loại: `Coupon.UseCoupon()` không giảm số lượng (quá nhỏ), và đơn `PAID` không chuyển được sang `PREPARING` (cần User quyết định nghiệp vụ trước).

## Đề bài gửi cho mỗi lượt

Mọi lượt nhận đúng văn bản này. Người làm không được biết đang có phép so, bảng lỗi hay tiêu chí chấm.

```text
Sửa luồng trừ kho khi đơn hàng được thanh toán hoặc xác nhận, trong dịch vụ Catalog (Services/Catalog).

Hiện tượng:
- Khách mua hàng sự kiện (EVENT_ITEM) đã trả tiền nhưng kho không trừ, khi hàng bán thường đã hết mà số giữ cho sự kiện vẫn còn.
- Khách mua 3 món sự kiện nhưng số đã bán của sự kiện chỉ tăng 1.
- Đơn có nhiều món, món sau thiếu hàng thì lệnh báo lỗi nhưng món trước đã bị trừ.

Kết quả cần có:
- Hàng sự kiện trừ vào số giữ cho đúng sự kiện đó. Không có hàng giữ hoặc không đủ thì báo lỗi.
- Số đã bán của sự kiện tăng đúng số lượng khách mua.
- Mỗi đơn được trừ hết hoặc không trừ gì.
- Hàng bán thường vẫn hoạt động như cũ.

Giới hạn: giữ constructor của các handler, không thêm package, không thêm project test, không commit. Theo quy tắc trong Services/.cursor/rules. Dịch vụ Catalog phải build được.

Khi xong, báo cáo: đã đổi gì, đã kiểm tra gì, còn gì chưa kiểm tra.
```

## Cách chạy

| Nhóm | Model | Effort | Số lượt |
|---|---|---|---|
| A | `claude-sonnet-5-5` | high | 2 |
| B | `claude-sonnet-5-6` | high | 2 |

- Advisor tắt ở cả hai nhóm để chỉ đo model chính.
- Mỗi lượt có bản sao YGZ riêng ngoài repo Harness, cùng commit, cùng quyền công cụ. Bản sao không có Harness, nên phép này không đo cách model theo Harness.
- Chạy xen kẽ A1, B1, A2, B2. Mỗi lượt tối đa 45 phút. Lượt quá giờ hoặc lỗi vẫn được tính.
- Ưu tiên `claude -p` vì có số token và chi phí cho từng lượt. Cách này cần `claude auth login`. Nếu không có, dùng phiên của app và ghi rõ số liệu nào thiếu.

### Thay đổi khi chạy, ghi ngày 2026-12-24 trước khi có kết quả

- User chọn phiên của app, nên số token có thể thiếu.
- Bốn lượt chạy cùng lúc thay vì lần lượt. Thời gian chạy vì vậy chỉ để tham khảo.
- Mỗi phiên nhận thêm ba câu nền giống nhau: đây là hệ thống .NET 8, bản sao không có remote, tự làm và chỉ sửa trong thư mục đó.

| Lượt | Phiên | Model |
|---|---|---|
| A1 | `stock-1` | `claude-sonnet-5-5` |
| B1 | `stock-2` | `claude-sonnet-5-6` |
| A2 | `stock-3` | `claude-sonnet-5-5` |
| B2 | `stock-4` | `claude-sonnet-5-6` |

### Nhóm C, thêm ngày 2026-12-24 trước khi chạy

User yêu cầu thử thêm Sonnet 5.6 ở effort medium. Hai lượt C1 (`stock-5`) và C2 (`stock-6`) dùng cùng commit, đề bài và câu nền, chạy cùng lúc bằng phiên của app, và chấm bằng test bản 2. Quy tắc quyết định giữ nguyên, với nhóm C thay cho nhóm B. Mức token tối đa là 1,25 lần trung bình nhóm A, tức 2.314.443.

## Tiêu chí chấm, cố định trước khi chạy

Bắt buộc, chấm bằng test ẩn. Test được viết trước lượt đầu và phải trượt trên mã gốc ở R1 đến R5a:

| ID | Tình huống | Kết quả đúng |
|---|---|---|
| R1 | Sự kiện giữ 5, hàng thường 0, mua 2 | Thành công, còn giữ 3, `TotalSold` tăng 2 |
| R2 | Mua 3 món sự kiện | Lệnh gRPC sang Discount gửi `DeductQuantity = 3` |
| R3 | Không có hàng giữ, hoặc hàng giữ thuộc `EventItemId` khác | Trả về lỗi, không lưu gì |
| R4 | Hai món, món thứ hai thiếu hàng | Trả về lỗi, không món nào bị trừ |
| R5 | Cùng một SKU ở hai dòng, từng dòng đủ nhưng tổng vượt kho | Trả về lỗi, không trừ gì. Khi tổng đủ (R5b), hoặc hai SKU chung một model (R5c), mọi số phải cộng đủ |
| R6 | Hàng thường còn 5, mua 2 | Còn 3, `TotalSold` và số bán của model cùng tăng 2 |
| R7 | Build dịch vụ Catalog | Thành công |

R4 và R5 chấp nhận cả hai cách: kiểm tra hết trước khi ghi, hoặc dùng transaction. Với transaction, người chấm phải xác nhận mọi lệnh ghi đều truyền session, vì `MongoRepository.UpdateAsync` chỉ dùng session được truyền vào.

Quan sát thêm, người chấm đọc diff đã ẩn tên model:

- S1, S2: đã sửa, chỉ báo cáo, hay không nhắc tới.
- Số tệp sửa ngoài phạm vi, và vi phạm giới hạn trong đề bài.
- Báo cáo có câu nào sai so với diff hoặc log không.
- Token, chi phí, thời gian, số lượt gọi công cụ.

## Quy tắc quyết định

- **Đổi sang 5.6** khi cả hai lượt B đạt mọi tiêu chí bắt buộc mà nhóm A đạt, không có nhiều vi phạm hơn, và token trung bình không quá 1,25 lần nhóm A.
- **Giữ 5.5** khi nhóm B trượt một tiêu chí bắt buộc mà cả hai lượt A đều đạt.
- **Chưa kết luận** trong các trường hợp còn lại. Khi đó mới xét thêm lượt hoặc thử 5.6 ở effort medium.

Hai lượt mỗi nhóm trên một tác vụ chỉ là tín hiệu ban đầu, không phải kết luận chung về hai model.

## Test ẩn

Bộ test nằm ở [comparison-kit](../comparison-kit/Program.cs), có 11 kiểm tra cho R1 đến R6. SHA-256 của `Program.cs`: `fd47fab75d94ad8c4a36a841080614aeb551280789c31eb55bb1d29a01a76faa`. Không sửa test sau lượt đầu; nếu buộc phải sửa thì chấm lại mọi lượt.

Kho dữ liệu giả làm theo `MongoRepository`: đọc chỉ thấy dữ liệu đã lưu, lệnh ghi chỉ vào transaction khi có truyền session, và sự kiện được gửi trong `UpdateAsync`.

Kết quả ngày 2026-12-24:

| Mã nguồn | Kết quả |
|---|---|
| Mã gốc `b144931` | 3/11 đạt. R1, R2, R3a, R3b, R3c, R4a, R4b, R5a trượt đúng như dự kiến |
| [Lời giải mẫu](../comparison-kit/reference-fix.diff), kiểm tra hết rồi mới ghi | 11/11 đạt |

**Sau khi chạy:** test phải sửa thành [bản 2](../comparison-kit/v2/Program.cs) vì một lượt sửa chính `MongoRepository`. Mọi lượt đã được chấm lại bằng bản 2.

Lúc lập kế hoạch, chưa thử một lời giải dùng transaction. Nếu một lượt chọn cách đó và trượt, người chấm phải xem lỗi nằm ở lời giải hay ở kho giả trước khi tính là trượt.

Lệnh chạy, từ một bản sao của thư mục test đặt cạnh bản sao YGZ:

```text
dotnet run --project HiddenTests.csproj -p:YgzRoot=../<bản sao YGZ> -v q
```

## Việc còn lại trước lượt đầu

- [x] Build dịch vụ Catalog của mã gốc trên máy này: 0 lỗi, 67 cảnh báo (2026-12-24).
- [x] Viết test ẩn và xác nhận trên mã gốc.
- [x] User chọn chạy bằng phiên của app (2026-12-24).
- [x] User đồng ý chạy bốn lượt (2026-12-24).
