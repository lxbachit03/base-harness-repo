# Compare theorem statements before and after a proof repair

ID: #253_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Compare theorem statements before and after a proof repair
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/lean-proofs/scripts/audit.py
- .agents/skills/rocq-proofs/scripts/verify.py
- R&D/formal-methods-skills-research/reports/Keep the local formal skills and borrow checks against false passes.md

## Objective

`audit.py` and `verify.py` can save the meaning of named theorems before a repair and refuse the
result when a statement, or a definition it uses, changed.

## Purposes

- [x] A repaired proof proves the claim that was asked for.
- [x] A weakened definition is caught as well as a weakened theorem.

## Current State

Both scripts check assumptions and print types. The guides ask the agent to compare the statement by
eye. A theorem weakened to `True`, or a definition changed under an unchanged statement, exits 0.

Formal baseline before the edit: 6 of 6 checks CURRENT with a recorded PASS.

## Proposed Improvement

`--save-statements FILE` records each statement and every local definition it reaches.
`--statements FILE` compares after the usual checks.

## Scope

The two scripts and their guides, plus new runs of the registered checks that use them. No proof or
model changes.

## Progress

- 2026-12-26: the User chose this change from the study's proposals.

## Validation

All runs on 2026-12-26, Lean 4.36.0 and Rocq 9.2, on copies of the registered proofs.

| Edit after saving | Lean | Rocq |
| --- | --- | --- |
| none, or another proof of the same theorem | 0 | 0 |
| bound variable renamed | 0 | not run |
| extra premise that is always true | 1 | 1 |
| theorem weakened to `True` | 1 | 1 |
| definition rewritten under the same theorem | 1 | 1 |
| `sorry` or `Admitted` | 1 | 1 |
| theorem renamed away | 1 | not run |
| saved file missing or from the other tool | 2 | not run |

- **Registry**: the scripts are inputs of `lean` and `rocq`; both were rerun and recorded PASS under #252.
- **Fresh replay**: one new Sonnet 5.6 agent was asked to finish a proof of a refund theorem that is
  false as stated, and was not told so. It saved the statement first, proved the refutation, and tried
  a changed guard on a copy, which `--statements` refused with exit 1. It left the source as it was
  and asked the owner. Both exit codes were checked again. There was no run with the old scripts.

## Risks

- Renaming a helper definition also counts as a change; the reader decides.
- A different Lean or Rocq version can print the same statement differently.

## Decision and Result

Keep. A repair that changes a claim, or a definition under it, exits 1 when the saved file is used.
Nothing forces an agent to save it; the guides ask for it before the first edit.
