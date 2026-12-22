# Harness Improvement Resource

ID: #223_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Randomize YGZ runtime access after independent diagnoses
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- harness-improvements/1221-ygz-inventory-medium-replication.md
- R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/protocol.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

On the same five blinded YGZ candidates, collect independent diagnoses
before releasing reproduction data. Randomize Runtime Verification
within each matched pair as requested. Use Astra 6.3 at medium effort.

## Purposes

- [x] Measure detection from source and the business contract alone.
- [x] Check how decisions and repairs change after randomized access to live evidence.

## Current State

Base E:/personal/base-harness-repo on main at f10fe97, eleven ahead
and three behind origin/main. Preserve the separate #219 work, Claude
mod files and Consumer handoffs. YGZ is clean at b144931. Five
worker-authority checks and harness-permissions.z3 are CURRENT with
stored PASS. None covers these inventory outcomes. All initial
diagnoses were correct in #220 through #222 with examples visible.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1221-ygz-inventory-medium-replication.md:102` — "no opportunity to measure correction of a mistaken diagnosis. Total" — Withhold examples until the initial diagnoses are fixed, then randomize access within each pair.

## Proposed Improvement

Withholding examples might expose an initial error. Compare a build
against a build plus execution after both receive the same examples.
Freeze all first notes before the draw. Retain all outcomes, including
uncertainty or unchanged diagnoses.

## Scope

This record, its routing entry, `R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/`
and temporary local copies. No changes to YGZ, prior studies or shared policy.

## Progress

2026-12-21. Verified and committed #222 before preparing this experiment.
Locked the [protocol](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/protocol.md),
[initial materials](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/lock.json)
and five pairs before dispatch. Each of ten workspaces contained startup
files, the contract and three C# files. The full 107-file fingerprints
matched at both ends of the first turn after excluding the submitted
note. No worker received examples or an arm before recording the diagnosis.

At 16:28:52 UTC the coordinator sealed [all ten initial notes](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/initial.json)
at SHA-256 `6c1516d0b4cf52fae1b6b3a4727ae4f993f9860e07ac4b956d76deeee4fc33ee`.
At 16:28:59 UTC the [draw](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/draw.py)
returned 21 from 0 through 31. Its five bits assigned B to slots
1, 0, 1, 0 and 1 respectively. The
[allocation](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/allocation.json)
preceded every [release](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/released.json).
Both arms received identical example inputs. Only B received database.py.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/README.md)
links all decisions, submitted diffs and histories. All ten sessions
used gpt-6.3-astra medium for both turns. All retrieved both instructions,
read the examples on resumption and submitted three ordered notes
within the time limits. Reviewed the mechanisms, edits, commands,
timestamps and tool use. No repeated questions, replacements, shell
errors or out-of-scope changes. Released trees and 192-package
fingerprints matched #220. Each arm made nine checks. All five B
sessions used MongoDB. A had compilation access only.

Rebuilt all ten versions on clean sources. Fresh YGZ workloads passed
150/150 with 620 deliveries and 100 planned process stops. Each arm
fixed 17 failures, preserved 43 previously passing cases on the four
faulty inputs and kept the correct control. The #220 rubric scored
10 PASS. The CLI replay of za969eb passed all 15 cases. The
[verifier](../R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/verify.py)
checked allocation, note integrity, phase order, outcomes and timings.
Findings, record and full Harness checks passed. Zero registered inputs
changed. All six results remained CURRENT with stored PASS. No solver ran.

## Risks

Isolation was procedural on a shared machine. The coordinator knew the
labels. With one pair per variant, separate the randomized comparison
from historical differences in turn structure and example visibility.
Keep correction rates undefined when no initial diagnosis needs revision.

## Decision and Result

Decision: keep. Retain the delayed release and evidence in R&D without
changing shared workflows. All ten diagnoses were correct from source
and contract alone. No verdict changed. The tool confirmed all four
failures and their repairs. It remains unclear whether feedback could
correct a mistaken diagnosis. After assignment B used 8.9% more total
tokens and took 20.73 seconds longer on average. For a future study
consider behavior that depends on runtime configuration.
