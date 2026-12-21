# Harness Improvement Resource

ID: #221_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare medium and max effort on blind YGZ inventory repairs
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- harness-improvements/1221-ygz-inventory-repair-feedback.md
- R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/README.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's requested #220 comparison again with Astra 6.3 at medium
effort. Compare participants with and without runtime evidence and match
each result to the previous max-effort version of the same task.

## Purposes

- [x] Measure detection, correction, repair, regressions and false alarms under the same blind conditions.
- [x] Compare usage and elapsed time at each effort within both tool conditions.

## Current State

Base E:/personal/base-harness-repo on main at 4f911b0, nine ahead and
three behind origin/main. Unrelated #219, Claude mod files and Consumer
handoffs remain untouched. YGZ is clean at detached b144931. Five
worker-authority checks and harness-permissions.z3 are CURRENT with stored
PASS. None covers these inventory claims. In #220 at max effort, both
arms identified and repaired all four faults, preserved the control
and had no incorrect initial diagnoses.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1221-ygz-inventory-repair-feedback.md:117` — "concrete evidence but no extra detection or repair in this sample." — Repeat the blind comparison at medium effort and compare matched cases with #220.

## Proposed Improvement

Reuse the frozen #220 inputs. Feedback might help at medium effort even
if it did not change max-effort diagnoses. Keep outcomes separate from
timings and do not assume a cost saving.

## Scope

This record, its index entry, `R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/`
and disposable local copies. No changes to #220, YGZ or shared workflows.

## Progress

2026-12-21. Committed #220 as 4f911b0 after auditing its ten results.
Froze the [replication protocol](../R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/protocol.md)
and [input manifest](../R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/lock.json)
before dispatch. Manifest SHA-256
`e18f9652f02812efeb5c88fb312581f5e2ed2a20e6da13bfa83b3e67e3eb770e`.
Ten new sessions used the original prompt, 600-second limit, three
allowed checks and the same five variants in the original order. The
startup files came from ed7862f. Each workspace matched the corresponding
#220 input hash. Each pair shared 451 files. Only B received database.py.

The first grading attempt stopped during preparation because the reused
grader expected hidden.json in the new directory. Copied the original
file byte for byte, added a digest check and restarted grading in a new
directory. No application outcome existed for the stopped attempt.
No participant was replaced or given the withheld data.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/README.md)
links the notes, submitted diffs and recorded executions. The host
reported gpt-6.3-astra at medium on all ten sessions. All retrieved
the ticket and submitted three notes in order. Reviewed the commands,
note timestamps, digests, fault mechanisms and final edits. No repeated
questions, out-of-scope changes, command errors or missing submissions.
Only B had runtime access, and all five B sessions exercised it and
retrieved results. A and B made nine checks each.

Applied every diff to clean sources and verified dependency and final
source hashes. Ran the original withheld workloads on fresh local
MongoDB instances. Observed 620 deliveries and 100 process stops across
ten submissions. Both arms repaired four faults, recovered 17 failing
cases, preserved 43 previously passing cases and kept the correct
control. Each passed 75/75 cases. The #220 rubric returned 10 PASS.
The offline [verifier](../R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/verify.py)
recomputed the grades and the [paired comparison](../R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/comparison.json).
An extra CLI replay of m6c3748 passed all 15 cases. Findings, record
and full Harness checks passed. Zero Registry inputs changed from
baseline. All six stored results stayed CURRENT and PASS. No solver ran.

## Risks

One session per condition, visible example inputs, nonconcurrent
historical reference, shared host load and cache effects limit inference.
The coordinator knew the assignments. The second pair started 88
seconds apart. Timing starts at each session's own launch. Token counts
measure usage and cannot establish monetary savings or equivalence.

## Decision and Result

Decision: keep. Retain the experiment in R&D. No change to shared skills
or defaults. Medium matched the observed correctness of max with 54.6%
fewer total tokens to submission across ten runs. At medium, adding
runtime evidence increased total tokens by 5.9% and elapsed time by
23.42 seconds on average. All initial diagnoses were correct. The trial
shows how the tool confirms behavior, but cannot measure correction of
a mistaken initial diagnosis.
