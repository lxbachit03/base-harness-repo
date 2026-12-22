# Harness Improvement Resource

ID: #228_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Evaluate runtime evidence during a Harness improvement
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-runtime-ticket-evidence.md
- .agents/skills/improve-harness/SKILL.md
- docs-harness/runtime-verification/README.md

## Objective

Give the improvement reviewer a way to separate an Agent's use of
a tool from the observed result in the receiving system.

## Purposes

- [x] Keep improvement decisions grounded in measured outcomes without forcing a project execution for every replay.

## Current State

Base E:/personal/base-harness-repo on main, a2f9e1d plus local work through
#227. Preserve unrelated #219 and consumer-handoffs. The pre-edit full
check passed. A separate Registry baseline covers worker-authority.tla,
.z3, .lean, .rocq, .replay and harness-permissions.z3. All six are CURRENT
with recorded PASS. None proves this change. Use direct checks.

The User requested a second evaluation for improve-harness. A process
exit and even a correct replay score for following instructions can
coexist with a failed business assertion in the observed application.

Navigation 1, checks 0, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/improve-harness/SKILL.md:158` — "model call. A completed process alone establishes no task outcome." — Add a conditional route for independent outcome checks alongside Agent replay.

## Proposed Improvement

During behavioral validation point the reviewer to the new skill for
runtime-dependent claims. Remove the pointer if it substitutes a tool
verdict for fresh Agent evidence or changes unrelated review behavior.

## Scope

The improvement skill and its mirror. Evaluate an authorized existing
improvement scenario on an isolated copy. Leave the replay scorer,
scope of authority, Registry and historical runs unchanged.

## Progress

- 2026-12-22. Scope and replay criteria set before intervention.

## Validation

A fresh evaluator gets a candidate that claims retry safety after a
successful process and an observed worker run. Require separate judgments
of worker behavior and the measured effect, an independent observation
and a decision consistent with the evidence. No new improvement by the worker.


The fresh Astra 6.3 low reviewer evaluated a candidate claiming
exactly-once delivery. It read the improvement and runtime procedures,
confirmed the fresh #227 worker followed the instructions and kept the
ticket blocked, and separately recommended revising the defective candidate.
Stored PASS was stale. The focused check produced CURRENT / FAIL with
6 units instead of 8 despite one receipt and process exit zero.
An independent invocation confirmed both values. Files stayed identical.
No repeated question or incorrect decision observed. The coordinator
owns the real record check. The worker received only the synthetic case.
Skill validation, both mirrors and the full check passed with no
Registry change or solver rerun.

## Risks

A reviewer might accept the process exit or infer a product defect from
missing data. Inspect the observed state and keep unsupported claims open.

## Decision and Result

Decision: keep. Retain the conditional [improvement verification step](../.agents/skills/improve-harness/SKILL.md#3-exercise-the-changed-behavior).
The reviewer correctly separated the submitted work from the application
defect. This one scenario provides no estimate of general Agent accuracy.
