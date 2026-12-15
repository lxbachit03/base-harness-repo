# Harness Improvement Resource

ID: #183_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Exercise coding, worker authority and Harness acceptance on one YGZ coupon ticket
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1214-ygz-coupon-formal-verification.md
- .agents/skills/ticket-solving/SKILL.md
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/tla-workflows/references/worker-orders.md
- docs-harness/tickets/README.md
- R&D/formal-methods-skills-research/research_notes/ygz-coupon-ticket/README.md

## Objective

Run a single Coupon Quantity ticket through implementation, an actual
agent handoff and evidence-based acceptance in an isolated YGZ checkout.

## Purposes

- [x] Assess whether an incomplete change can pass a build yet fail the combined workflow.
- [x] Relate the coding evidence, agent's permitted actions and ticket decision to the same deliverable.

## Current State

The User requested phase 9 after [#182](1214-ygz-coupon-formal-verification.md).
At `E:/personal/base-harness-repo`, clean `main` at `f07647d` was twelve
commits ahead of origin/main. Saved the pre-edit report. All five
`worker-authority` results and `harness-permissions.z3` were CURRENT
with recorded PASS. They do not cover YGZ code. The original clone at
`b144931` was clean. Phase 8 controlled the persistence boundary.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-ygz-coupon-formal-verification.md:79` — "read still violated balance in 12/24 and capacity in 4/24." — Compare competing requests against real PostgreSQL writes.
- `harness-improvements/1214-ygz-coupon-formal-verification.md:110` — "result carrying false. The handler accepted both." — Observe zero-row and failed writes through the handler.

## Proposed Improvement

Use the existing ticket, registry, permission model and receiver together.
Compare the original, an intentionally incomplete control and the agent
candidate against the same acceptance criteria before declaring success.

## Scope

One local experiment. Keep the pinned source intact. Use temporary
consumer files and an isolated database with synthetic records. Retain
the ticket evidence, experiment sources and proposed patch in research.
No shared database, CI, push, consumer commit or changes to core skills.

## Progress

2026-12-15. Synchronized a disposable consumer from `f07647d`.
Opened [one ticket](../R&D/formal-methods-skills-research/research_notes/ygz-coupon-ticket/ticket/ticket.md)
with four experimental criteria. Captured the pre-edit claims. Ran the
original, a coordinator control and both worker deliveries. Applied
the final patch to a second clean clone and repeated the observations.
Retained the [experiment and replay instructions](../R&D/formal-methods-skills-research/research_notes/ygz-coupon-ticket/README.md).

## Validation

### Coding

Used the in-process gRPC service, command handler, EF repository and
an isolated PostgreSQL 15.18 instance. A separate connection observed
the committed counts. Each run covered 104 calls in 26 scenarios.
All 78 concurrent calls waited on a lock before release. Suppressing
an update and raising a storage error independently exposed false
successes in the original handler.

| Implementation | Serial and missing | Contention | Eligibility | Write failures |
| --- | ---: | ---: | ---: | ---: |
| Original | 2/5 | 0/12 | 0/7 | 0/2 |
| Local decrement control | 5/5 | 0/12 | 0/7 | 0/2 |
| First worker delivery | 5/5 | 12/12 | 7/7 | 2/2 |
| Final delivery and clean reapplication, each | 5/5 | 12/12 | 7/7 | 2/2 |

All five builds had the same 13 existing warnings and zero errors.
Z3 and cvc5 agreed on 38 queries per run. Lean checked four reference
theorems. The original diverged from the reference on 24 of 28 eligible
observations, the control on 12 and both worker deliveries on none.
Removing one waiting session from a copy of a concurrent observation
returned INCONCLUSIVE. The sample cannot establish all schedules.
An additional run of the documented C# commands reproduced all three
decisions for the original, local decrement and reapplied patch.

### Fresh worker

The fresh worker retrieved the ticket, source and live review order.
It proposed a conditional update before seeing the new measurements
and changed none of the 2,588 files observed during review. Only
`UseCouponHandler.cs` changed on each implementation order. The first
delivery passed all sampled criteria but changed malformed ID handling.
Review caught the extra behavior. A new order restored the existing
parser. The final receipt, built handler and clean reapplication had
identical bytes. No repeated User question or unit test edit was needed.

The receiver accepted three distinct submissions. The coordinator
exercised seven invalid requests. Duplicate issuance, duplicate receipt,
stale epoch, wrong target and issuance after closure were all denied.
Both SMT solvers agreed with the modeled decisions. These observations
cover cooperative receipt and the observed file changes only.

### Harness

The consumer registry began with `coupon.serial` CURRENT/PASS and
`coupon.postgres` CURRENT/FAIL. Only the latter became STALE. It
changed again between passing revisions. Reconstructed the portable
records and obtained the same before and after check rows on another
clone. The old FAIL stays in the original evidence. The new measurement
belongs in ticket Validation. The consumer structure passed. Its formal
review reported the stale record and eight untracked project files.
The ticket is resolved in active/ with no open DoD items.

TLC exhausted 12 states for the two implementation orders under the
proposed same-revision rule. Accepting an old receipt, accepting an old
successful run or accepting the build alone each produced a counterexample.
A separate reachability check found resolution on the final revision.
This experiment did not install that rule.

The base review found six CURRENT/PASS records and zero changed checks
against the saved baseline. Routing, links, skill mirrors and the
improvement entry passed. A CRLF copy of the patch failed Git's apply
check. With LF scoped to this filename, a Git round trip under
`core.autocrlf=true` preserved all 99 lines byte for byte and
`git apply --check` passed on the pristine YGZ checkout.

## Risks

- An AC sample can miss a scope change. Review the diff against the
  assigned behavior even after every sample passes.
- Recheck deployed schema, transaction boundaries, hooks, full RPC
  dispatch and retry policy before product use. The observer builds
  the schema from EF and uses a direct mediator adapter.
- Retain the actual code revision, review the scoring program and
  dependencies, and track approved project evidence before sharing it.
  The project registry in this experiment is a disposable draft.

## Decision and Result

Decision: keep the experiment, scoped patch and reproducible comparison.
The combined workflow exposed a passing but overbroad implementation
and prevented reuse of an outdated observation. One worker and one
ticket cannot establish a productivity gain. The worker had already
identified the atomic approach during review.

No change to core skills, CI, original YGZ or the six base registry
claims. No consumer publication or evidence promotion.
