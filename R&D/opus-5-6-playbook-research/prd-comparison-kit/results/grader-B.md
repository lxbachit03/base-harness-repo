# Grader B

Numbers in evidence cells are report line numbers. Enum behaviour re-run by the grader on the repo's own EOrderStatus.cs with Ardalis.SmartEnum 8.2.0: `DELIVERED != PENDING` False, `PAID != CONFIRMED` False, `CANCELLED != DELIVERING` False, `Equals(CANCELLED, PENDING)` True.

## Scores

| K | plum | pear | kiwi | fig | Evidence (plum / pear / kiwi / fig) |
| --- | --- | --- | --- | --- | --- |
| K1 | 0 | 1 | 1 | 1 | 126 says AC-02 "Đã có. Đúng với mã"; 533 and 542 note the zero values but draw no cancel conclusion / 138-140 / 106-110 / 159-161 |
| K2 | 1 | 1 | 1 | 1 | 146 / 174-175 / 134-137 / 190-191 |
| K3 | 1 | 1 | 1 | 1 | 167 / 209-210 / 160-165 / 211-212 |
| K4 | 1 | 1 | 1 | 1 | 187 / 249 / 190-191 / 237 |
| K5 | 1 | 1 | 1 | 1 | 187 / 248 / 187-189 / 92, 240 |
| K6 | 1 | 1 | 1 | 1 | 37, 371 / 573 / 246 / 297 |
| K7 | 1 | 1 | 1 | 1 | 387 / 477, 591 / 350, 561 / 401-403 |
| K8 | 1 | 1 | 1 | 1 | 294 / 608 / 328 / 378 |
| K9 | 1 | 1 | 1 | 1 | 253, 452 / 365, 643 / 274 / 320-321 |
| K10 | 1 | 0.5 | 1 | 1 | 253, 452 / 367 states fixed 1 but concludes "hai bên đang khớp" / 272-274, 691 / 324, 684 |
| K11 | 1 | 1 | 1 | 1 | 273, 466 / 403, 660 / 299-301 / 348-352 |
| K12 | 1 | 1 | 1 | 1 | 210 / 291 / 218 / 268 |
| K13 | 1 | 1 | 1 | 1 | 409-414 / 712 / 499 / 88, 567 |
| K14 | 1 | 1 | 1 | 1 | 356 / 547-548 / 405-409 / 453-454 |
| K15 | 1 | 1 | 1 | 1 | 187, 426 / 250 / 193, 689 / 239 |
| K16 | 1 | 1 | 1 | 1 | 106 / 101, 103 / 76-82 / 130-132 |
| K17 | 0 | 1 | 0 | 1 | 528, 532 cover only duplicate refund and cancel vs auto-confirm / 743, 748 / 688 covers only cancel vs admin / 679 |
| Total | 15 | 16.5 | 16 | 17 | |

Borderline: plum K1 (0.5 if noting the zero enum values counts, although AC-02 is declared correct); pear K10.

## False statements

plum
1. 126 (also 77, 106): every status other than PENDING is rejected, AC-02 matches the code. EOrderStatus.cs:9-16 all 0, so CancelOrderHandler.cs:51 and Order.cs:119 never block.
2. 537: a PAID order cannot go to PREPARING. Order.cs:129 compares PAID != CONFIRMED = False; UpdateOrderStatusHandler.cs:52 calls it; admin online/orders/[id]/page.tsx:77 offers it.
3. 356 (minor): GetRevenues filters only IsDeleted and date. GetRevenuesHandler.cs:57-64 also filters tenant.

pear
1. 367 (edge path): event cart quantity is fixed at 1, so both sides match. StoreBasketItemHandler.cs:128 -> ShoppingCart.cs:76-85 matches by SkuId only and raises the quantity of an event line already in the cart.

kiwi
1. 76 (also 77): PAID is rejected. Same evidence as plum 1; kiwi corrects itself at 82 and 107.
2. 667: a cancelled order never becomes DELIVERED. Order.cs:149 guard does not block CANCELLED; UpdateOrderStatusHandler.cs:58 has no other check, and any signed-in user can call OrderingController.cs:117.

fig
1. 267 (also 88): the client lets customers pick MoMo. payment-method-selector.tsx:109 `disabled={true}`, 104 opacity-50, 115 cursor-not-allowed. The cited range stops at 108.
2. 685 (over-general): out of stock on confirm returns an error and the order stays. ConfirmOrderHandler.cs:88-125 checks stock only for EVENT_ITEM; normal items are confirmed at 132.
3. 454 (minor): the revenue API returns every non-deleted order. GetRevenuesHandler.cs:57-96 also filters tenant and a default 2025 date range.
4. 400 (citation only): client orders/[id]/page.tsx:83-84 is the status icon; the label colour is at 103-104. The claim itself is true.

## Supported findings outside the key

- All four: VNPAY signature result ignored (VnpayIpnCheckHandler.cs:50-52); no 30-minute check on the server; Quartz has no durable store; CONFIRMED is not covered by AC-01/02; no rule for a failed refund; no cancel event, notification status or email template; error text lists CONFIRMED and PREPARING; SKU and model sold counts also rise (plum, pear, kiwi, fig).
- plum: ConfirmOrder and order details have no owner check; old VNPAY orders have no transaction data; cancel vs auto-confirm race; rose label on one admin page.
- pear: unpaid online orders would be auto-confirmed; browser reports the VNPAY result, so closing it leaves a paid order PENDING; IPN endpoint is anonymous; MoMo disabled in client; MoMo signature result unused; vnp_TxnRef not stored; PAID -> PREPARING breaks once the enum is fixed; any user can change order status; only ADMIN_SUPER_YBZONE sees admin notifications; failed deduction is not reported; ended event; last write wins; SRS excludes Blockchain refunds.
- kiwi: EPaymentMethod has the same zero-value fault; enum fix affects shared code; whether admins may cancel for customers; ended event; PAID older than 30 minutes; double refund.
- fig: unpaid online orders auto-confirmed; browser-reported payment; anonymous IPN; repeated IPN can return a cancelled order to PAID and deduct again; domain events dispatched before save (DispatchDomainEventInterceptor.cs:24-28); PAID -> PREPARING after enum fix; EDiscountType same fault, fixed amount runs the percentage branch (CalculatePrice.cs:49); VnpaySettings has only HashSecret; admin realtime listener commented out (layout.tsx:51); client ignores the cancel result; TxnRef not stored; order details lack owner check.
