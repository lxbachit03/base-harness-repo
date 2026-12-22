# Harness Improvement Resource

ID: #230_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Assess release readiness and close the runtime verification series
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-runtime-consumer-rehearsal.md
- .agents/skills/improve-harness/SKILL.md
- docs-harness/runtime-verification/README.md

## Objective

Close the User's #226–#230 series with a scoped release decision for
Base and a separate assessment of Consumer readiness.

## Purposes

- [x] Give the maintainer an auditable stopping point and separate follow-up planning from release authority.

## Current State

Base E:/personal/base-harness-repo on main, a2f9e1d plus local work through
#229. Preserve unrelated #219 and consumer-handoffs. The pre-edit full
check passed. A separate Registry baseline covers worker-authority.tla,
.z3, .lean, .rocq, .replay and harness-permissions.z3. All six are CURRENT
with recorded PASS. None proves this change. Use direct checks.

The User set #230 as the final improvement. The scoped Consumer pilot
left historical drift and a ticket guide conflict. The local history
diverged from the remote after 2.1.0 and includes different records
with the same numeric sequences. This calls for a release decision.

Navigation 1, checks 0, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `docs-harness/templates/README.md:79` — "existing ID or overwrite a colliding file; resolve ambiguous collisions with" — Map duplicate identities to both histories before evaluating a release.

## Proposed Improvement

Collect results and limits in R&D. Have an independent fresh reviewer
evaluate the proposed boundary against a clean local export, Consumer
evidence and both branches. Keep the summary only if it distinguishes
working behavior from release readiness.

## Scope

Base assessment and requested follow-up planning only. Exclude #219
and consumer-handoffs from the proposed release set. Do not change IDs,
merge histories, publish, tag, push, update a Consumer or start another
improvement. The User requested a commit through #225 only.

## Progress

- 2026-12-22. Scope and replay criteria set before intervention.
- Wrote the [R&D assessment](../R&D/lauren-software-factory-research/runtime-verification-rollout.md)
  and the [separate proposal](../R&D/lauren-software-factory-research/base-history-reconciliation.md).
  Routed [active plan #231](../docs-harness/plans/active/1222-reconcile-base-histories.md).
  This supporting plan is outside the improvement series.

## Validation

Verify a candidate export, protocol and mirrors, baseline impact, the
independent outcomes and the branch comparison. Require a fresh reviewer
to separate local, remote and Consumer evidence, explain the disposition
and preserve all files. Retain any coverage gaps.


Local candidate built from a Git archive of a2f9e1d with the selected
working files and only #226–#230 added to the improvement list. Excluded
the #219 changes and consumer-handoffs. Full check passed for the export
with 230 unique IDs (219 absent), 40 mirrored skills and 303 files.
The working tree includes #219 and has 231 unique resources with the
active plan. The before/after Registry comparison found zero affected
checks. All six stayed CURRENT with recorded PASS, without solver reruns.
Rechecked both SQLite outcomes and drift on the final CLI. A minimal
copy missed the sample ticket PDF. Restoring that fixture cleared all
link findings without editing the source.

Read-only remote lookup confirmed b801fa7. Git counted 14 local and
3 remote commits since c5ce828. A disposable union of both catalogs
reproduced exactly three full ID collisions using the identity checker.
The working tree and both branch histories were preserved.

One independent Astra 6.3 low reviewer read the scoped export and
ran the Harness check with formal status. It distinguished the local
pass from the duplicate IDs, Consumer drift, limited application coverage
and open ticket-guide conflict. It noted this record awaited its replay.
The coordinator then confirmed zero new Consumer findings by comparing
the actual 167 and 166 item sets, verified both Git tips, and rechecked
Registry impact. The reviewer had aggregate data only. Export hashes
stayed identical, with no repeated question or observed decision error.

The final Base INDEX merge preview included the link to Base plan #231
even though the plan file stays private to Base. Keeping the Consumer
plan list and omitting that Base-only link reproduced the exact INDEX
hash tested in #229. The merge still needs human review for real use.

## Risks

One checkout can be clean while the union has duplicate records.
Compare the actual identities and simulate the union outside Git. Keep
the live refs and document a separate reconciliation plan.

## Decision and Result

Decision: keep. Close the improvement series at #230 and keep the
on-demand tool and both routes. Hold publication and live Consumer
adoption. Reconciliation is a planning item only. No version change,
branch integration, tag, push or Consumer update was performed.
