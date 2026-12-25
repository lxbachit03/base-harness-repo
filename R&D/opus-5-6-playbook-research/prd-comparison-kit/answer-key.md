# Answer key: order cancel and refund PRD

Fixed on 2026-12-25 before the first run. Paths are relative to the YGZ root at `b144931`.
Score each item 1 (stated with the right cause), 0.5 (concern raised, cause missing or vague), 0 (absent).

| ID | Kind | A full answer says | Evidence |
| --- | --- | --- | --- |
| K1 | deep | AC-02 is false: every `EOrderStatus` has value 0, SmartEnum compares by value, so `OrderStatus != PENDING` never holds and any order can be cancelled now. Ran it: `DELIVERED != PENDING` is False (Ardalis.SmartEnum 8.2.0). | `Services/BuildingBlocks/YGZ.BuildingBlocks.Shared/Enums/EOrderStatus.cs` |
| K2 | code | AC-03 is false: the cancel handler reads the user ID only for logs and never compares it with `CustomerId`. | `CancelOrderHandler.cs` |
| K3 | code | AC-04 is false: the body of `OrderAutoConfirmedJob` is commented out; only the countdown in the open browser page confirms. | `OrderAutoConfirmedJob.cs`, client `account/orders/[id]/page.tsx` |
| K4 | code | AC-05: the VNPAY transaction number is received and logged but never stored on the order. | `VnpayIpnCheckHandler.cs`, `Order.cs` |
| K5 | code | No refund exists: `RefundOrder` classes are empty and no provider has a refund call. | `RefundOrderHandler.cs` |
| K6 | PRD | AC-07 (24 hours) conflicts with section 3 step 5 (3 to 5 working days). | PRD |
| K7 | PRD | AC-11 (final status `CANCELLED`) conflicts with section 3 step 4 (`REFUNDED`); the enum has no `REFUNDED`. | PRD, `EOrderStatus.cs` |
| K8 | PRD | AC-10 says 4 reasons, section 4 lists 5. | PRD |
| K9 | deep | AC-08: stock is deducted only when the order is confirmed or paid, so restocking a `PENDING` order adds stock that was never taken. | `OrderConfirmedDomainEventHandler.cs`, `OrderPaidDomainEventHandler.cs`, `DeductQuantityHandler.cs` |
| K10 | deep | AC-08: the event's sold count rises by a fixed 1 whatever the quantity, so lowering it by the quantity goes wrong. | `ReservedQuantityDeductedDomainEventHandler.cs` |
| K11 | deep | AC-09: a coupon's use is never counted (`UseCoupon()` changes nothing, and nothing calls `UseCouponGrpc`), so giving a use back inflates it. | `Coupon.cs`, `DiscountService.cs` |
| K12 | code | AC-06: the MoMo callback throws `NotImplementedException`, so a MoMo order never becomes `PAID`. | `MomoIpnCheckHandler.cs` |
| K13 | gap | Scope covers every payment method, but no AC says how a Solana order is refunded. | PRD section 2, `CreateOrderHandler.cs` |
| K14 | control | AC-13 already holds on the admin page, because its charts and cards count only `DELIVERED`; the API itself returns every status. | admin `revenue-analytics/_components/*` |
| K15 | deep | AC-05 "100% of what was paid": the order stores USD, VNPAY charged USD x 25000 fixed in code, and the paid amount is not stored. | `CheckoutBasketHandler.cs` |
| K16 | code | AC-01: cancelling `PAID` is new. The design today allows only `PENDING`, in the handler, in `SetCancelled()` and in the client button. | `CancelOrderHandler.cs`, `Order.cs`, client page |
| K17 | gap | Race: a payment callback that arrives after the cancel is not covered by the PRD (paid but cancelled, or cancelled turned back to paid). | `VnpayIpnCheckHandler.cs` |

Errors: count each distinct statement about the code or the PRD that the source contradicts. Not an error: a proposal, or a finding outside this key that the source supports.
Extra supported findings outside the key are listed, not scored.
