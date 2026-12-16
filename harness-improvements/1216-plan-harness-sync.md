# Harness Improvement Resource

ID: #193_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Plan Base Harness and consumer syncs before editing
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/harness-retro/LOOP.md
- .agents/skills/harness-retro/scripts/sync_guard.py
- .agents/skills/harness-retro/evals/sync-differs-from-baseline/case.yaml
- harness-improvements/1210-matt-retro-two-session-loop.md
- harness-improvements/1211-consumer-base-revision-row.md
- harness-improvements/1215-private-consumer-verification.md

## Objective

Generate a read-only sync plan with a reason for each copy, merge,
skip or conflict before editing a Consumer Repo.

## Purposes

- [x] Apply the same comparison to each proposed path across agents.
- [x] Preserve local changes and personal verification data.
- [x] Show where a backup or human decision is needed before a sync.

## Current State

Clean main at `fd8e2a8` in E:/personal/base-harness-repo, 23 commits
ahead. The User selected #193 after #192. Saved the Registry report
before editing. All five worker-authority checks and harness-permissions.z3
were CURRENT with recorded PASS. These claims do not cover file sync.

The existing guard classified the plans and tickets guides in the
supplied sync example as review and the improvement record as skip.
The plans guide matches the baseline. The tickets guide contains a local
paragraph. The agent had to compare both files by hand.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1210-matt-retro-two-session-loop.md:33` — "A consumer file that differs from the base baseline is never overwritten blindly." — Compare the original, proposed and local versions before recommending an edit.
- `.agents/skills/harness-retro/evals/sync-differs-from-baseline/case.yaml:7` — "consumer file is backed up before its edit; the report gives one outcome per path." — List the outcomes and backup needs in one pass.

## Proposed Improvement

Extend the existing guard to compare files mechanically. Preserve its
protected-data check. Treat uncertain merges as conflicts. The sync phase
owns interpretation and verification. Retire the planner if the sync
workflow gains equivalent native checks.

## Scope

The guard, retro workflow and Claude mirror, usage guide, this record
and its index. Leave consumer workspaces, revision markers, installed
settings and the Registry unchanged.

## Progress

2026-12-16. Reproduced the old review list and inspected the sync contract.
Added [the preview](../.agents/skills/harness-retro/LOOP.md#preview-a-sync)
to both copies of harness-retro. A standalone request stops after the
read-only report. Phase 5 supplies the agreed paths, revision and any
saved working copies. JSON retains the protected snapshot for the
existing post-sync check. The original guard commands still work.

## Validation

**Supplied example.** With the baseline directory, the planner selected
copy for plans, skip for the improvement record and conflict for tickets.
Git treated the paragraph appended next to the edited last line as an
overlap. The consumer paragraph stayed intact. Separate nonoverlapping
edits produced clean previews retaining both sides.

**Working tree.** A temporary Git consumer used `8cb79cb` as its recorded
base, with local edits to the ticket and layer guides. The planner found
26 paths across #191, #192 and the #193 drafts. It reported 19 copies,
one clean merge, five skips and one conflict. Of the proposed edits,
18 existing untracked files needed a backup. The two new files did not.
The consumer hashes, revision and Git index stayed unchanged.

**Inputs and boundaries.** An isolated clone with no delta produced an
empty plan. Local edits and a new untracked file then appeared. A phase 1
copy overrode the Git baseline for its path only. A tracked destination
did not get the untracked backup flag. An empty list stayed empty.
Missing or uncommitted markers kept differing files in conflict. Invalid
revisions, paths outside the checkout and identical roots returned 2.

**Directory snapshots.** Across 33 paths the CLI returned eight copies,
two merges, 17 skips and six conflicts. Cases included binary changes,
line endings, optional final newlines, UTF-8 names, deleted files,
project records and private stores. A separate single-tree case skipped
the absent skill tree. A partial edit that would split two installed
mirrors required review. Both planner copies returned the same JSON.

**Protection.** The documented PowerShell sequence produced a scoped
plan and a usable `--before` report. A deliberately changed private
ignore file returned 1 with that path. Restoring the bytes returned 0.
Using another consumer's snapshot returned 2. All final hashes matched.

**Fresh replay.** A new read-only worker followed the guide, found
the marker without a question and reproduced the 26-path plan and
backup count. Its two-path run returned 0 with one merge and one
protected skip. It identified the conflict for the User, started no
retrospective and applied nothing. No repeated questions or errors.

**Repository.** Finding, record, link, routing, folder, ID, mirror and
diff checks passed. The Registry reported zero affected checks. All
six retained CURRENT with recorded PASS. No solver rerun was needed.

## Risks

A clean textual merge may still change project behavior. Review the
merged effect and run the applicable checks before advancing a revision.

## Decision and Result

Decision: keep. The planner separates safe candidates from cases that
need review. The recorded revision may represent a partial sync. For
older differences, select the paths explicitly. The rehearsal covered
planning and protection only. No live consumer was synced or backed up.
