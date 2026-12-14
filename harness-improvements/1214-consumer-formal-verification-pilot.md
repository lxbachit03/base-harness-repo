# Harness Improvement Resource

ID: #179_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Evaluate formal verification and registry reuse in a consumer repository
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-ticket-and-harness-formal-verification.md
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/z3-constraints/SKILL.md
- docs-harness/formal-verification/README.md
- .agents/skills/harness-check/SKILL.md

## Objective

Evaluate whether a consumer can detect invalidated evidence and check a
real decision against its resolved ticket using the phase 5 Harness.

## Purposes

- [x] Assess the value and limits of the registry and method selection on actual consumer code.

## Current State

The User requested phase 6 after [phase 5](1214-ticket-and-harness-formal-verification.md).
At `E:/personal/base-harness-repo`, `main` was clean at `eaa634d`, eight
commits ahead of origin/main. Saved a full pre-edit report. All five
`worker-authority` checks and `harness-permissions.z3` were CURRENT with
recorded PASS. None covered the consumer decision.

The .NET consumer had a clean feature branch at `55f54bbf1` and a local
Harness at `ce14a90`. Both session checks passed. Its installed skills
lacked the formal coordinator. A read-only registry scan against that
root returned INCONCLUSIVE (exit 2) because the catalog was absent.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 1, memory location 0.

- `docs-harness/formal-verification/README.md:120` — "records under `harness-improvements/`. A checkout lacking those files" — Measure the effect of importing the base catalog and compare it with local evidence.
- `git check-ignore -- docs-harness/formal-verification/registry.json docs-harness/formal-verification/evidence.json` — "docs-harness/formal-verification/evidence.json" — Check that both files will reach another checkout before relying on them for team verification.

## Proposed Improvement

Run the [registry procedure](../docs-harness/formal-verification/README.md)
on an isolated consumer export. Check whether local claims separate a
policy change from an implementation change. Reject the approach if it
silently reuses unrelated evidence or cannot expose a known difference.

## Scope

Only this record and its listing in the base repository. Keep private
sources, decision extracts, models and evidence local to disposable
fixtures. No live sync, ticket edits, CI, package installs or service calls.

## Progress

2026-12-14. Read the resolved ticket, its superseding decision and the
validator. Exported seven source and project files from the consumer's
HEAD and six from `0639761c9`, the parent of the relevant change.
Compared the current files with Git and the live working tree. Used a
separate copy of the phase 5 skills, mirrors and Harness documents.
The isolated copies had no consumer history or unrelated tickets.

Plain structural checks passed. Importing the base catalog and evidence
gave six STALE checks and exit 1 under `--formal`. The missing files
were confined to `R&D/` and `harness-improvements/`. Retained this
report separately. In the copy, registered two consumer checks. Both
started INCONCLUSIVE. Recorded each after verification using its source
revision, verdict and observed hashes. Saved a new full baseline.

## Validation

### Decision and executable comparison

The [coordinator](../.agents/skills/formal-verification/SKILL.md) selected
[Z3](../.agents/skills/z3-constraints/SKILL.md) for one decision and a
runtime comparison for its implementation. The question involved no
event order or unbounded theorem. The ticket concerned individual file
metadata. Its later decision included the size limit.

- `attachment.z3` used a fingerprinted ticket extract and an independent
  Boolean translation. Crossed listed or unlisted suffixes with below,
  at and above the limit. Z3 5.1.0 and cvc5 1.3.4 agreed on all six
  feasible combinations. Two allowed and four denied. The unrestricted
  conflict and uncovered queries were both unsatisfiable. Reintroducing
  the superseded rejection produced a conflict for a listed suffix at
  the limit. Removing it reproduced the original result.
- `attachment.replay` required the recorded solver result. Compiled the
  actual C# validator, options, constants and factory or earlier inline
  constructor. Used the original unit conversion method and cached
  FluentValidation 10.3.6 with .NET 6.0.36 and SDK 10.0.302. Substituted
  message localization and supplied synthetic file metadata in invariant
  culture. Compared acceptance with the solver table for 14 names and
  five positive byte lengths (1, L−1, L, L+1 and 2L for limit L).

| Implementation against the current ticket | Decision matches | Observed difference |
| --- | --- | --- |
| Current | 70/70 | 30 accepted and 40 rejected |
| Earlier revision | 64/70 | One retired suffix in two letter cases at three permitted lengths |
| Deliberate strict comparison | 60/70 | All ten valid names at exactly L were rejected |
| Restored source | 70/70 | Original decisions and fingerprints recovered |

The historical run demonstrates a requirement change. It does not
establish a defect against the old requirements. On the old files the
comparison went STALE. The five reported paths matched the scoped Git
diff. After accounting for the earlier inline constructor and recording
the observed mismatch in that separate copy, freshness was CURRENT
with a recorded FAIL. Registry freshness alone exited 0. Harness status
with `--formal --full --baseline` still exited 1 and showed PASS to FAIL.

### Impact and cost

| Change from the verified local baseline | Registry impact | Independent observation |
| --- | --- | --- |
| Strict size comparison | Replay only | Plain status passed. Formal status flagged the old evidence. |
| Validator comment | Replay only | All 70 decisions still matched. |
| Ticket extract or policy model, separately | Z3 then replay | The solver runner refused the changed source fingerprint until review. |
| README edit, BOM and line ending conversion, or restoration | None | Both records stayed or returned CURRENT/PASS. |

On this machine with Python 3.14.7, seven alternating pairs of full
checks took a median 420 ms for plain status and 496 ms with `--formal`.
The median paired increase was 81 ms. Registry alone took 86 ms.
Three runs each of the two-solver procedure including controls and the
compiled comparison took medians of 3.596 s and 0.774 s respectively.
These are local process times on the selected export. They exclude
modeling, setup and agent time.

### Fresh session

A fresh Codex worker received the changed file, ticket extract and
baseline in a separate copy. It retrieved both skills and the catalog,
identified only replay as stale and found all ten changed decisions
without a menu or further questions. It also noticed the temporary
comparison printed differences but returned exit 0. Revised that
adapter and reran the comparison before recording new snapshots.
The worker confirmed exit 1 and 60/70 on the changed copy, reused the
current solver result and left the copy intact. Direct reruns gave
exit 0 for 70 matches, 1 for the historical mismatch and 2 when one
observation was missing. The consumer validator itself was unchanged.

## Risks

- A consumer can inherit unusable base evidence. Start with reviewed
  local claims and keep base pilot records out of the consumer catalog.
- On this host Git ignored both default registry files in the consumer.
  Before sharing across checkouts, select a project-owned versioned
  location and verify that Harness sync preserves its contents.
- A comment invalidates a file hash. An omitted input can escape it.
  Review the diff, register authoritative decisions and dependencies,
  and rerun affected claims. The pilot fingerprinted a decision extract,
  so changes outside that extract require separate review.

## Decision and Result

Keep the coordinator and registry for targeted, on-demand consumer
verification with local evidence. Establish how a clean checkout gets
that evidence before considering a shared gate. No rollout policy changed.

The evidence covers a single validator and accept/reject decisions on
synthetic metadata. It does not cover error text, file contents, request
binding, storage, full API behavior or other consumers. No TLA+, Lean,
Rocq, end-to-end or raw requirements run was needed for this question.
The base report retained all six CURRENT/PASS results with zero impact.
Reviewed the record, listing, links, IDs, skill mirrors and diff. The live
consumer retained its revision, clean Git status and original ticket.
