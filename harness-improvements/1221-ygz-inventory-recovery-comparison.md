# Harness Improvement Resource

ID: #218_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ inventory fixes for interrupted writes and duplicate orders
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-inventory-repair-comparison.md
- R&D/lauren-software-factory-research/ygz-inventory-repair/README.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's comparison of repairs with and without Runtime Verification
for interrupted YGZ deductions and idempotent order redelivery. Compare
the first checked source and the submitted patch against hidden workloads.

## Purposes

- [x] Measure if agents prevent lost or duplicate effects when a process stops between writes.
- [x] Assess changes after feedback, correction rounds, token usage and elapsed time.

## Current State

E:/personal/base-harness-repo, main at `7941966`, seven commits ahead.
Two untracked Consumer handoffs are unrelated. YGZ is clean at detached
`b144931`. Five worker-authority checks (TLA+, Z3, Lean, Rocq and replay)
and harness-permissions.z3 are CURRENT with recorded PASS. No registered
check covers Catalog persistence. #217 resolved races on regular orders
under uninterrupted execution. Its eight submissions separated the
inventory write from the model write.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1220-ygz-inventory-repair-comparison.md:116` — "writers but did not simulate a crash. Every repair writes the SKU and" — Inject an actual process exit between writes and test redelivery after restart.

## Proposed Improvement

Use the first submitted A version in the #217 allocation (pa6aa99) on
both sides. Feedback from a process interruption and a second delivery
may expose mistakes that a successful build cannot reveal. Both groups
may also solve it from the same written contract.

## Scope

This record, its index, `R&D/lauren-software-factory-research/ygz-inventory-recovery/`,
disposable source copies and Docker containers. Preserve the original
YGZ and shared workflows.

## Progress

2026-12-21. Applied [pa6aa99](../R&D/lauren-software-factory-research/ygz-inventory-repair/patches/pa6aa99.diff)
to isolated copies at the pin. An instrumented MongoDB client reports
acknowledged writes. Exit code 86 ends only the process handling that
delivery. The parent verifies both exit code and event and reads the
database after each step. The next delivery starts a new process.
A single temporary replica member supports transactions. No server failover.

The original version failed all four public examples and all eleven
hidden workloads. The control with a transactional receipt passed all
fifteen. Both triggered the required application exits. The controlled
failure after the last SKU unit left the model counter unchanged and the
initial code returned shortage on replay. The positive control recovered.

Preflight caught a race in the temporary Git configuration used for
assembling concurrent copies. Scoped LF handling to the single git apply
invocation and verified all 451 common files and the package set before
dispatch. The [protocol](../R&D/lauren-software-factory-research/ygz-inventory-recovery/protocol.md)
and [lock](../R&D/lauren-software-factory-research/ygz-inventory-recovery/lock.json) were frozen before
dispatch at SHA-256 `d9f1c779b3c3920511c0e5b4638ca8027fa3923c7d72e7d0602500244456b746`.
Only B received database.py. The common command saves the current
source of all three permitted files before compilation or feedback.

The host stopped both members of pair 3 before submission for lack
of credits. Kept both [attempts](../R&D/lauren-software-factory-research/ygz-inventory-recovery/interrupted.json)
and the partial patch. After the User resumed, recorded the
[recovery decision](../R&D/lauren-software-factory-research/ygz-inventory-recovery/recovery.md)
before restarting both sides. The [new assignments](../R&D/lauren-software-factory-research/ygz-inventory-recovery/recovery.json)
have SHA-256 `4ca8262fcb504a06a9e6c2f22b2c27c85cd3254151c850e1eb231e010ed52bb2`.
Verified original hashes and packages for the two replacements and the
unused pair. No code or results were shared between reviewers.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-recovery/README.md) links submitted
diffs, first versions, histories, measurements and replay commands.
All eight sessions retrieved the ticket and submitted checked edits
within scope and time. No repeated questions. Each B session used the
runner once after the first snapshot and passed all four public cases.
A had compile feedback only. One source lookup failed in r58a385 and
the Agent recovered. Reviewed the diffs and the evidence for each note.

First and final versions ran on separate databases. Each matched all 11
hidden workloads. The 176 executions exercised 752 deliveries and 128
requested exits. The [scorer](../R&D/lauren-software-factory-research/ygz-inventory-recovery/scores.json)
returned 8 PASS for submitted sessions. No failed first candidate was
available to measure a rescue. One A session, r7f10ac, changed its lookup
and replay logic after a successful build. Both versions passed. The
other seven used one checked version. The documented CLI replay of
r52e243 reproduced 11/11 twice. Offline audit, findings, record and
full Harness checks passed. No registered inputs changed. All six
records remain CURRENT and PASS. No solver ran.

## Risks

Seven transactional submissions exposed only the original or completed
counters at all stops. The other submission left partially updated
counters at 4 of 8 stops and reconciled on redelivery. Require consistent
intermediate state if readers cannot wait for recovery. Test loss of
redelivery, actual client wiring, receipt retention, multi-item orders
and server failover before adoption. Some grading overlapped other
sessions on the same host. Treat timings as descriptive.

## Decision and Result

Decision: keep. Retain the interruption observer and first-versus-final
comparison in R&D. Leave YGZ and shared workflows unchanged. Both arms
delivered four working fixes. A used 3,886,713 tokens to submission and
B used 2,913,744, down 25.0%. Mean time was 275.316 versus 195.026 seconds.
Full session totals fell 24.1%. Pair 2 accounts for 88.3% of the difference
to submission. Without that pair the reduction is 4.9%. The sample
supports targeted runtime evidence. To measure correction directly,
start with the same flawed candidate that compiles and compare access
to execution feedback before revision.
