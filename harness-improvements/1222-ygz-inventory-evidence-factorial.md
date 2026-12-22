# Harness Improvement Resource

ID: #225_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Separate metadata and execution evidence for YGZ inventory decisions
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-ygz-inventory-environment.md
- R&D/lauren-software-factory-research/ygz-inventory-environment/protocol.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's requested four-arm comparison on YGZ at Astra 6.3
medium effort. Separate environment metadata, execution histories
and their joint value on the five deployments from #224.

## Purposes

- [x] Identify which evidence resolves uncertainty and supports a targeted action.
- [x] Compare remaining failures, justified deferrals, errors, token usage and time.

## Current State

Base E:/personal/base-harness-repo on main at a64106e, thirteen ahead
and three behind origin/main. Preserve unrelated #219 work, Claude
mods and Consumer handoffs. YGZ clean at b144931. Five worker-authority
checks and harness-permissions.z3 are CURRENT with stored PASS.
None establishes the deployment behavior. #224 resolved all five
conditions with combined information while five controls deferred.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1222-ygz-inventory-environment.md:95` — "coordinator aware of the conditions limit inference. Metadata and" — Cross metadata and execution access independently and audit the information each participant receives.

## Proposed Improvement

Use a randomized 2 × 2 design blocked by deployment. Seal initial
assessments, randomize access, deliver exact subsets of one observation
per block and replay the selected actions independently.

## Scope

This record, its index entry, `R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/`
and disposable fixtures. No edits to YGZ, earlier trials or shared policy.

## Progress

2026-12-22. Audited and committed #224 before this trial.
Rebuilt its YGZ control with identical application, observer and
package digests. Collected new examples and baseline histories on all
five MongoDB deployments. Froze the [protocol](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/protocol.md)
and [inputs](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/lock.json) before launch.
All 20 independent workspaces began with identical 107-file trees.

Two first turns lost host credits before allocation. Preserved both
[attempts and the replacement plan](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/recovery.json),
including one saved note. Refilled only those two slots with fresh
sessions. Their 196,688 interrupted tokens are separate from the 20
completed workers. Sealed all [initial diagnoses](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/initial.json)
at 02:13:22 UTC, SHA-256
`d21997842f93060e10f5052d3e5128fa6069438399c5d67fdb312e432afe5711`.
Randomized one permutation per block at 02:13:26 UTC before releasing
evidence to the same workers.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/README.md) links all 20
decisions and histories. The [verifier](../R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/verify.py)
reconstructs each exposure from a shared capture. Confirmed that B
and D received identical metadata, C and D received identical traces,
and A received an empty object. All 20 sessions used gpt-6.3-astra
medium, read their evidence and submitted the three ordered notes.
Reviewed diagnoses, next checks, commands and tool output. No repeated
questions. One PowerShell parse error in q593f59 preceded the successful
write. The note was created once and timing includes the failed call.

Verified 300 hidden cases across 1,240 deliveries on fresh instances.
The three informed arms each resolved five deployments, repaired
four faults, recovered 56 failures, preserved 19 passing cases and
scored 75/75. A deferred five times and retained 19/75. The prudent
handling rubric accepted 20/20 including justified deferrals. An
additional build of qa04ed8 reproduced 2/3 public cases and 4/15
withheld cases before the action and 15/15 after it. Findings, record
and full Harness checks passed. No registered inputs changed. All
six results stayed CURRENT with stored PASS. No solver ran.

## Risks

One worker per cell, a shared host, a coordinator who knew the labels
and the common menu of candidate actions limit generalization. The
cost comparison excludes evidence collection. Test conflicting or
stale observations before relying on one source in broader workflows.

## Decision and Result

Decision: keep. Preserve the evidence and design in R&D only. Each
source raised resolution by 100 percentage points without the other
and by zero with the other. The combined arm had both direct observations
and reached the same ceiling. No wrong initial verdict occurred.
Keep independent post-action verification and leave shared defaults
unchanged.
