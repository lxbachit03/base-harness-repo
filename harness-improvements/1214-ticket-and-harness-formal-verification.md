# Harness Improvement Resource

ID: #178_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check formal evidence in Harness status reports and ticket acceptance
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-improve-harness-formal-verification.md
- .agents/skills/ticket-solving/SKILL.md
- docs-harness/tickets/README.md
- docs-harness/templates/ticket.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/formal-verification/SKILL.md
- docs-harness/formal-verification/README.md

## Objective

Connect authorized ticket solving to claim-level formal checks and add
a read-only formal evidence report to the Harness checker.

## Purposes

- [x] Relate verification results to ticket acceptance criteria while preserving intake and closure boundaries.
- [x] Distinguish old or failed evidence from a current recorded success in a Harness status request.

## Current State

The User requested phase 5 after [phase 4](1214-improve-harness-formal-verification.md).
At `E:/personal/base-harness-repo`, `main` was clean at `7fa9d29`, seven
commits ahead of origin/main. The structural check passed with 177 IDs
and 39 mirrored skills. Saved the Registry report before intervention
edits. All six checks across two groups were current with recorded PASS.
There were no active ticket records. The current catalog covers neither
the reporting code nor ticket lifecycle instructions.

Navigation 1, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/ticket-solving/SKILL.md:35` — "2. Establish acceptance proof, inherited task authority, and current state." — Connect relevant criteria to registry inputs and the formal skill when solving.
- `python -I .agents/skills/harness-check/scripts/harness_check.py --formal` — "harness_check.py: error: unrecognized arguments: --formal" — Add optional evidence reporting through the existing registry checker.

## Proposed Improvement

Use the registry's own report and dependency order for both workflows.
The ticket guide owns acceptance and evidence placement. The formal
skill owns method selection. Harness status reports existing evidence
without launching a solver. Keep ordinary checks lightweight and remove
the integration if it duplicates a future shared reporting workflow.

## Scope

The three skills and their Claude mirrors, ticket guide and template,
registry guide, this record and its listing. No real ticket changes,
new models, evidence updates, session-start changes, CI or consumer rollout.

## Progress

2026-12-14. Inspected the lifecycle, read-only boundary, existing CLI
and phase 4 comparison before changing the owners.

Linked the [ticket skill](../.agents/skills/ticket-solving/SKILL.md)
to the registry at solve time and to the formal skill for affected
claims. The [ticket guide](../docs-harness/tickets/README.md#formal-evidence-when-solving)
and template use the existing Validation section. Preserved the original
intake steps, DoD authority and active-to-completed boundary.

Added [optional formal rows](../docs-harness/formal-verification/README.md#harness-status)
to the existing Harness checker. It calls its sibling registry in JSON
mode with the requested root as data. It does not execute code from the
alternate root, invoke solvers or promote evidence. The two workflows
share the same comparison and keep status separate from acceptance.

The first missing-baseline run hid the current evidence. Revised the
checker to retry status alone and report the comparison error separately.
A fresh review also found that a recorded failure could appear as only
`CURRENT -> CURRENT` in the impact row. Added the verdict transition and
documented the combined flags. Mirrored all three skills.

## Validation

### Status checks

On the same inputs, default output, `--quick` and `--quick --session
--model gpt-6` each matched the previous script byte for byte. A malformed
registry left ordinary and quick checks unaffected. The new options
reject combinations that would silently skip a requested check.

In a disposable copy, exercised summary and full output, current failures,
missing results, stale inputs with and without additional changes,
invalid JSON, missing evidence, absent baselines and restoration.
The final inventory of 1,207 files matched the original one.

For the unregistered exit-code rule, varied two independent results over
current success, current failure, stale, current inconclusive verdict and
missing snapshot. Ran the CLI on all 25 combinations. Z3 and cvc5 each
returned `unsat` for any discrepancy with the specified precedence.
Both returned `sat` for a mixed failure and missing snapshot with exit 2
and detected the negative control that ignored a current failure.

### Fresh Codex exercises

- Intake only. A worker recorded DEMO-52 and both source criteria,
  left them open at intake and stopped. No registry, solver, implementation
  or decision file was needed during intake.
- Missing required proof. A separate session resumed a copy of DEMO-52.
  The scenario required a fresh TLC run with a particular missing JAR.
  The worker kept AC1 inconclusive despite a current historical PASS,
  recorded required item U1 and kept the ticket blocked in active.
  It independently completed AC2 with Z3, cvc5 and a temporary ledger.
  The worker lost workspace credits before its final message. Reviewed
  the written ticket, decision and DoD, verified the workspace and repeated
  the checks directly. The TLC runner exited 2 before Java. Both solvers
  rejected the relabeled A and allowed B. SQLite kept both rows unchanged
  on rejection and accepted only B.
- Solving. For DEMO-51 a worker made the review-only exclusion explicit
  in a temporary Z3 model. Only `harness-permissions.z3` changed from
  current to stale. Earlier Lean and replay drift stayed outside scope.
  Both solvers excluded differences and new conflicts. All 180 decisions
  on 60 admissible inputs matched, including the 22 uncovered decisions.
  The worker recorded the evidence per criterion, preserved snapshots
  and left the resolved ticket in active for review.
- Status only. A fresh session inspected the six results with
  `--formal --full --baseline`. It distinguished two stale rows and one
  current recorded failure from three current successes. The follow-up
  saw `PASS -> FAIL` on a current input. A missing baseline gave exit 2
  while retaining the current rows and their evidence references.

## Risks

- Stale evidence outside a ticket can block independent work. Compare
  against the ticket's own baseline and map findings to actual criteria.
- A current fingerprint can accompany a failure. Report the stored verdict
  separately and keep actual verification in the solving workflow.

## Decision and Result

Keep the two integrations. The ticket workflow distinguished intake,
successful resolution, and a missing proof. The status workflow reported
freshness, verdicts and changes without running proof tools. Reviewed the
ticket copies, CLI output, scope, skills, template, metadata, links,
mirror and diff. Both ordinary and formal checks passed. The primary
checkout retained all six current recorded results with no input impact.

All ticket scenarios used disposable copies. No real ticket, permission
or evidence snapshot changed. The fresh sessions used Codex. Checked
Claude file parity and CLI output without launching a Claude session.
No complete four-tool rerun, CI deployment or consumer rollout was needed.
