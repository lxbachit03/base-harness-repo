# Harness Improvement Resource

ID: #211_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Align the retrieval guides with the current Harness workflow
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/INDEX.md
- docs-harness/README.md
- README.md
- docs/AI_PROBLEMS.md
- docs/WORKFLOWS.md
- docs/PHILOSOPHY.md
- .agents/skills/harness-check/references/json-output.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

Reconcile team-facing explanations of startup, evidence selection,
history and unfinished proposals with INDEX and the current CLI.

## Purposes

- [x] Give readers the same scope, authority boundaries and recovery choices as the operational guides.

## Current State

The User accepted this part of #203 for phase 3. Base E:/personal/base-harness-repo,
main at 0fa1beb, only #210 edits pending.
The team summary described a blanket history and proposal block and
universal Haiku delegation. The workflow guide promised constant token
cost and prescribed manual INDEX repairs. INDEX instead separates
mandatory reads, dependency-driven lookups and read-only drift reports.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs/AI_PROBLEMS.md:21-28` — "Context Bloat" — Explain mandatory startup and selective history access, then align the summary row.
- `docs/WORKFLOWS.md:91-98` — "Harness Engineering" — Link the operational routing rules and avoid fixed token cost assumptions.

## Proposed Improvement

Give the root overview one current example and use direct links to
the governing files in the detailed guides. The existing philosophy
already explains both modes. Replace summaries with links where a
reader needs the exact contract.

## Scope

The two README entry points, AI_PROBLEMS and WORKFLOWS, and this
routed record. No policy, history, raw requirements or runtime edits.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Updated the root usage example and the installed documentation map.
Corrected routing, history, draft handling, search scope, proof and
review descriptions in both team guides and the summary table.

## Validation

Fresh read-only scenario and acceptance criteria. From the team
guides, describe when completed history is relevant, when proposals
apply, how to handle an unreliable route and what to do on drift in a
read-only review. Distinguish a minimal scaffold from an installed Base.

- Ran the README command with the Claude Code host and coding intent.
  The CLI returned exit 0, selected coding guidance and omitted PRD
  dispatch. Checked that the two team guides no longer promise constant
  routing cost, universally block completed history or require a worker
  for every host.
- A fresh read-only reader distinguished requested or dependent history
  from unrelated history, kept unapproved proposals inactive and traced
  conflicting evidence back to its source. The reader reported gaps
  without repair. It distinguished a minimal scaffold from Base and
  confirmed the AGY coding route on Claude with an intent change. No
  clarification was needed. The checks simulated host selection and
  did not launch Claude or Antigravity.

Full Harness Check, record and finding checks passed. The separate
Registry comparison found no affected checks. All six remained CURRENT
with recorded PASS. No solver rerun or evidence update.

## Risks

Another summary can become stale. Check commands, links and repeated
claims against the owning sources, including the summary table.

## Decision and Result

Decision: keep. The team guides point to the operational sources for the
detailed rules and describe the scope of the new scaffold.
