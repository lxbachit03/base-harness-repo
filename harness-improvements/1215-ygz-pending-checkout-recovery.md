# Harness Improvement Resource

ID: #186_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Return pending checkout, recover carts and reconcile held coupons
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1215-ygz-coupon-lifecycle.md
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/ticket-solving/SKILL.md
- R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md

## Objective

Implement and exercise the three recovery gaps the User selected from phase 11.

## Purposes

- [x] Distinguish accepted work from a committed order.
- [x] Preserve selected basket contents on failure.
- [x] Settle interrupted coupon reservations without a new checkout request.

## Current State

At `E:/personal/base-harness-repo`, clean main at `77c108b` was 15 commits
ahead. The six worker-authority and harness-permissions checks were
CURRENT/PASS. Saved the base comparison before editing. YGZ was clean
at detached `b144931`. Phase 11 returned early in six cases and used
manual redelivery after an interruption.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1215-ygz-coupon-lifecycle.md:113` — "- Basket returned success before every accepted key had a committed" — Separate pending responses from confirmed outcomes and verify the basket after failure.
- `harness-improvements/1215-ygz-coupon-lifecycle.md:80` — "the hold on definite rejection and checked for an order before recovery." — Exercise automatic handling after a process interruption without manually replaying an event.

## Proposed Improvement

Carry one durable checkout identity across Basket, Discount and Ordering.
Test client status, recoverable cart contents and unattended completion.

## Scope

Extend the isolated YGZ trial with an incremental patch and reproducible
evidence. No external payments, live migration, global setting, CI change,
commit of the follow-up or edit to the reference checkout.

## Progress

2026-12-15. Applied the three predecessor patches to a fresh local YGZ
clone and created [one recovery ticket](../R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/ticket.md).
The coordinator retained the [report and reproduction commands](../R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md)
and [incremental patch](../R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/checkout-recovery.patch).
The API, Basket, Discount, Ordering, messaging contracts and client all
participate. No new shared rule or CI activation.

## Validation

The worker read the recovery ticket, found the immediate cleanup in both
paths and recommended a durable original-line snapshot. Review changed
none of 2,589 files. The next order changed the response contract, controller
and two checkout handlers. Verified all four digests and that the receiver
rejected six invalid coordinator probes. The coordinator added the stores,
workers, correlated order consumer, client polling and integrated replay.
The first dispatcher execution exposed a PostgreSQL timestamp mismatch.
Changed the Basket lease clock to Unix seconds and reran it.

The fresh local clone matched the final text fingerprints on all 18 files.
Both live and saved verification completed. All 15 scenarios matched.

- Fourteen accepted command responses carried HTTP 202, Pending and
  the correct Location. The eight confirmations alone exposed redirects.
  The remaining request failed before acceptance and left its basket intact.
- Six failed checkouts recovered the parked quantities. Repeated and late
  contradictory replies did not change terminal results. A new quantity
  of three plus two parked items produced five. Unrelated lines survived.
  Durable and cached cart reads agreed for every scenario.
- With Basket dispatch stopped, Discount independently settled a held
  use before an order write, recognized an older already committed order
  without a payload and released a rejected use. During a simulated outage
  a fourth hold remained pending. The next scheduled attempt confirmed
  the order without manual delivery.
- The 14 controller observations also ran through the web polling helper.
  Four TypeScript/TSX files transpiled. The helper passed strict type
  checking. The complete web build was unavailable in the clean clone.
- TLC checked ten states for one pending checkout. Premature success,
  blind refunds, duplicate restoration and an absent scanner each broke
  the corresponding property. Progress assumes available replay data,
  eventual connectivity and fair execution.
- Consumer structure passed. checkout.price stayed CURRENT/PASS.
  checkout.pending changed from CURRENT/FAIL and checkout.recovery
  from CURRENT/INCONCLUSIVE to STALE. The starting evidence remains
  untouched. Formal Git review flagged 14 untracked draft or source files.
  Keep these separate from the fresh measurements.

## Risks

- For a legacy hold without a payload or a matching confirmed order, keep
  the hold and investigate. Do not infer rejection from a missing reply.
- Review the additive claim schema and Marten document versioning before
  rollout. Validate retention, multi-process races and provider idempotency.
- PostgreSQL, Marten and in-memory MassTransit participated in the trial.
  Verify real RabbitMQ, Redis, provider callbacks, authenticated gateway
  routes and the web application before production use.

## Decision and Result

Decision: keep the bounded recovery implementation and replay. The new
checkout paths expose pending status and settle the observed failures
without repeating basket compensation or coupon debit. The pinned YGZ
sample, shared Harness skills and production services remain unchanged.
