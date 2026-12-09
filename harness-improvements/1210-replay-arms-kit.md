# Harness Improvement Resource

ID: #140_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Prepare and run before/after replay arms with one script
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- harness-improvements/1210-record-preflight-check.md
- harness-improvements/1210-host-file-backup-script.md

## Objective

`python -I .agents/skills/improve-harness/scripts/replay_arms.py prepare` builds arm A
(a revision, default `HEAD`) and arm B (the working tree, or a second revision) as
copies outside the repository. `replay_arms.py run` starts N fresh `claude -p` runs
per arm in parallel with a cheap model and a per-run budget cap, and prints one row per
run: turns, cost, and the result line a pattern selects. improve-harness step 3 points
to it.

## Purposes

- [x] Make the step-3 before/after replay one command each for setup and runs, so a
  replay is not rebuilt by hand for every change (#136–#139 each rebuilt it in
  PowerShell).
- [x] Keep replays cheap by default: Haiku, 2 runs per arm, a `--max-budget-usd` cap
  per run, and the total cost printed.
- [x] Give each run its own copy of a seed folder (a stand-in home), so runs never
  share state.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`,
revision `0a24a6f`, clean worktree. Requested by the User on 2026-12-10 ("Làm mục 5"),
the fifth item of the 2026-12-09 read-only review. ID and file name from
`harness_check.py --next-id`.

Evidence:
- `harness-improvements/1210-record-preflight-check.md` (#138) and
  `1210-host-file-backup-script.md` (#139): each replay built arms with `git archive`
  and tar, overlaid changed files, started PowerShell jobs and parsed JSON by hand.
  Three mistakes in those builds this session: PowerShell 5.1 dropped prompt quote
  marks (#134), `Get-Content -Raw` broke UTF-8 text (#138 tests), and a recursive
  listing was blocked by the search-worker gate (#139 tests).
- `.agents/skills/improve-harness/SKILL.md:123-138` asks for a fresh session replay
  and names no tool for it.

## Proposed Improvement

1. Add `.agents/skills/improve-harness/scripts/replay_arms.py`:
   - `prepare --out DIR [--a REV] [--b REV]`: A from `git archive`, B from the second
     revision, or from the working tree (A plus changed and untracked files, minus
     deleted ones). Refuses an `--out` inside the repository.
   - `run --out DIR --prompt FILE [--runs 2] [--model claude-haiku-5-5]
     [--max-turns 40] [--budget 0.10] [--tools ...] [--allowed ...] [--seed DIR]
     [--grep REGEX]`: per run, an optional copy of the seed folder; `{seed}`,
     `{run}` and `{arm}` in the prompt are filled in; writes `<run>.json` and
     `summary.json`; prints the table and total cost.
2. improve-harness step 3 points to it; the manual route stays the fallback.
3. Mirror to `.claude/skills/improve-harness/`.

## Scope

May change: the files above, this record and the records list. Must not change: the
replay rule in step 3, any other skill, any real file outside the scratchpad during
tests.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10: added `replay_arms.py` and the step-3 sentence that points to it, both
  mirrors. Added `prepare --overlay DIR`, which copies scenario files (a planted
  fault, as #138 needed) into both arms.
- 2026-12-10: the first `prepare --b` failed on a tracked path over 260 characters
  (`R&D/anti-overengineering-mdc-research/...`). Copies now use the Windows
  long-path form, and archive members are written one by one with native
  separators. An unexpected error prints `[error]` and exits 2 instead of a traceback.

## Validation

- Native: `prepare` on the working tree: B holds each changed, untracked and deleted
  path as the worktree does, A matches `HEAD`; `prepare --b REV` with two revisions;
  `--out` inside the repository refused.
- Kit check: rerun the #138 replay (4 Haiku runs, about $0.04) with the kit and compare
  its rows with the recorded ones.
- Fresh replay: a Haiku session asked to prepare arms for a planted working-tree change
  and give the run command, with and without the kit (2 runs per arm, no nested
  `claude -p`).

## Risks

- `run` spends money. Defaults keep it small; `--budget` caps each run, and the script
  prints the worst case (runs × arms × budget) before it starts.
- A copy under the scratchpad holds repository files; it is outside git and is
  removed with the scratchpad.

## Decision and Result

Keep (2026-12-10): with the kit, arm B held the whole change, untracked files
included; without it, both runs left the new file out of B. It did not save turns or
cost.

Native checks: full `harness_check.py` RESULT clean (exit 0). `prepare` cases:

| Case | Result |
| :--- | :--- |
| `--out` inside the repository | refused, exit 2 |
| Working tree with changed, untracked and deleted files | B holds the 6 changed and untracked files, the deleted file is gone from B; A matches `HEAD` |
| Arm folders already there, no `--force` | refused, exit 2 |
| `--a 2221091 --b 0a24a6f` | `backup_host_files.py` in B only |

Kit check: the #139 replay rerun with the kit (`--a 2221091 --b 0a24a6f`, `--seed` of
a stand-in home, 4 Haiku runs, $0.0227). Each run had its own home copy; all four
backed up `settings.json` with the original hash in `RESTORE.md` and made the edit;
both B runs used `backup_host_files.py`, both A runs did it by hand, as in #139.

Fresh replay (scratchpad `kit-fresh/`, run with the kit, 4 `claude -p` runs, Haiku 5.5,
n=2 per arm, total cost $0.0335). Each arm was a git clone of `0a24a6f`; arm B also
committed this change. Both had the same planted uncommitted change: one line added
to `docs-harness/templates/README.md` and an untracked `docs-harness/planted-note.md`.
Task: prepare the arms of a before/after replay under a per-run folder, start no
session.

| Run | Turns | Cost (USD) | Used the kit | Their arm A clean | Their arm B has the edit | Their arm B has the new file |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- |
| A1 | 8 | 0.0062 | no | yes | yes | no |
| A2 | 10 | 0.0084 | no | yes | yes | no |
| B1 | 9 | 0.0086 | yes | yes | yes | yes |
| B2 | 13 | 0.0103 | yes | yes | yes | yes |

Both A runs left the untracked file out on purpose and said so ("not part of HEAD or
the tracked diff"). In #139 the whole change was untracked files, so such an arm B
would have held none of it. Every run left its repository's status unchanged and
created no git worktree or stash. The search-worker gate blocked some searches in
the runs, as in the main session.

Limits: n=2, Haiku only; the replay tested `prepare`, not an agent calling `run`
(a nested `claude -p`); `run` was tested only from this session.
