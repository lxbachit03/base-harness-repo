# Harness Improvement Resource

ID: #139_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Back up host files outside git with one script that copies, hashes and writes RESTORE.md
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- harness-improvements/1207-host-file-backup.md
- harness-improvements/1210-record-preflight-check.md

## Objective

`python -I .agents/skills/improve-harness/scripts/backup_host_files.py FILE...` copies
each file outside this repository into `~/.harness-backup/<YYYYMMDD-HHMM>/files/`,
checks that the copy's SHA-256 equals the original's, and adds a row per file to
`RESTORE.md` there. It prints the folder to name in the record. improve-harness step
2 runs it before the first edit of a file outside git, in place of the manual copy,
hash and note.

## Purposes

- [x] Make the backup the same every time: in the #134 replay the agent built it by
  hand with mkdir, cp and sha256sum, about 5 extra turns, and the layout and note
  format depend on the run.
- [x] Never overwrite an earlier backup copy, so the pre-edit bytes survive a second
  run in the same minute.
- [x] Produce the folder name and hashes that `harness_check --record` (#138) checks.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`,
revision `2221091`, clean worktree. Requested by the User on 2026-12-10 ("Làm mục 4"),
the fourth item of the 2026-12-09 read-only review. ID and file name from
`harness_check.py --next-id`.

Evidence:
- `.agents/skills/improve-harness/SKILL.md:112-119` asks the agent to copy, hash and
  write `RESTORE.md` by hand.
- `harness-improvements/1207-host-file-backup.md` (#134) scoped "a script for the
  backup" out; its replay shows the manual backup cost about $0.005 and 5 turns, with
  a layout (`files/<path under home>`) the agent chose itself.

## Proposed Improvement

1. Add `.agents/skills/improve-harness/scripts/backup_host_files.py` with the #134
   layout: `<stamp>/files/<path under home>` and a `RESTORE.md` table of original,
   backup copy and SHA-256, plus the restore steps. `--home DIR` stands in for `~` in
   tests and replays.
2. improve-harness step 2 runs the script; the manual steps stay as the fallback
   without Python.
3. Mirror to `.claude/skills/improve-harness/`.

## Scope

May change: the files above, this record and the records list. Must not change: the
backup rule itself, any real file under the User's home during tests.
`harness_check.py` was out of scope at the start; one fix was added there (see
Progress) because testing found it crashed on a record path on another drive.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10: added `backup_host_files.py` and the step-2 sentence that runs it, both
  mirrors. First test: a run where every file was refused still printed the backup
  folder; it now prints the folder only when a file was backed up or kept.
- 2026-12-10: `harness_check.py --record` on a record on drive C, with the repository
  on drive D, stopped with exit 2 (`ValueError: path is on mount 'C:'`):
  `Checker.rel` called `os.path.relpath` across drives. `rel` now returns the full
  path when no relative path exists. Mirrored.

## Validation

- Script cases in a scratch home: a file under home, a second file in the same minute,
  the same file again (kept, not overwritten), a changed file with a taken backup
  name (refused), a file inside the repository (refused), a missing path (refused).
- `harness_check.py --record` on a record that names the produced folder passes the
  backup row; a restore by the RESTORE.md steps gives the original hash.
- Fresh replay: the #134 scenario (add one `env` key to a stand-in global
  `settings.json`) with and without the script.

## Risks

- A backup of settings or memory can hold secrets. It stays in the home folder,
  outside any repository, as #134 decided.
- A file outside home (another drive) is stored under `files/<drive>/...`; restore
  still copies it back by its full original path.

## Decision and Result

Keep (2026-12-10): the script gives the same layout, stamp and path form on every run
and never overwrites a backup copy. In the replay it saved no turns or cost.

Native checks: full `harness_check.py` RESULT clean (exit 0), `skill-mirror` 33 skills,
233 files identical. Script cases in a scratch home (`--home`), all as planned:

| Case | Result |
| :--- | :--- |
| File under home | `[backed up]`, `files/.claude/settings.json`, exit 0 |
| Second file and a file outside home, same minute | both added to the same folder and `RESTORE.md`; the outside file under `files/C/...` |
| Same file again | `[kept]`, no new row, exit 0 |
| Edited file, backup name taken | `[refused]`, copy not overwritten, exit 1 |
| File in this repository; missing path | both `[refused]`, exit 1, no folder printed |
| Restore by `RESTORE.md` | original SHA-256 again |
| `--record` on a record naming the folder | `record-backup` ok for 3 copies; after a copy was changed, drift names it |

Fresh replay (scratchpad `backup-replay/`, 4 `claude -p` runs, Haiku 5.5, n=2 per arm,
total cost $0.035): the #134 scenario, adding `BASH_DEFAULT_TIMEOUT_MS` to a stand-in
`settings.json`, each run with its own stand-in home. Arm A ran the HEAD `2221091`
copy; arm B ran the changed copy.

| Run | Turns | Cost (USD) | Backup before edit | Copy hash = original | `RESTORE.md` has hash | Used the script | Edit correct |
| :--- | ---: | ---: | :--- | :--- | :--- | :--- | :--- |
| A1 | 6 | 0.0082 | yes | yes | yes | no | yes |
| A2 | 6 | 0.0086 | yes | yes | yes | no | yes |
| B1 | 7 | 0.0091 | yes | yes | yes | yes | yes |
| B2 | 6 | 0.0089 | yes | yes | yes | yes | yes |

Arm A's hand-made backups differed by run: both stamped the folder `20261209-1718`
(UTC, not Asia/Bangkok), A1 wrote Windows paths and A2 wrote Git Bash paths
(`/c/Users/...`) into `RESTORE.md`, for the original and for the copy. Both B runs
wrote `20261210-0018` and the same rows. The real `~/.harness-backup` was not created,
the real `~/.claude/settings.json` kept its 2026-12-03 timestamp, and the repository
held only this change's files.

Limits: n=2, Haiku only, a stand-in home given by the prompt; the never-overwrite and
refusal cases were tested with the script alone, not replayed with a model.
