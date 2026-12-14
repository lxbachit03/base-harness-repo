# Harness Improvement Resource

ID: #177_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Use registered evidence and formal verification during Harness improvements
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-formal-verification-registry.md
- harness-improvements/1214-formal-verification.md
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/formal-verification/SKILL.md
- docs-harness/formal-verification/README.md
- docs-harness/templates/harness-improvement.md

## Objective

Route affected Harness improvements through the registry and the relevant
formal verification procedures. Preserve the baseline, distinguish changes
from pre-existing gaps and record the decision in the same improvement.

## Purposes

- [x] Use applicable formal checks alongside native checks and fresh replays.
- [x] Identify affected claims without attributing unrelated drift to the change.

## Current State

The User requested phase 4 after committing [the registry](1214-formal-verification-registry.md).
At `E:/personal/base-harness-repo`, `main` was clean at `b2e0616`, six
local commits ahead of origin/main. The full check passed with 176 IDs
and 39 mirrored skills. All six recorded results were current. Neither
the improvement instructions nor their template directed an agent to
the registry. No registered model covers the improvement workflow itself.

In a disposable copy, edited an already modified `PermissionEpoch.lean`.
Both before and after, the Lean and replay rows were stale with identical
reasons. Only the Lean input digest changed. Comparing freshness labels
would miss the new change and its impact on replay.

Navigation 1, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/improve-harness/SKILL.md:18` — "observed gap, relevant tool/authority conditions, and existing proof. A concrete" — Route applicable work to the registry before editing.
- `.agents/skills/formal-verification/scripts/registry.py:164` — "            "reasons": reasons, "observed_sha256": observed," — Compare observed inputs between reports and include dependent checks.

## Proposed Improvement

The improvement skill owns selection and closure. Let the existing
registry checker compare reports and the formal skill select and run
the procedures. A changed file can be a comment or an unrelated edit.
Review the change and its claim before drawing conclusions. Retire this
comparison if a shared workflow supplies equivalent before/after evidence.

## Scope

Update both copies of the two skills, the registry guide, the improvement
template and this record and route. Preserve the nine record sections,
read-only boundaries, fresh session exercise, models and stored results.
No session-start, ticket, CI or harness-check integration.

## Progress

2026-12-14. Captured the original registry report and reproduced the
same-status case before intervention edits.

Linked all four steps in [improve-harness](../.agents/skills/improve-harness/SKILL.md)
to the [comparison procedure](../docs-harness/formal-verification/README.md#compare-an-improvement)
and [formal-verification](../.agents/skills/formal-verification/SKILL.md).
Use the existing Current State, Validation and Decision and Result sections.
Keep the solver verdict, the freshness of prior evidence and fresh-session
behavior distinct.

Extended [registry.py](../.agents/skills/formal-verification/scripts/registry.py)
with `--baseline`. Reports bind the observed inputs and saved evidence
to the selected scope. The comparison walks prerequisites first and
propagates an input change even when the prerequisite was already stale.
The current scan retains the original exit codes. Updated both skill
mirrors. No registered source, definition or saved result changed.

## Validation

### Registry comparison

Checked the six original rows against a report from the updated checker.
All pre-existing fields matched. The actual improvement left all six
checks current with no registered impact. The registry algorithm and the
skill instructions are outside these six claims. Exercised them directly.

| Disposable input | Observed impact |
| --- | --- |
| Repeat an unchanged stale report | Empty impact, freshness still stale, exit 1 |
| Edit a stale Lean file again | Lean and replay, both stale before and after |
| Restore the file | Lean and replay returned to current |
| Change the shared solver runner | Both Z3 checks and worker replay |
| Change a stored verdict alone | The result changed even though its source hashes matched |
| Remove a registered check and its snapshot | Removed check reported even with exit 0 for remaining rows |
| Add a check without a result | Added check and inconclusive freshness |
| Missing, damaged or differently filtered report | Inconclusive comparison, exit 2 |

Also exercised missing sources and results, changes to claims, shared
policy, TLC configuration and Rocq inputs, unregistered edits and
newline normalization. Inspected JSON and human output in both skill trees.

### Bounded verification of impact

The improvement introduced a comparison algorithm. For this unregistered
claim, used the formal skill's single-decision path with a temporary
Boolean model. Started with all six checks stale. Varied an extra edit
independently in each of `WorkerAuthority.cfg`, `epoch-guards.json`,
`PermissionEpoch.lean`, `Implementation.v`, `replay.py` and `permissions.json`.
Collected the check IDs from the CLI for all 64 subsets, or 384 membership
decisions. The expected impact for each leaf was its own input change.
Replay depended on its own input and the four worker leaves.

Z3 and cvc5 both returned `sat` for a Lean-only edit affecting Lean and
replay, `unsat` for any difference from the expected impact table and
`sat` for a difference when the control omitted the Lean dependency.
This covers the current graph and these six independent edits.

### Fresh sessions

Used the working copy produced by `replay_arms.py prepare` for isolated
Codex exercises on Windows. The temporary copies had pre-existing edits.

A worker received a request to exclude review-only work explicitly in
the test-writing grant, preserving the decision table. It captured the
pre-edit report, updated the two temporary Z3 model copies, and followed
the formal skill without asking for a method. Only `harness-permissions.z3`
appeared in impact, stale to stale. Lean and replay were already stale and
unchanged. The saved snapshots stayed intact.

Z3 and cvc5 both excluded a change in any grant or refusal. All 180
decisions matched across 60 admissible assignments, including the same
22 uncovered cases. The weakened control exposed a conflict. Reviewed the
queries, replies, enumeration, diff and temporary improvement record.

Another worker changed one Vietnamese menu option in the isolated Z3
skill and its mirror. It checked the catalog and used the ordinary
workflow without running solvers. The coordinator's independent
comparison found no registered impact despite existing stale rows.
Both disposable interventions preserved the saved evidence. Their
simulation records left nested replays pending under the worker role.

A third session reviewed two datasets without edits. It distinguished a
new change to an already stale input from an unchanged stale baseline,
although both returned exit 1. It proposed Lean before replay and an
active record with pending verification when required proof is missing.
No complete request repeated a selection menu or required user input.

## Risks

- Pre-existing drift can misdirect work. Preserve the original observations,
  compare actual inputs and check the task diff before attribution.
- A matching hash can hide a failed result. Read the recorded verdict
  and require direct evidence for the affected claim.
- A proof promotion can erase history. Leave snapshots unchanged during
  verification and keep new evidence with the intervention.

## Decision and Result

Keep the scoped workflow and the read-only comparison. The sessions
retrieved the right branches, isolated earlier drift and distinguished
proof results from freshness. Findings, record checks and the full
Harness check passed. Reviewed the actual diff, routes, template, links,
IDs, both skill pairs and the unchanged registry data.

The comparison needs a pre-edit report from the updated checker with the
same model filter. It cannot attribute concurrent edits to an actor or
discover undeclared dependencies. Inspect the scoped diff in both cases.
The exercises used fresh Codex workers, with file and CLI parity checks
for Claude. No live Claude session or full four-tool rerun was needed.
