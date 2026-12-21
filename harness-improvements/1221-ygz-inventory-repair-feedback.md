# Harness Improvement Resource

ID: #220_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare detection and repair of blind YGZ inventory variants with runtime feedback
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- harness-improvements/1221-ygz-inventory-recovery-comparison.md
- R&D/lauren-software-factory-research/ygz-inventory-recovery/README.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's #220 comparison on five unlabeled YGZ inventory candidates.
Measure diagnosis before feedback and subsequent repairs with or without
development access to Runtime Verification.

## Purposes

- [x] Compare detection and repair of four known defects, and false alarms on a correct control.
- [x] Measure regressions, changes of diagnosis, rounds, time and tokens under equal limits.

## Current State

E:/personal/base-harness-repo on main at ed7862f, eight ahead and three
behind origin/main. Pending #219, Claude mod documents, the corresponding
index line and two Consumer handoffs are unrelated. YGZ is clean at
detached b144931. Five worker-authority checks and harness-permissions.z3
are CURRENT with recorded PASS. No registered claim covers this flow.
All #218 first candidates passed. There was no failing first repair
from which to measure successful correction.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1221-ygz-inventory-recovery-comparison.md:126` — "start with the same flawed candidate that compiles and compare access" — Seed four observable faults with a correct control and withhold execution results until each diagnosis is saved.

## Proposed Improvement

Present identical source to a fresh pair per candidate. Collect a reasoned
verdict before any check or edit. Only B receives real application feedback.
Static inspection might already suffice. Compare final submissions with
independent MongoDB histories.

## Scope

This record, its index entry, `R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/`
and task-owned temporary copies. No product changes or workflow rollout.

## Progress

2026-12-21. Selected the transaction-based #218 patch rfbff4b and its
interrupted-delivery collector. The [study](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/study.py)
removes two comments from every candidate, adds a receipt interruption
and briefly aligns concurrent reads. Both arms can inspect the examples.
Only B gets database.py and fresh MongoDB observations. Each pair shares
451 identical files. Fresh sessions have no Git history, labels, outcome
key, earlier studies or access to the withheld suite in their workspace.
Isolation uses separate directories and an audit of command scope.

All five inputs compiled. The control passed all public and hidden cases.
The premature shortage check failed 1/5 public and 9/15 hidden cases.
An out-of-transaction receipt failed 1 and 1. A model increment outside
the transaction failed 2 and 3. A receipt lookup outside the transaction
with a subsequent upsert failed 1 and 4. Locked [the protocol](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/protocol.md)
and [input hashes](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/lock.json)
before dispatch, SHA-256 `925d53d5e2ba2d8bff3a3aa2cf87f438645f30b9c72a1669c89b4e0adfa63ac9`.

Both original sessions of pair 5 stopped for lack of host credits
before diagnosis, editing or checks. Preserved [both records](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/interrupted.json)
outside the ten submissions. The User resumed work. Froze the
[recovery decision](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/recovery.md)
and [replacement allocation](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/recovery.json)
at SHA-256 `729cba86f3486fd5657213d7ca1149991463e813514b637e14dcae48b02def67`.
The fresh copies matched their original source, tool and package hashes.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/README.md)
links notes, diffs, original observations and withheld runs. All ten
fresh sessions used the same model and effort, retrieved the ticket
and submitted all three notes on time. Reviewed the diagnoses and
edits and checked their order against file timestamps and hashes.
No repeat questions, command errors or out-of-scope changes. A had
no application execution. All five B sessions exercised it and read
the returned evidence. Both arms made nine checks. No agent changed
the diagnosis after feedback. Both groups correctly identified 4/4
defects and kept the control unchanged.

The eight repairs passed immediately after one edit. Within every pair,
final C# hashes matched after LF normalization. Rebuilt all ten submissions
and ran fresh MongoDB instances. Both arms passed 75/75 hidden workloads
each, fixed 17 previously failing cases each and regressed on 0/43
previously passing cases across their four edits. All 100 requested exits
occurred across 620 deliveries. The offline scorer returned 10 PASS.
The documented CLI replay for u2dad1a also passed. Findings, record,
full Harness and evidence checks passed. Zero Registry inputs changed.
All six stored results remain CURRENT and PASS. No solver ran.

## Risks

The coordinator knew assignments. This was one model at one effort,
one pair per variant, one good control and visible example inputs.
Work overlapped on a shared host. Do not extrapolate cost or effectiveness.
For a stronger estimate, vary environment-dependent faults, keep the
behavioral contract visible and assign feedback only after diagnosis.
Use held-out evidence on more tasks before changing shared guidance.

## Decision and Result

Decision: keep. Retain the observer and benchmark in R&D for targeted
checks. No default workflow change. By submission, A used 2,544,601
tokens and B 2,772,468, up 9.0%. Uncached input plus output fell 3.3%.
Mean time rose from 105.117 to 122.449 seconds. The tool produced
concrete evidence but no extra detection or repair in this sample.
There was no wrong initial diagnosis from which to measure correction.
