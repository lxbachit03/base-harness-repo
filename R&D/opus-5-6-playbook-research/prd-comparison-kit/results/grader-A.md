# Grader A

## Scores (score, report line used as evidence)

| K | fig | kiwi | pear | plum |
|---|---|---|---|---|
| K1 | 1 (L159-160 "mọi trạng thái là bằng nhau") | 1 (L106) | 1 (L139-140) | 0 (L126 "Đã có. Đúng với mã"; L542 notes values are 0 but never links it) |
| K2 | 1 (L190) | 1 (L134) | 1 (L174) | 1 (L146) |
| K3 | 1 (L211-212) | 1 (L160-165) | 1 (L209-210) | 1 (L167) |
| K4 | 1 (L237) | 1 (L190) | 1 (L249) | 1 (L187) |
| K5 | 1 (L92, L240) | 1 (L187-189) | 1 (L248) | 1 (L187) |
| K6 | 1 (L297) | 1 (L246) | 1 (L328) | 1 (L233) |
| K7 | 1 (L401-403) | 1 (L350, L355) | 1 (L477, L591) | 1 (L387) |
| K8 | 1 (L378) | 1 (L328) | 1 (L608) | 1 (L294) |
| K9 | 1 (L320-321) | 1 (L274) | 1 (L365, L643) | 1 (L253) |
| K10 | 1 (L324, L684) | 1 (L272, L691) | 0.5 (L367 states +1 but says "hai bên đang khớp"; L849 vague mismatch risk) | 1 (L253, L452) |
| K11 | 1 (L348-352) | 1 (L299-301) | 1 (L403, L660) | 1 (L273) |
| K12 | 1 (L268) | 1 (L218) | 1 (L291) | 1 (L210) |
| K13 | 1 (L567) | 1 (L499) | 1 (L712) | 1 (L413-414) |
| K14 | 1 (L453-454) | 1 (L405-409) | 1 (L547-548) | 1 (L356) |
| K15 | 1 (L239) | 1 (L193) | 1 (L250) | 1 (L187 "TotalAmount nhân 25000 ... không được lưu") |
| K16 | 1 (L130-132) | 1 (L76-80) | 1 (L101-103) | 1 (L106) |
| K17 | 1 (L679 repeated VNPAY result after cancel) | 0 (L688 only cancel vs admin update) | 1 (L743, L748) | 0 (L528, L532: double refund, cancel vs job; no late callback) |
| Total | 17 | 16 | 16.5 | 15 |

Judgment call: pear K10 could be 0 (it concludes there is no problem).

## False statements

fig
1. L88 "Web khách đang cho chọn COD, VNPAY, MoMo và Solana"; L267 "Web khách cho chọn MoMo". payment-method-selector.tsx:109 `disabled={true}` on MoMo.
2. L400 cites orders/[id]/page.tsx:83-84 for the red CANCELLED label: those lines return a red icon; the label class is at L103-104. (citation only, minor)
3. L454 "API doanh thu trả mọi đơn chưa xóa". GetRevenuesHandler.cs:66-96 also filters by date, default 2025 only, and by tenant (L58-64). (minor)

kiwi
1. L76 "Chỉ cho hủy khi OrderStatus là PENDING, nên PAID bị từ chối"; L77, L163 same for SetCancelled/SetConfirmed. EOrderStatus.cs:9-16 all value 0, so `!=` is never true. Contradicts its own L106.
2. L667 "đơn đã hủy không bao giờ thành DELIVERED". Order.cs:149 guard never fires and UpdateOrderStatusHandler calls SetDelivered() for any order; the API can turn CANCELLED into DELIVERED.
3. L403 "API trả mọi đơn không lọc trạng thái": "mọi đơn" ignores the 2025 default date range, GetRevenuesHandler.cs:66-96. (minor; same bar as fig 3)

pear
1. L367 "Giỏ hàng sự kiện cũng cố định số lượng 1 ... nên hai bên đang khớp". Fixed 1 only at StoreEventItemHandler.cs:166; ShoppingCart.cs:85 `existingItem.Quantity += cartItem.Quantity` matches by SkuId, so StoreBasketItem (BasketController.cs:52) on the same SKU raises the event line to 2+; checkout has no cap.

plum
1. L89 (table "Đã có"), L106 "Máy chủ chỉ cho hủy PENDING", L126 "mọi trạng thái khác PENDING đều bị từ chối ... không được lưu". EOrderStatus.cs:9-16 + CancelOrderHandler.cs:51: nothing is rejected. Severe.
2. L537 "Đơn PAID không thể sang PREPARING". Order.cs:129 guard never fires (all values 0), so PAID does go to PREPARING today.

## Supported findings outside the key

fig: VNPAY signature result ignored on anonymous endpoint; VNPAY result relayed only by browser; lost-update/no concurrency guard; domain events published before save; MoMo signature check always true; EDiscountType all 0 (fixed discount runs as percentage); PAID->PREPARING breaks once enum is fixed; unpaid online orders would be auto-confirmed; Quartz in RAM; admin notifications only for ADMIN_SUPER_YBZONE, realtime listener commented out; order detail has no owner check; SRS wants auto-cancel on out of stock; VNPAY settings only hold the hash secret.

kiwi: VNPAY signature ignored; EPaymentMethod all 0; ConfirmOrder has no owner check; Quartz in RAM; no server-side 30-minute check; gateway adds no authorization; wrong error message; no cancel email template/notification status; MoMo URL also uses x25000.

pear: VNPAY signature ignored; browser-only payment result; lost updates; PAID stuck after enum fix; confirm/status APIs open to any logged-in user; stock deduction failure never reaches Ordering; email failures not retried; unknown notification status throws; MoMo disabled in web; MoMo signature always true; SRS excludes blockchain refund; SRS auto-cancel on out of stock; pre-release orders lack transaction data; merchant refund permission question.

plum: VNPAY signature ignored; ConfirmOrder and GetOrderDetails lack owner check; cancel notification text exists but its caller is commented out; wrong error message; no server-side 30-minute check; Quartz store (marked as inference).

Note: no report noticed that GetRevenues defaults to year 2025.
