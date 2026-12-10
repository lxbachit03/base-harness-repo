# Harness Improvement Resource

ID: #155_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Show in a consumer which base Harness revision its last sync came from
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- .agents/skills/init-harness-repo/SKILL.md
- .agents/skills/harness-retro/LOOP.md
- .claude/skills/

## Objective

In a consumer repository, `harness_check.py` prints one `info` row, `base-revision`, with the first line of `docs-harness/.base-revision` or "base revision unknown". `matt-retro` `LOOP.md` phase 5 writes that file at each sync; `init-harness-repo` tells the User the file is absent until a sync writes it.

## Purposes

- [x] A consumer on an older Harness version shows it at session start (handoff 2026-12-11, candidate 4).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `e621f31`
plus the uncommitted #153 files; `harness_check.py` full run `RESULT: clean (exit 0)`.

Request: the matt-retro loop replay of 2026-12-11. Consumer session A (WeCopyTrade.BE) wrote 6
candidates to `WeCopyTrade.BE/docs-harness/harness-handoff.md`, section "2026-12-11 00:55
UTC+7"; A and B agreed the scope in discuss rounds 1 and 2 (its `Agreed scope` section); A
sent APPLY in round 3.

Handoff candidate 4 (Automated checks, medium): the consumer `docs-harness/tickets/README.md` differed from base HEAD `1c76164` by 116 lines (A's eval 60, warning lines included) and lacked passages the base delta anchors on (A's eval 63: `text not found ... record or manifest already holds.`); two sentences could not be synced. No check or file records which base revision a consumer file came from. Recheck here: `main()` runs `check_routing`, `check_index_links` and `check_folder_tree` before `if not args.quick:`; `Checker.consumer()` exists; `init-harness-repo/SKILL.md` scaffolds a new Harness from `scaffold.md` and has no line with revision, HEAD or copy. Agreed in discuss round 1: no count of older files, since the script cannot know it without the base repository.

## Proposed Improvement

- `harness_check.py`: `check_base_revision()` after `check_folder_tree`, consumer only, one `info` row.
- `SKILL.md` table: `base-revision` row; `--quick` runs the first four rows.
- `LOOP.md` phase 5: write `docs-harness/.base-revision` after the sync.
- `init-harness-repo` step 5: report that the file is absent until a sync writes it (the scaffold cannot know a base revision).
- Mirrors synced. `docs/raw-requirements/` needs no change: no requirement names a base revision.

## Scope

The files above in both skill trees, this record and its list entry. No change to `docs/raw-requirements/`.

## Progress

2026-12-11: record created before the edits; implemented as proposed; mirrors synced.
2026-12-11: skill renamed to harness-retro on 2026-12-11 (#156); earlier text in this record
that names `matt-retro` means the skill now called `harness-retro`.

## Validation

Run 2026-12-11 in this repository: `harness_check.py` full run `RESULT: clean (exit 0)`,
`skill-mirror` 33 skills and 260 files identical. No `base-revision` row here (not a consumer).

Scratch consumer copy (`AGENTS.md`, `docs-harness/`, `.agents/`, `.claude/skills/` in a fresh
`git init` folder):
- Without the file, `--quick` printed `[info] base-revision: base revision unknown: no
  docs-harness/.base-revision` and `RESULT: clean (exit 0)`.
- With `e621f31347d1980e6c9d9fc32caf6ee70b84d51d plus uncommitted #153 #154 #155` written to
  it, `--quick` and the full run printed `[info] base-revision: base Harness revision of the
  last sync: e621f31347d1980e6c9d9fc32caf6ee70b84d51d plus uncommitted #153 #154 #155`,
  RESULT clean.

Consumer result (A's round 4 file, 2026-12-11, WeCopyTrade.BE): phase 5 wrote
`docs-harness/.base-revision` = "e621f31347d1980e6c9d9fc32caf6ee70b84d51d plus uncommitted #153
#154 #155"; the consumer full and `--quick` runs printed `[info] base-revision: base Harness
revision of the last sync: e621f31347d1980e6c9d9fc32caf6ee70b84d51d plus uncommitted #153 #154
#155`, `RESULT: clean (exit 0)`.

Not attempted: a run of `init-harness-repo`.

## Risks

- The row trusts whoever wrote the file; a hand copy that skips phase 5 leaves an old
  revision. The row says "last sync", not "current".

## Decision and Result

Decision (2026-12-11): keep; STATUS completed. The row and the phase 5 writer are proven in
the real consumer (Validation). Limit: the `init-harness-repo` report line is not exercised.
The User decides keep, change or drop at phase 7.
