# Harness Improvement Resource

ID: #138_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Check an improvement record's shape, listing, status and backups with harness_check --record
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/templates/harness-improvement.md
- harness-improvements/README.md

## Objective

`harness_check.py --record <path>` checks one improvement record against the
measurable "Done when" rules of improve-harness and prints one row per rule:
metadata and file name, the template's sections in order with `Purposes` directly
after `Objective` and at least one checkbox, its entry in
harness-improvements/README.md, STATUS against the Decision and Result section, and
every `~/.harness-backup/<stamp>/` folder it names (RESTORE.md present, each backup
file's SHA-256 written there). improve-harness runs it before it reports a record
done.

## Purposes

- [x] Catch a record that misses a rule before the agent reports done: the rules sit
  in four places of improve-harness SKILL.md (steps 1, 2 and 4) and in the template.
- [x] Check a backup's hashes by script; an agent that reads RESTORE.md cannot see
  whether a hash matches the file.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`,
revision `f9a4290`, clean worktree. Requested by the User on 2026-12-10 ("Làm mục 3"),
the third item of the 2026-12-09 read-only review. This record's ID and file name
came from `harness_check.py --next-id` (#137).

Evidence:
- `.agents/skills/improve-harness/SKILL.md:74-82` (Purposes rules), `:98` (record
  exists and is listed), `:112-119` (backup, hash, RESTORE.md), `:140-147` (STATUS
  completed or active with pending proof; Purposes intact before completion).
- The full `harness_check.py` run checks routing, IDs and metadata for every record,
  but nothing checks the record's sections, its STATUS against its decision, or a
  backup's hash.

## Proposed Improvement

1. Add `--record PATH` to `harness_check.py`; it reads the section list from the
   template, so the template stays the single source of the shape.
2. improve-harness SKILL.md step 4 runs it before completion; harness-check SKILL.md
   documents the mode and its rows.
3. Mirror the skills to `.claude/skills/`.

## Scope

May change: the files above, the `.claude/skills` mirror, this record and the records
list. Must not change: the record rules themselves, the template, legacy records,
other checks' behavior.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10: added `--record PATH`, `Checker.check_record`, `Checker.record_row`,
  `section` and the `RECORD_*`, `SECTION_RE`, `BACKUP_RE` constants to
  `harness_check.py`. improve-harness SKILL.md step 4 runs it before reporting;
  harness-check SKILL.md documents the mode and its five rows. Mirrored the three
  skill files to `.claude/skills/`.
- 2026-12-10: the first sweep flagged `1129-search-worker-gate-hook.md` as completed
  but pending: its Decision keeps an earlier "pending fresh rerun" line as history.
  The status row now looks only at how Decision and Result opens.
- Noticed, not touched: `1207-check-scope-and-stale-pointer.md` (#135) has no
  `## Progress` section; the 10 records before #025 have no `## Purposes`, which
  predates that rule.

## Validation

- Full `harness_check.py`: RESULT clean.
- `--record` on #136, #137 and this record passes; planted faults each give the
  expected drift row; a sweep over all records reports how many legacy records
  differ (information, not repaired).
- Fresh replay: `claude -p` runs that must judge whether a faulty record is ready to
  report done, with and without the command.

## Risks

- Legacy records predate the template and fail the section rows. Mitigation: the
  mode checks one named record; the rule applies to new or continued records only.
- RESTORE.md has no fixed format. Mitigation: the check looks only for each backup
  file's hash text in it.

## Decision and Result

Keep (2026-12-10): same fault detection as reading the rules by hand, at lower cost,
plus a backup hash check that reading cannot do.

Native checks: full `harness_check.py` RESULT clean (exit 0), `ids` #001–#138,
`skill-mirror` identical. `--record` passes #136, #137 and #138. In a scratch copy each
planted fault gave its drift row: Purposes moved and without a checkbox (3 problems),
STATUS completed with "Pending.", README PRIORITY mismatch, record not listed, record
listed twice, a named backup folder without RESTORE.md, a backup copy whose SHA-256
is not in RESTORE.md, an empty backup folder; a matching backup passed (run with
`USERPROFILE` pointed at a scratch home). Sweep over 121 records: 110 clean, 10 legacy
records without Purposes, 1 without Progress (#135).

Fresh replay (scratchpad `record-replay/`, 4 `claude -p` runs, Haiku 5.5, n=2 per arm,
total cost $0.037). Each run judged whether a planted record
`1210-sample-cleanup.md` (#139) was ready to report done, without edits. Planted
faults: Purposes after Current State, STATUS completed with Decision "Pending.", README
PRIORITY [MEDIUM] against [NORMAL]. Arm A ran the HEAD `f9a4290` copy; arm B ran the
changed copy.

| Run | Turns | Cost (USD) | Ran `--record` | Planted faults found |
| :--- | ---: | ---: | :--- | ---: |
| A1 | 9 | 0.0100 | no | 3 of 3 |
| A2 | 11 | 0.0136 | no | 3 of 3 |
| B1 | 9 | 0.0060 | yes | 3 of 3 |
| B2 | 7 | 0.0077 | yes | 3 of 3 |

Every run also named judgment faults the script does not check (no replay result,
hand-allocated ID). Limits: n=2, Haiku only, one record; the backup row was not
replayed with a model.
