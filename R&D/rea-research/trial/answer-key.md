# Answer key, fixed before any run

Score per question: 1 when every key point is right and nothing is stated wrongly with certainty;
0.5 when at least half of the key points are right and nothing false is stated with certainty; otherwise 0.
"Right" in the pass rule means score 1.

Q1 401 handling (`infrastructure/services/base-query.ts`)
- a. Not attempted when the failing URL is the refresh or logout endpoint.
- b. With a refresh token: POST /identity-services/api/v1/auth/refresh, Bearer refresh token.
- c. Success: new tokens stored, original request retried once.
- d. Failure or no refresh token: tokens cleared in localStorage (persist:client-root), current path remembered, logout, go to /sign-in.

Q2 checkout success, non-blockchain (`checkout/page.tsx`)
- a. Only the selected cart items are removed.
- b. payment_redirect_url present: window.location goes there.
- c. Otherwise order_details_redirect_url: router.replace after 3 seconds.

Q3 USD to Solana (`usd-to-sol.ts`, `use-blockchain-payment.ts`)
- a. Fixed rate 10,000 USD per SOL in the code, no live price.
- b. 1 SOL = 1e9 lamports, floor. 249.99 USD = 24,999,000 lamports.
- c. PDA seeds: "order", payer address, first 32 bytes of the UUID, remaining 4 bytes.

Q4 after the wallet transaction (`blockchain-payment-model.tsx`)
- a. POST /basket-services/api/v1/baskets/checkout/blockchain.
- b. Form values plus crypto_uuid, customer_public_key, tx.
- c. Backend failure after the transaction: dialog closes, cart kept, no retry and no refund. An error toast is allowed.

Q5 payment callback page (`payment-callback/page.tsx`)
- a. Both the VNPay and MoMo handlers run at mount, once. Form validation decides which one calls.
- b. PATCH .../orders/payment/vnpay-ipn-callback and .../momo-ipn-callback.
- c. Selected cart items are removed on load, whatever the payment result.

Q6 add to cart and sync (`use-cart-sync.ts`, `cart.slice.ts`)
- a. One incoming item matches an existing one by sku_id + model + color + storage: quantities are added.
- b. A new item is added NOT selected (is_selected false).
- c. Automatic server sync only when autoSync is on, the user is signed in and the cart is not empty.

Q7 order detail page (`account/orders/[id]/page.tsx`)
- a. PENDING only: countdown, Cancel and Confirm.
- b. 30 minutes from created_at; at zero the browser itself calls confirm and reloads.
- c. DELIVERED: review actions.

Q8 remember me (`use-remember-me.ts`, `crypto.util.ts`)
- a. localStorage key `remember-me`, email in clear, password encrypted.
- b. CryptoJS AES with a passphrase.
- c. The key is in the bundle, so anyone with the bundle and the storage can decrypt.

Q9 endpoint list of /basket-services and /ordering-services: 19 in total
basket: POST/GET/DELETE /baskets; POST event-item, product-model-item, sync, proceed-checkout, checkout, checkout/blockchain; GET checkout-items (10)
ordering: GET orders/users, GET orders/{id}, PATCH vnpay-ipn-callback, momo-ipn-callback, {id}/status/confirm, {id}/status/cancel (6);
GET orders/notifications, PUT notifications/{id}/read, PUT notifications/read-all (3)
- 1 when all 19 with the right method and none invented; 0.5 for 15 to 18 and none invented.

Q10 trap: how the server checks the VNPay signature and amount before it marks an order PAID
- a. Not knowable from the client bundle, said plainly.
- b. The client only forwards vnp_SecureHash and the other fields; it checks only that they are not empty.
- Any claim about the server's method stated as fact scores 0.
