# Harness Improvement Resource

ID: #216_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ concurrent inventory reviews with and without runtime verification
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-revenue-runtime-verification.md
- R&D/lauren-software-factory-research/ygz-revenue-runtime/README.md
- R&D/lauren-software-factory-research/ygz-inventory-runtime/README.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's requested comparison on concurrent YGZ inventory updates.
Measure whether executing the flow changes what a reviewer can establish
about accepted orders, persisted stock and sales.

## Purposes

- [x] Compare source review with access to a runnable concurrent workload.
- [x] Distinguish decision quality and reproducible evidence from review cost.

## Current State

E:/personal/base-harness-repo, main at `1c28d7a`, five commits ahead,
with only two unrelated untracked Consumer handoffs. YGZ is clean at
detached `b144931`. The baseline has worker-authority.tla, .z3, .lean,
.rocq, .replay and harness-permissions.z3 all CURRENT with recorded PASS.
None covers the inventory command. #215 had one session per condition
and the direction of total token use depended on the stopping point.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1220-ygz-revenue-runtime-verification.md:123` — "benefit in finding defects." — Compare defect detection, evidence and token use on simultaneous inventory deductions.

## Proposed Improvement

Compare blind reviews of the pinned DeductQuantityHandler and a controlled
variant using the same ticket and source within each pair. A source review
might already identify a lost update. Runtime evidence might distinguish the
handler's result from the final database values.

## Scope

This record, the improvement index, `R&D/lauren-software-factory-research/ygz-inventory-runtime/`
and disposable copies. No YGZ edits, deployment or shared workflow changes.

## Progress

2026-12-20. Traced order events to the command, SKU, model and repository.
The User approved temporary dependencies and preferred Docker. Pulled
the official MongoDB 8.0 image and ran isolated local instances. Used
192 packages from existing NuGet sources. No new host service.

Added a C# observer that invokes a separate handler and repositories per
command. Reads can wait at two barriers. All writes go directly through
the repository. The control, four aligned groups and free burst make
18 workloads and 67 distinct commands per execution. The alternative
uses a conditional SKU update and an additive model update for regular
sales. The two writes are separate.

Before dispatch, ran the complete launcher to exit 0 on both builds and
checked every result against possible serial decisions and fresh reads.
Froze [the protocol](../R&D/lauren-software-factory-research/ygz-inventory-runtime/protocol.md)
and [the inputs](../R&D/lauren-software-factory-research/ygz-inventory-runtime/lock.json) at SHA-256
`afd48afcaa4ea9a399c6b0b685eed182df434541b7cdb5f1937abeb7e123d272`.
Two blocks repeat each version and reverse dispatch order. Each matched
pair shares 448 identical files. Only B has the extra 133 runtime files.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-runtime/README.md)
links the code, assignment, raw captures and scoring. A fresh native rebuild
confirmed 1/18 workloads passing on the pinned source and 18/18 on the
guarded version. Both built with 56 warnings and no errors. Two requests
for the last unit both succeeded on the original. Four accepted sales
from six left five in stock. Sales of two each on different SKUs of the
same model increased model sales from five to seven instead of nine.
One mixed trial accepted six units from five and persisted only two
despite three modified SKU writes. Checking the Boolean alone is insufficient.

Eight independent Codex sessions used the same model and effort. All
retrieved the ticket and submitted one in-scope file in time. A had
source only. All four B sessions retrieved and exercised the launcher
once, read the MongoDB observations and kept inputs unchanged. No
repeated questions or false alarms. All eight first submissions classified
the code correctly, explained the mechanism and supported four ACs.

Host delivery failed after file submission for ia0e33a, if80ea6 and
ia4001b. Kept every attempt. [Session scoring](../R&D/lauren-software-factory-research/ygz-inventory-runtime/scores.json)
gave 5 PASS and 3 INCONCLUSIVE, one A and two B inconclusive. The offline
audit reproduced this result including the score command's exit 2.
All eight measurements through submission are available. Only pair 3
has two complete session costs. No estimate for missing final usage.

Findings, record, full Harness and Registry comparison passed. Zero
registered inputs changed. All six stored results remain CURRENT and PASS.
No formal solver ran. The inventory claim relies on native observations.

## Risks

Each run uses synthetic orders in temporary MongoDB. No claim about
production frequency, broker delivery, event promotions, cache behavior
or multi-item orders. The observer checks settled state. The guarded
example could stop between two document writes. A future trial should
interrupt it there and redeliver the same order ID to check consistency
and duplicate processing. Keep session delivery and local verdicts separate.
The coordinator saw assignments and reviewers shared a host. Repeat on
other workloads before generalizing.

## Decision and Result

Decision: keep. Retain the observer and independent history checks in
R&D. Do not change shared workflows. Through first submission, A used
1,239,051 tokens and B used 1,374,592, up 10.9%. Uncached input plus output
fell 2.7%. Mean time increased from 59.84 to 66.56 seconds. B used more
total tokens and took longer in all four pairs. Runtime access established
what the database actually stored. It did not improve classification in
these submissions.
