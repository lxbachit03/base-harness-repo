# Harness Improvement Resource

ID: #217_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare agent repairs of concurrent YGZ inventory deductions with and without runtime verification
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-inventory-runtime-verification.md
- R&D/lauren-software-factory-research/ygz-inventory-runtime/README.md
- R&D/lauren-software-factory-research/ygz-inventory-repair/README.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Carry out the User's requested comparison of actual repairs to concurrent
YGZ inventory updates, with and without a runnable workload during editing.
Evaluate submitted changes using a withheld independent grader.

## Purposes

- [x] Measure working repairs across schedules beyond the disclosed cases.
- [x] Compare correction rounds, tokens and time under the same ticket.

## Current State

E:/personal/base-harness-repo, main at `e8ee857`, six commits ahead.
Two unrelated untracked Consumer handoffs are outside scope. YGZ is
clean at detached `b144931`. All six recorded Registry checks are
CURRENT and PASS (worker-authority.tla, .z3, .lean, .rocq, .replay and
harness-permissions.z3). None covers application inventory decisions.
#216 found two successful commands for the last unit in MongoDB.
All eight saved reviews identified the correct verdict.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1220-ygz-inventory-runtime-verification.md:122` — "what the database actually stored. It did not improve classification in" — Evaluate submitted code with independent hidden workloads after the review-only trial.

## Proposed Improvement

Give both arms an isolated C# checkout and offline build diagnostics.
Only B has an executable development workload. Even if access improves
observability, static reasoning may already be sufficient for this repair.
Use the same hidden command and persistence checks for both.

## Scope

This record, its index, `R&D/lauren-software-factory-research/ygz-inventory-repair/` and
disposable copies. No change to YGZ, shared Harness behavior or releases.

## Progress

2026-12-20. Confirmed the source pin, previous observations, local NuGet
sources and the exact temporary MongoDB Docker image authorized for this
inventory experiment.

The [protocol](../R&D/lauren-software-factory-research/ygz-inventory-repair/protocol.md)
uses four pairs with two launch orders, 450 common files per pair, up to
three development checks and 600 seconds. A builds offline. B gets one
more file and runs seven public workloads after each successful build.
The shared collector logs all checked source hashes. A new measured
version after the first edit counts as one correction. The hidden grader
compares possible serial outcomes and reconciles both SKU counters with
model sales. Two OS processes exercise 20 concurrent batches alongside
two serial controls. The preflight accepted 2/22 on the original and
22/22 on the #216 reference, 98 requests each. Initial
[lock](../R&D/lauren-software-factory-research/ygz-inventory-repair/lock.json) SHA-256
`00d36c62437e8effae6fe3bfe7abcb43962c5d2d08c73492c3f5bba97b5fb2dc`.

2026-12-21. Both members of the original pair stopped due to host credits
before submitting. Kept both partial edits and [measurements](../R&D/lauren-software-factory-research/ygz-inventory-repair/interrupted.json).
After the User resumed the task, recorded
[the recovery](../R&D/lauren-software-factory-research/ygz-inventory-repair/recovery.md)
and replaced the whole pair. The six other copies were unused.
Compared all eight input trees and dependency sets to the original lock.
[Recovery](../R&D/lauren-software-factory-research/ygz-inventory-repair/recovery.json) SHA-256
`4141e1b6c29e977ca8fd392626f2da4e99eb1d4456676b4e6f08d26b6815e78f`.
The rehearsal found Git converting LF to CRLF in a temporary checkout.
The grading process now keeps LF on patch application without changing
host configuration, source fingerprints or criteria.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-repair/README.md) links the
eight submitted diffs, public observations, hidden histories and replay
commands. Both arms retrieved the same ticket. Each Agent submitted a
checked edit within the time and file limits. No repeated questions,
scope violations, failed builds or additional correction rounds. All
eight builds recorded 56 warnings outside edited files and no errors.
Only B had runtime access. All four B sessions ran it, read the results
and passed seven public workloads each. A reported compilation only.

Reapplied each checked diff to the pinned tree, compared the resulting
files with the submission, built independently and ran the hidden
workloads twice in disposable MongoDB. All eight passed 22/22 twice
(352 workloads, 1,568 commands). The original stock was read by all
participants in all 240 synchronized trials. Repeated the documented
CLI command for pa6aa99 as a separate check. Both runs passed again.

The offline scorer initially rejected the observation key model because
it names the agent model in its own schema. The [scoring view](../R&D/lauren-software-factory-research/ygz-inventory-repair/scoring-rubric.json)
maps only that field to model_sales. The [audit](../R&D/lauren-software-factory-research/ygz-inventory-repair/verify.py)
requires exact agreement with the frozen rubric after that rename.
All eight submitted sessions scored PASS. The two original credit
interruptions are reported separately. The full Harness, evidence,
record and findings checks passed. No registered inputs changed. The
same six records remain CURRENT with PASS. No solver ran for this
unregistered application behavior.

## Risks

Separate workspaces, new contexts and withheld inputs limit disclosure.
The coordinator knew assignments. Two processes exposed competing
writers but did not simulate a crash. Every repair writes the SKU and
model separately. Three ignore a missing model match. The ticket assumes
existing documents and uninterrupted commands. Before any adoption,
interrupt between writes and repeat the order ID to check recovery and
duplicate effects. Promotions were reviewed in the diffs only. More
independent tasks are needed before generalizing the timing or usage.

## Decision and Result

Decision: keep. Retain this A/B exercise and independent replay in R&D.
Leave shared workflows and YGZ unchanged. Both arms delivered 4/4
working patches and used a single checked version per session. To
submission, A used 2,606,159 total tokens and B 2,205,137, down 15.4%.
Uncached input plus output fell 5.2%. Full totals were 2,845,031 and
2,439,041, down 14.3%. Mean elapsed time to submission fell from
120.865 to 111.899 seconds. The last two pairs account for 97.9% of
the aggregate token difference to submission. No evidence of a
correctness advantage or of an Agent using feedback to repair a
failing first version. Keep runtime access selective.
