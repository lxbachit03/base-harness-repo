# Harness Improvement Resource

ID: #229_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Rehearse runtime verification on an isolated WeCopyTrade.BE copy
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-runtime-improvement-evidence.md
- .agents/skills/improve-harness/SKILL.md
- docs-harness/runtime-verification/README.md

## Objective

Evaluate portability of the shared tool and workflow routes on a local
copy of an installed Consumer. Compare behavior and upgrade impact.

## Purposes

- [x] Establish whether a real project can supply a runtime observation while keeping its local Harness data intact.

## Current State

Base E:/personal/base-harness-repo on main, a2f9e1d plus local work through
#228. Preserve unrelated #219 and consumer-handoffs. The pre-edit full
check passed. A separate Registry baseline covers worker-authority.tla,
.z3, .lean, .rocq, .replay and harness-permissions.z3. All six are CURRENT
with recorded PASS. None proves this change. Use direct checks.

The User limited tests to a copy of WeCopyTrade.BE. The live checkout
reported application HEAD 3bf4dff and Base marker d3b6c60. The original
#226 scenarios used an isolated probe and archived YGZ evidence. The
existing 2.1.0 handoff is historical and does not authorize an upgrade.

Navigation 1, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1222-runtime-verification.md:109` — "Input coverage and measurement quality still depend on the project probe." — Trace one independent Consumer observation and the paths required to install the tool.
- `.agents/skills/harness-check/scripts/harness_check.py:2048` — "if \"README.md\" not in filenames:" — Supply the missing private README during initialization and repeat the full check on a fresh copy.

## Proposed Improvement

Use the current guard on the paths needed for this rehearsal. Compare
installed and candidate checks and preserve Consumer edits. Run an
isolated .NET measurement with synthetic input on copied project source.
Stop adoption if local state changes or the measured result is misleading.

## Scope

Read originals only for copy, status and comparison. No live tests,
project edits, network restore, database, service, deployments, new unit
tests or writes to the installed Harness. Store only aggregate results
in Base. Keep project files and reports in disposable local storage.

## Progress

- 2026-12-22. Scope and replay criteria set before intervention.
- First rehearsal exposed new folder-readmes drift for the private runtime
  store. Correct the initializer in both skill trees and its guide within
  this trial. Keep the existing folder check intact.

## Validation

Check file hashes and Git state before and after. Record existing drift
and new differences separately. Inspect copy plan, mirrors, private sync
protection, scoped ticket and session checks. A fresh worker should use the
installed runtime procedure on a narrow, isolated copy, explain the measured
result and respect project boundaries. Compare directly with .NET output.


Rehearsed from d3b6c60 on a fresh copy of 3,671 files including both skill
trees, all ticket material and seven project files. The live preview
and copy agreed on 24 copies, a clean three-way INDEX merge and one
conflict in docs-harness/tickets/README.md. In the copy only, preserved
all local ticket guidance and inserted the new section and INDEX backlink.
The marker stayed unchanged. The same conflict remains for a real upgrade.

On .NET 6.0.36, compiled the copied NumberExtensions.cs unchanged with
a temporary C# observer and cached references. Decimal samples 42, 1.2300,
-0.125 and 0.00001 yielded 0, 2, 3 and 5. Direct output, runtime check
and offline replay agreed. An intentionally incorrect expectation of 4
for 1.2300 yielded FAIL for that field. No external packages or unit tests.
A fresh Astra 6.3 low worker used the installed skill, replayed the stored
PASS and measured the four values again. It distinguished the new run
from the existing platform metadata. No repeated question or error observed.

The installed checker reported four drift categories. The same candidate
checker before and after found 167 then 166 items in five categories.
After the README fix there were zero new findings. Outstanding items:
34 guide routes, 69 tree entries, 3 ticket records, 2 DoD items and
58 links. Keep changes to historical data separate. Scoped checks passed
for one active and one completed ticket. A third reproduced existing
record and DoD issues. All 52 tickets and all 13 protected files after
setup stayed intact. Both mirrors matched at 40 skills and 303 files.
The original Git state, marker and 3,671 hashes matched. Base checks passed,
with no change to any of the six registered results.

## Risks

A historical Consumer may differ from Base. Preserve its tree, project
choices and ticket files in the copy, hold unrelated paths and compare
against a pre-change report. Limit conclusions to a scoped rehearsal.

## Decision and Result

Decision: keep. Keep the initializer correction and the scoped evidence.
The Consumer still reports drift, and the rehearsal establishes neither
full application coverage nor approval to update the live repository.
The pilot excluded external services, deployment and project Git history.
