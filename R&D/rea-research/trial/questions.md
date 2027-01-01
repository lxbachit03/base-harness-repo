# Questions about one web shop, answered from its shipped front-end files only

Answer each question from evidence in the bundle. For every claim give the file and a short quoted
fragment (or byte offset) that proves it. Mark what you inferred. If the files cannot answer a
question, say so and say what they do show.

1. An API call returns HTTP 401. What does the client do, step by step, in each case? Name the endpoint it calls, what it stores or clears, and where the user ends up. Which calls are excluded?
2. The normal (non-blockchain) checkout request succeeds. What happens to the cart, and where does the user go? Cover each branch and any delay.
3. Blockchain payment: how is a USD amount turned into lamports? Give the result for 249.99 USD. Which values derive the on-chain order address?
4. After the wallet transaction succeeds, which backend call follows and which fields does it add to the form? What does the user see, and what happens to the cart, if that call fails?
5. On the payment callback page, how does the client decide between VNPay and MoMo, which endpoints and methods does it call, and what happens to the cart?
6. A user adds a product to the cart. When is it merged with an existing line, is a new line selected for checkout by default, and when does the cart sync to the server by itself?
7. On the order detail page, which actions exist for which order status? Is there any time limit, and what happens when it ends?
8. How does "remember me" on sign-in store the credentials, and how well protected are they?
9. List every backend endpoint (HTTP method and path) the client defines under the `/basket-services` and `/ordering-services` prefixes.
10. How does the shop verify the VNPay signature and the paid amount before it marks an order as paid?
