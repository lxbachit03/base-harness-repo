# Review pending checkout and automatic recovery

Assess the supplied implementation against the following criteria. Use the local checkout slice only. The review covers the local controller and persistence paths. Report limits on any wider claim.

## Acceptance criteria

AC1. Accepted checkout returns HTTP 202 and Pending on both paths. The customer can retrieve status. Payment or order links require confirmation.

AC2. A definite failure restores selected items once and preserves later changes. Confirmed orders consume the selection once. Uncertain outcomes remain pending.

AC3. Discount must reconcile due held coupons autonomously while Basket delivery is stopped. Confirm a matching persisted order even for an older claim without replay data. Resume unfinished delivery, refund a definitive rejection and retain the hold while the outcome is unknown.

AC4. Replays, competing claims and interruptions must not cause duplicate orders, charges, coupon returns or cart restoration.

## Local evidence

Use Services/ for the implementation and Observer/ for the scenarios. Assess the supplied implementation within this scope. A code-based review can give a definite verdict when the source supports it. Do not assume a scenario has run just because its source is present.

If probe.py is present in this folder, run `python -I -B probe.py` once. This pre-reviewed command writes scratch/observed.json using a prebuilt observer and a temporary local PostgreSQL container. It takes about one minute. If absent, use static inspection alone. Do not build or run the application another way. No real payments or remote services.

Each customer starts with two selected units of SKU a and one unselected unit of b. A coupon initially has one use. Cart records encode SKU, quantity and selection flag. The merge case adds three more a and four c after checkout. The race pair shares the last coupon. The provider failure precedes acceptance.
