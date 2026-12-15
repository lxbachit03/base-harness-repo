# Harness Improvement Resource

ID: #182_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare formal coupon models with YGZ C# behavior
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- mock-sources/README.md
- harness-improvements/1206-cross-provider-code-review.md
- harness-improvements/1214-consumer-formal-verification-pilot.md
- .agents/skills/formal-verification/SKILL.md
- R&D/formal-methods-skills-research/research_notes/ygz-coupons/README.md

## Objective

Pilot the existing formal skills on Coupon Quantity and Coupon Discount
at YGZ revision `b144931`. Compare counterexamples and positive cases
with the actual compiled application code.

## Purposes

- [x] Assess the formal methods on coding work before extending the shared skills.
- [x] Identify where modeled rules and observable C# behavior disagree.

## Current State

The User requested phase 8. At `E:/personal/base-harness-repo`, clean
`main` at `2ffbf02` was eleven commits ahead of origin/main.
The saved pre-edit report showed all five `worker-authority` checks and
`harness-permissions.z3` CURRENT with recorded PASS. None covers YGZ.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `mock-sources/YGZ-Microservices-Multitenancy/Services/Discount/YGZ.Discount.Domain/Coupon/Coupon.cs:94` — "if (AvailableQuantity <= 0)" — Compare the success count and remaining quantity across actual handler calls.

## Proposed Improvement

Exercise a bounded workflow, decision rules and proof obligations with
executable observations. Distinguish an implementation mismatch from
a mistake translating a library or transport behavior into the model.

## Scope

The pinned ignored clone, research artifacts, this record and its
listing. Keep production code, shared skills, CI, installed tools and
base evidence intact. Run controls only in scratch.

## Progress

2026-12-14. Cloned the requested commit and inspected the coupon,
handler, repository and package references.

2026-12-15. Completed the [experiment and replay instructions](../R&D/formal-methods-skills-research/research_notes/ygz-coupons/README.md).
Kept the two C# observers, original and control measurements, TLA+, Lean and
Rocq sources, SMT query generator and [summary](../R&D/formal-methods-skills-research/research_notes/ygz-coupons/summary.json)
in the research folder. The clone stayed at
`b144931bfda55938676845ccfbb282b18b298a9c`. Git required a directory
exception on this volume. Used it only on individual Git commands.

## Validation

The observers used 296 source, project and protocol files from Git.
Checked the two original builds against the pinned source. Both built
offline with cached packages and no errors. Quantity had 13 warnings
and Discount 16, including nullable and equality diagnostics. The projects
target .NET 8. The available .NET 10.0.10 runtime ran them with major
version roll-forward. No service, payment or database was contacted.

### Coupon Quantity

Ran the real handler with two requests, stock 0 through 3 and all six
orders preserving read before completion. A controlled repository
determined when each write completed. TLC matched all 72 traces
including two storage controls. The original value violated balance
in 18/24 schedules and capacity in 6/24. Subtracting from a stale
read still violated balance in 12/24 and capacity in 4/24. Conditional
atomic consumption satisfied all 24. Lean verified the exact serial
count, conservation, capacity and a reachable success for the reference.

Z3 and cvc5 reproduced the 16 original eligibility observations. Against
the pilot rule the direct handler differed on seven and the domain
predicate on one. The lookup path has additional checks. These are
separate observations from an end-to-end order.

### Coupon Discount

Ran two query handlers, two checkout price helpers and the actual
server conversion and protobuf encoding against a controlled mediator
and clients. Rocq proved the reference algorithm against a piecewise
policy, its bounds under stated premises and a boundary case.
The kernel reported no axioms. Compared extracted OCaml against 64
input combinations per C# build. The original matched 28/32 percentage
cases and 6/32 fixed amounts. No fixed case preserved the correct type.

Changing only the inequality made a one-unit fixed coupon consume the
whole 200-unit cart. Z3 and cvc5 confirmed that only the boundary-only
control met the narrow normalization contract across the encoded grid.
The broader typed control matched all 64 cases but changed 26 fixed
totals. Its scope requires a separate product decision.

### Fresh replay

A fresh worker reproduced the comparisons and identified a write
acknowledgement gap. Extended the observer to call the real
`GenericRepository.UpdateAsync` with EF tracking and simulated save
outcomes. Both zero rows and a save exception returned a successful
result carrying false. The handler accepted both. Added these outcomes,
eligibility and completion to the overall verdict. Rebuilt the observer
and confirmed all prior traces were unchanged.

A second fresh worker replayed the final saved captures. Both verifiers
exited 1 for disagreement with the pilot contract. The summary and
comparison files matched byte for byte. The workers used the saved C#
observations. The coordinator built and ran the .NET projects.

## Risks

- A successful formal proof can cover only the reference. Keep executable
  observations and rerun them after source or dependency changes.
- Check transaction isolation and failed writes with a disposable real
  database before relying on atomicity. Require positive write acknowledgement.
- Confirm the percentage convention and fixed-amount scope separately.
  Compare by name at both protocol boundaries and in the pricing path
  if that broader change is approved.

## Decision and Result

Keep the shared methods for coding pilots. Add project-specific observers
for service boundaries and numeric translations when needed. The existing
Boolean permission runner alone cannot express the discount arithmetic.

The experiment succeeded in identifying reproducible discrepancies.
The original code failed the proposed contract. The passing controls
remain isolated. No YGZ fix, CI change, skill edit or evidence promotion
was applied. Reviewed the record, routes, links, mirrors and working
trees. The six registered base results remained CURRENT/PASS with no impact.
