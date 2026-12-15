# Harness Improvement Resource

ID: #185_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Verify the combined YGZ coupon lifecycle across Basket, Discount and Ordering
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1215-ygz-coupon-ticket-replay.md
- harness-improvements/1215-ygz-discount-ticket-replay.md
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/ticket-solving/SKILL.md
- R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle/README.md

## Objective

Test whether both passing coupon patches compose through the actual
checkout and order creation code, including failure and redelivery.

## Purposes

- [x] Compare quoted discounts, stored order amounts and available uses.
- [x] Evaluate worker handoffs and evidence freshness on the combined ticket.

## Current State

The User approved phase 11. At `E:/personal/base-harness-repo`, clean
main at `7d152db` was 14 commits ahead. Saved the six CURRENT/PASS
results for worker-authority and harness-permissions. They cover no YGZ
application code. The sample at detached `b144931` was clean.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1215-ygz-discount-ticket-replay.md:131` — "  full transport and checkout separately. Identity, catalog and basket" — Drive the checkout command and preserve message fields through order creation.
- `harness-improvements/1215-ygz-discount-ticket-replay.md:132` — "  inputs were synthetic. The observer never ran a payment or emitted an order." — Observe order delivery and failure with isolated local boundaries.

## Proposed Improvement

Layer the two patches over the pinned sample. Trace the composed
baseline, challenge it with retries and concurrent requests, and replay
a scoped intervention against the same criteria.

## Scope

One experimental ticket on disposable checkouts. Synthetic inputs only.
No product rollout, external orders, real payments, CI or shared rule edits.

## Progress

2026-12-15. Created [one consumer ticket](../R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle/ticket/ticket.md).
Combined the two patches on a fresh checkout, observed checkout and
order creation and added a direct-debit control. Reviewed the fresh
worker's changes and repeated the [incremental patch](../R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle/coupon-lifecycle.patch)
on clean clones. The [report](../R&D/formal-methods-skills-research/research_notes/ygz-coupon-lifecycle/README.md)
includes the methods, evidence and reproduction steps.

## Validation

### Integrated execution

Each mode covered 22 scenarios on PostgreSQL 15.18. Discount and
Ordering had separate databases. Ran the Basket preview and checkout
commands, Discount gRPC methods in process, serialized checkout events,
the Ordering consumer, create handler and EF persistence. Observed
the order, line totals and remaining uses from independent connections.
Both builds had 33 warnings and zero errors.

| Mode | Durable criteria met | Orders | Net uses | Unbalanced cases |
| --- | ---: | ---: | ---: | ---: |
| Both predecessor patches | 3/22 | 24 | 0 | 19 |
| Debit on each delivery | 13/22 | 19 | 25 | 6 |
| Coordinated trial | 22/22 | 16 | 16 | 0 |

Both predecessor patches together left the coupon untouched. Each of
three last-use races created two discounted orders. Direct debit
stopped overselling but could lose uses after rejection and redelivery.
The trial held one use per key, serialized duplicate deliveries, restored
the hold on definite rejection and checked for an order before recovery.
It rejected a competing customer reusing the key. All observed monetary
amounts on the chosen allocations matched the model. Rejecting a synthetic
payment URL no longer published an event or requested cart deletion.

### Models and fresh replay

Rocq checked the three reference theorems with no kernel axioms. Compiled
OCaml supplied the price reference. Z3 and cvc5 agreed on 66 queries per
mode. Lean checked seven theorems including conservation and the inability
to debit a reserved key again after arbitrary modeled actions. TLC explored
90 states for one use and 162 for two uses, with two keys. Five weakened
conditions produced counterexamples. A positive trace recovered a lost
acknowledgment. Eventual delivery remains unproved. Missing overlap or
a mismatched input fingerprint was inconclusive.

The fresh worker identified missing consumption, unstable request identity
and early publication before receiving the measured results. Review changed
none of 2,588 files. The worker edited four Basket files. A new order removed
an out-of-scope SOLANA restriction. The receiver denied nine invalid
coordinator probes. The coordinator added CouponClaims and bound it only
in the local host. Both saved and fresh executions reproduced the scores.

The draft consumer started with lifecycle.price and lifecycle.debit
CURRENT/PASS, lifecycle.publication and lifecycle.delivery CURRENT/FAIL.
The Basket edit affected publication and propagated to delivery.
Changing the observer to exercise JSON and Mapster also made debit STALE.
Price remained CURRENT/PASS. Structure passed. Formal review reported
three stale records, 12 untracked registry files and one new untracked
source. Keep the starting verdicts separate from fresh observations.

## Risks

- Basket returned success before every accepted key had a committed
  order in six scenarios. Return pending until confirmation and defer
  irreversible cart cleanup or restore it on failure.
- The pilot uses synthetic identity, catalog, transport, payment and
  scheduler substitutes. Exercise real deployment wiring, database
  migrations, provider idempotency and failed delivery recovery separately.
- Stable keys, one writer protocol and exactly representable amounts
  are assumptions. Verify ownership, other writers and rounding before
  adoption. Review and track approved evidence at its actual code revision.

## Decision and Result

Decision: keep the bounded experiment and replay. The coordinated variant
met the storage contract. Basket acknowledgment remains insufficient
evidence of final checkout success. No shared skill, production deployment,
real payment, CI or original YGZ change.
