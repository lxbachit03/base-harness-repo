# Harness Improvement Resource

ID: #200_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Rehearse a Harness upgrade with an existing consumer (roadmap 205)
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/harness-retro/LOOP.md
- .agents/skills/harness-retro/scripts/sync_guard.py
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/tickets/README.md
- harness-improvements/1216-plan-harness-sync.md
- harness-improvements/1216-check-prd-ac-dod.md
- harness-improvements/1216-harness-check-json.md

## Objective

Determine which checks can be used on an existing Consumer Repo, which
conflicts require a decision and which issues predate the upgrade.
Rehearse the change in a disposable copy and verify the original.

## Purposes

- [x] Verify a real installation without changing its application or personal data.
- [x] Separate old records, checker compatibility gaps and actual sync regressions.
- [x] Establish a repeatable readiness check before adopting the new tools.

## Current State

Clean main at `53f06b9` in E:/personal/base-harness-repo, 30 commits
ahead. The User selected roadmap 205, authorized only read-only checks
on the working consumer and limited writes to a local rehearsal copy.
The Base Registry had six CURRENT results with recorded PASS. No personal
Registry was installed in the selected checkout.

The previous consumer marker was `ce14a90`. Its own quick check passed.
Its full check flagged nine missing folder guides. The candidate also
reported issues in metadata, DoD, PRD and record linkage. The preview
at the start of this step proposed 107 copies and 37 backups. Two
overlaps affected the project INDEX and the ticket guide. Preserve
the local tree, ticket history, policy, evidence and Git state.

Navigation 0, checks 4, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1216-plan-harness-sync.md:122` — "planning and protection only. No live consumer was synced or backed up." — Apply the candidate plan in an isolated consumer copy and compare protected inputs.
- `harness-improvements/1216-check-prd-ac-dod.md:120` — "business interpretation or evaluate reports from a live consumer." — Check existing report shapes and classify coverage gaps without assuming completion.
- `docs-harness/tickets/README.md:119` — "generator, and status in its manifest. Shared batch artifacts live in the" — Identify a shared PRD source and check the batch before attributing its questions.
- `docs-harness/templates/ticket-docs-README.md:18` — "List every file or folder under this `docs/` directory except this README" — Match the inventory heading regardless of capitalization and keep validating the rows.

## Proposed Improvement

Compare the installed and candidate checkers on identical content. Verify
the planned delta and run the new tools in the copy. Correct reproducible
checker defects at the Base owner. Keep the evidence aggregate and the
project details private. Retain the changes only if the same checker
shows no new drift after a reviewed merge and still catches real gaps.

## Scope

Base guidance, affected tooling, this record and its index. Local evidence
stays outside both repositories. No write, Git staging, commit, Registry
setup, hook installation, deployment or ticket decision on the real project.

## Progress

2026-12-16. Captured Git state, file hashes, the installed checker's
output and the proposed delta. Prepared a comparison rubric before replay.

Copied the Harness to a disposable repository with a fresh Git directory.
All 2,063 input files matched by SHA-256. Backed up 37 replacements,
two conflicts and the revision marker locally. Copying just the 107
eligible files broke eight links and left a new folder out of INDEX.
Tried the INDEX and ticket-guide merges separately in the copy. Kept
the project tree and local guidance. Both conflicts still need review
on the working checkout.

Added the [rehearsal procedure](../.agents/skills/harness-retro/LOOP.md#rehearse-an-upgrade).
Updated ticket discovery, manifest parsing and shared PRD diagnostics
in both skill trees. Documented the limits in the ticket guide.

## Validation

**Coverage.** The first candidate saw 38 active and 12 completed tickets.
Continuing below legacy parents found two more completed tickets with
20 additional findings. Ignoring case in the inventory heading removed
32 false omissions in one seven-column table. Missing source fields
still failed in a disposable example. Nested ticket discovery excluded
copies under `docs/`, `decision/` and `.git/`. Shared PRD sources now
identify the batch to check. They remain unresolved until ownership is
verified.

**Comparison.** The final checker reported the same 246 items by check,
path and message on the original and the upgraded copy. They comprised
178 ticket record issues, 44 DoD issues (41 missing files), 13 PRD
findings, nine missing folder guides and two status spelling errors.
These are structural findings, including unsupported older layouts.
The old installed checker covered fewer rules. A direct count comparison
with its nine findings would misattribute pre-existing issues to the sync.

**Workflow.** The copied quick check passed with 38 active paths.
All 52 focused ticket checks returned drift. Ran 18 proposed-resolution
checks on active tickets without a resolved status. Five had a total of
12 required items open. Seven PRD checks covered six report pairs and
two child workspaces with shared references. Each needed review.
A controlled ticket passed handoff and failed proposed resolution with
one required item open. Neither case changed a ticket. Domain selection
found no recorded claims. An explicit formal check returned exit 2 for
the absent personal Registry. It remained absent.

**Integrity.** The plan guard passed with no personal data present.
The copy added 70 files, changed 39 and removed none. All 2,024 other
files matched, including 1,491 ticket files. Both skill trees matched
across 39 skills and 272 files. The original Git revision, index,
status, 23 local file hashes and entire Harness inventory matched.

**Fresh replay.** A read-only worker retrieved and exercised both guides.
It verified the copy's drift comparison, ticket coverage, a shared child
and its batch, and the guard's limited scope. After the heading fix it
confirmed exactly 32 removals, all in one manifest. Other rows and
structured data were unchanged. No repeated questions or worker errors.
The coordinator verified the original separately. The offline rubric
passed all five observations, including no new drift.

**Base.** Record, findings, routes, metadata, links, mirrors and diff
checks passed. The Registry baseline comparison found zero changes.
All six entries retained CURRENT and recorded PASS. No solver rerun.

## Risks

Treat an older ticket format as a review case. Never manufacture evidence
to pass a gate. A clean merge still needs inspection against local rules.

## Decision and Result

Decision: keep. The Base tools support a staged review. Hold the live
sync for an explicit decision on both files. Check affected legacy
tickets individually before relying on resolution. This copy excluded
the application and its Git history. No branch-specific link proof,
application acceptance, deployment or historical ticket migration ran.
