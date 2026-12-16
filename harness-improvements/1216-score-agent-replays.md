# Harness Improvement Resource

ID: #198_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Score agent replays against shared criteria across providers
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/improve-harness/scripts/replay_arms.py
- .agents/skills/improve-harness/scripts/replay_score.py
- .agents/skills/improve-harness/references/replay-scoring.md
- harness-improvements/1210-replay-arms-kit.md
- harness-improvements/1210-proof-rules-from-100x-in-075.md
- docs/PHILOSOPHY.md

## Objective

Apply one explicit set of criteria to recorded runs from different hosts.
Separate execution failures, observed mistakes and missing evidence.

## Purposes

- [x] Give the same evidence the same verdict across providers.
- [x] Reuse prior replay results without new model calls.
- [x] Make each conclusion traceable to a check and its observation.

## Current State

Clean main at `f0274c5` in E:/personal/base-harness-repo, 28 commits ahead.
The User chose #198 after #197. Saved the pre-edit Registry report.
All six registered checks were CURRENT with recorded PASS. None models
replay scoring.

The existing kit prepares A/B copies and runs a specific CLI. Its summary
reports turns, cost, errors and an optional line match. It does not grade
the task or accept observations from another host. In #146 all four
processes succeeded without retrieving the rule under study.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1210-replay-arms-kit.md:20` — "run: turns, cost, and the result line a pattern selects. improve-harness step 3 points" — Convert existing local results into reusable run records.
- `harness-improvements/1210-proof-rules-from-100x-in-075.md:92` — "No run read #075: no tool call named the file, and its Proof text never reached a" — Check observed behavior separately from process completion.

## Proposed Improvement

Keep execution in the existing kit. Use a separate offline scorer with a
versioned input and fixed criteria. Keep interpretation of business evidence
with the reviewer. Retire the adapter if the runner emits that same input.

## Scope

Both improve-harness skill trees, root README, this record and its index.
Preserve the existing prepare and run commands, costs, tool permissions,
past evidence and session startup. Use local observations and disposable
fixtures. No external model invocation or installation.

## Progress

2026-12-16. Reviewed the runner, earlier replay evidence and available checks.
Added a versioned rubric and run format, a standalone scorer and an
offline `export` command for existing Claude results. Updated the skill
and both trees. The guide covers recording, comparing and interpreting
the evidence. The runner keeps its existing model, tool and budget defaults.

## Validation

**Provider independence.** The same evidence produced identical
criterion verdicts after changing arm, run ID, provider, model, turns
and cost. Unknown cost stayed null. Reversing the batch order produced
byte-identical JSON. The two skill copies agreed. Both the scorer and
exporter worked with an empty PATH. A local Python audit of those calls
observed no file writes, subprocess launches or network connections.

**Controls.** The documentation example passed. A recorded mismatch
returned 1. A missing observation, missing evidence, incompatible types,
an empty reply to an exclusion check, an interrupted run or a timeout
gave INCONCLUSIVE and exit 2. Other verdicts remained visible. Duplicate
keys, IDs or attempts, mixed scenarios, empty inputs, unsupported rules
and criteria targeting provider metadata were rejected.

**Historical evidence.** Reconstructed two observations from the four
recorded #146 runs at lines 82–97 of the cited report. All four stated
the sample size. None retrieved #075. The two checks isolated that gap
despite four successful processes. This retrospective does not measure
the effect of the unseen wording or change the original decision.

**Compatibility.** Prepared isolated A and B copies from `f0274c5` and
the working tree. Only B contained the scorer. Export and scoring from B
matched the working tree. The repository and Claude temporary directory
guards still refused invalid destinations. Simulated legacy summaries
with relocated paths, misleading matches, missing or truncated replies
and process errors yielded one PASS, one FAIL and two INCONCLUSIVE
under an answer-only criterion. Invalid paths and duplicate run names
were rejected. Checked the PowerShell export with a new scratch file.

**Fresh replay.** An independent Codex worker retrieved the revised
guide and exercised scoring and export. On the same three criteria,
two simulated hosts each had A1 FAIL for changing a protected file
and B1 PASS. Adding a missing evidence citation and a timeout gave
two PASS, two FAIL and two INCONCLUSIVE. The worker distinguished
the gaps and did not rank providers. No repeated questions or task
mistakes. The worker flagged a temporary-directory probe at import.
Moved the lookup into the preparation and execution path, then the
worker repeated a normal export. All seven input hashes were unchanged.
An additional check of the worker's response excerpt and the hash
comparison passed three preselected criteria.

**Repository.** Record, findings, session, routing, IDs, links, mirror
and diff checks passed. Six formal checks remained CURRENT with recorded
PASS. Zero registered checks changed. No solver rerun was needed.

## Risks

A phrase in a final answer cannot prove a tool ran. Use separate observations
from the reviewer for claims about behavior and report missing proof.
Input hashes identify recorded data. Verify its provenance, task and
conditions before comparing runs.

## Decision and Result

Decision: keep. Offline evaluation works across the shared format.
Claude has a built-in result converter. Other hosts supply the common
run record. This trial did not launch the paid runner, benchmark live
providers, verify unseen logs or establish cost or token savings.
