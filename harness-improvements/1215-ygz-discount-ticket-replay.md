# Harness Improvement Resource

ID: #184_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Verify YGZ coupon discount across service boundaries and worker handoffs
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1214-ygz-coupon-formal-verification.md
- harness-improvements/1215-ygz-coupon-ticket-replay.md
- .agents/skills/ticket-solving/SKILL.md
- .agents/skills/formal-verification/SKILL.md
- docs-harness/tickets/README.md
- R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket/README.md

## Objective

Exercise one Coupon Discount ticket from the source contract through
worker handoff, formal comparison and the Harness acceptance decision.

## Purposes

- [x] Detect a partial repair that changes fixed coupons or loses their type.
- [x] Check whether evidence follows the right files and worker delivery across services.

## Current State

The User requested a phase 10 replay similar to [#183](1215-ygz-coupon-ticket-replay.md).
At `E:/personal/base-harness-repo`, clean main at `189cdfc` was 13 commits
ahead of origin/main. All five worker-authority checks and
`harness-permissions.z3` were CURRENT/PASS in the saved baseline.
None covers YGZ at clean detached `b144931`.
[Phase 8](1214-ygz-coupon-formal-verification.md) used single-line carts.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-ygz-coupon-formal-verification.md:96` — "cases and 6/32 fixed amounts. No fixed case preserved the correct type." — Trace type and money separately through both services.
- `harness-improvements/1214-ygz-coupon-formal-verification.md:98` — "Changing only the inequality made a one-unit fixed coupon consume the" — Challenge the change with both coupon kinds at the same boundary.

## Proposed Improvement

Replay the phase 8 typed contract with a fresh worker and the consumer
registry. Include a multi-line basket so a per-line fixed discount can
be detected. Require current observations of the delivered code.

## Scope

One experimental ticket in disposable YGZ checkouts. No price policy
approval, payment, external system, CI change, shared skill change, YGZ
commit or modification of the original sample. Preserve research artifacts.

## Progress

2026-12-15. Captured the baseline and synchronized a fresh consumer with
the project registry kept separate. Created [one ticket](../R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket/ticket/ticket.md).
Ran the original and a coordinator control. Issued separate orders for
the wire conversion and Basket pricing. Reviewed both diffs and applied
the [combined patch](../R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket/coupon-discount.patch)
to a clean clone. Retained the [experiment and reproduction steps](../R&D/formal-methods-skills-research/research_notes/ygz-discount-ticket/README.md).

## Validation

### Coding

Each capture seeded 32 eligible coupons in isolated PostgreSQL 15.18.
Ran the actual EF lookup in another context, in-process gRPC method,
protobuf byte round trip, two Basket queries and two checkout pricing
helpers. Each coupon was used for four basket shapes and subtotals.

| Version | Full matches | Type and payload | Display and normalization | Discount and total | Split allocations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original | 56/128 | 64/128 | 56/128 | 68/128 | 34/64 |
| Inequality only | 64/128 | 64/128 | 64/128 | 76/128 | 38/64 |
| Wire only | 68/128 | 128/128 | 96/128 | 68/128 | 34/64 |
| Final and clean reapplication, each | 128/128 | 128/128 | 128/128 | 128/128 | 64/64 |

A fixed value of one on a 200-unit basket produced a total of 198
originally, zero under the inequality control and 199 in the final build.
Fixing both converters alone changed no totals. The final implementation
changed eight percentage totals and 52 fixed totals relative to the original.
All four pricing paths agreed even on the failing baseline. For the 64
single-line inputs, the original, inequality control and final delivery
matched the corresponding phase 8 observations on every shared field.

Rocq 9.2 checked three theorems about the existing piecewise policy,
conditional bounds and the boundary. The kernel reported no axioms.
Replayed the extracted OCaml program. Z3 and cvc5 agreed on all 256
queries per capture. A copy missing one price path returned INCONCLUSIVE.
The original and revised builds had the same 16 warnings and zero errors.

### Worker and receiver

One fresh worker retrieved the ticket, inspected the scoped code and
identified both conversion gaps and the SmartEnum equality problem
before runtime feedback. Review changed none of 2,588 files. The first
edit changed two converter files. The next edit changed four Basket
handlers and one shared calculator. The captured input lists confirmed
both scopes. No unit tests, extra worker or Git staging in the consumer.
The coordinator checked the seven file digests and all three receipts.
The receiver rejected nine invalid coordinator probes covering duplicate
orders, duplicate receipts, changed targets, stale epochs and closure.
Both SMT solvers matched the modeled decisions.

### Harness

The local typed reference remained CURRENT/PASS. The stored checks
`discount.wire` and `discount.cart` started CURRENT/FAIL. Changing the
two conversions made both STALE via the dependency. Against the wire
revision, the next comparison identified five pricing inputs on
`discount.cart` despite an unchanged STALE label. Retained the earlier
FAIL records and attached fresh results to ticket Validation. The ticket
is resolved in active/ with no outstanding DoD items. Structure passed.
Consumer formal review still reports the stale records and 14 untracked
draft files. None belongs to the six registered base results.

TLC explored 28 distinct states for the two edit orders. Four weakened
rules admitted premature resolution or an outdated report or handoff.
A positive witness reused a passing wire observation when only pricing
inputs changed. The actual experiment reran the whole grid after both edits.
The model describes a possible acceptance rule. No new default was installed.

## Risks

- Confirm percentage units and currency rounding before product use.
  The trial treats 1 as 100% and 1.01 as 1.01%. Fixed values were
  bounded by the basket subtotal. Exercise values beyond these premises
  only after agreeing on their meaning.
- Exercise event callers of the shared mappings, deployed migrations,
  full transport and checkout separately. Identity, catalog and basket
  inputs were synthetic. The observer never ran a payment or emitted an order.
- Review, version and track the relevant consumer evidence against its
  approved implementation before sharing. A stale record cannot certify it.

## Decision and Result

Decision: keep the bounded comparison, ticket and patch as research.
Both partial fixes failed the complete contract. The clean reapplication
matched all seven delivered files and reproduced the final capture byte
for byte. The full replay also reproduced the two registry transitions
and all four captures. A single ticket cannot establish a productivity
gain. No permanent rule, shared skill, production or CI change.
