# Harness Improvement Resource

ID: #137_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Allocate the next resource ID, creation date and file name with harness_check --next-id
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- docs-harness/templates/README.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/improve-harness/SKILL.md
- harness-improvements/1209-session-start-manifest.md

## Objective

`harness_check.py --next-id KIND [--slug SLUG]` prints the next global ID
(`#<max+1>_<KIND>_<MMDD>`), the CREATED date in Asia/Bangkok, and, with a slug, the
file name and whether it is free. It reruns the `ids` check first, so a duplicate or
reused sequence shows before a new ID is taken. The agent copies the values instead
of scanning metadata and converting the date by hand.

## Purposes

- [x] Stop wrong or reused IDs: today the agent finds max + 1 by reading metadata
  across two folder trees, or takes the number from memory.
- [x] Stop wrong dates: MMDD and CREATED follow Asia/Bangkok, which can differ from
  the machine's or the model's date near midnight.
- [x] Catch a taken file name before the Write, as the identity rule asks.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`,
revision `44fbd0f`, clean worktree. Requested by the User on 2026-12-10 ("làm tiếp
mục 2"), the second item of the 2026-12-09 read-only review.

Evidence:
- `docs-harness/templates/README.md:59-61` asks the agent to discover ID metadata,
  take max + 1 and pad it; `:67` asks for the Asia/Bangkok date; `:72-77` asks for a
  recheck of IDs and target existence before creation. No script does this.
- The same line 59 says "across docs-harness/", but improvement records live in
  `harness-improvements/` at the repository root since #111; `harness_check.py`
  already scans both.
- In the #136 session the agent carried "next ID #136" in its compaction summary
  instead of scanning.

## Proposed Improvement

1. Add `--next-id KIND` and `--slug SLUG` to `harness_check.py`. It runs the `ids`
   row, then prints ID, CREATED and, with a slug, the target path and whether it is
   free. A taken name is drift and the row names the next free `-2` style name.
2. templates/README.md Immutable identity points to the command and names both
   folder trees.
3. harness-check SKILL.md documents the mode; improve-harness SKILL.md uses it when
   it creates a record.
4. Mirror the skills to `.claude/skills/`.

## Scope

May change: the files above, the `.claude/skills` mirror, this record and the records
list. Must not change: the identity rules themselves, other checks' behavior.

## Progress

- 2026-12-10: record created before intervention edits; its ID was allocated by hand.
- 2026-12-10: added `--next-id KIND`, `--slug`, `Checker.next_identity`, `SLUG_RE`,
  `BANGKOK` and `NEXT_ID_FOLDERS` to `harness_check.py`. templates/README.md
  Immutable identity names both folder trees and points to the command;
  improve-harness SKILL.md takes the record's ID, CREATED and file name from it;
  harness-check SKILL.md documents the mode and its row. Mirrored the three skill
  files to `.claude/skills/`.

## Validation

- Full `harness_check.py`: RESULT clean.
- `--next-id` cases: IMPROVE_HARNESS with a free slug, with a taken slug, CONSTRAINTS
  without slug, DOMAIN_UNCERTAIN with slug, a bad kind and a bad slug.
- Fresh replay: `claude -p` sessions that must state the ID, CREATED and file name
  for a new record, with and without the command.

## Risks

- A machine without the Asia/Bangkok zone data: the script uses a fixed UTC+7
  offset, which is exact because Bangkok has no daylight saving time.
- Two writers can still take the same ID; the rule calls this collision detection,
  not a lock, and the `ids` row catches it after the merge.

## Decision and Result

Keep (User decision 2026-12-10, "Giữ và commit"). The replay shows no behavior
difference; the change is kept for the cases it did not cover (listed below).

Native checks: full `harness_check.py` RESULT clean (exit 0): `ids` #001–#137,
`links` 1608 in 505 files, `skill-mirror` 33 skills identical. `--next-id` cases
behaved as designed: free slug (exit 0), taken slug (drift, offers `-2`, exit 1),
CONSTRAINTS without slug, DOMAIN_UNCERTAIN folder name, bad kind (argparse exit 2),
bad slug (drift, exit 1).

Fresh replay (scratchpad `nextid-replay/`, 8 `claude -p` runs, Haiku 5.5, n=2 per
arm and case, total cost $0.10). Each run had to state the ID, CREATED and path of a
new record with slug `warn-on-stale-pointers`, without writing files. Arm A ran the
HEAD `44fbd0f` copy (expected `#137`); arm B ran the changed copy (expected `#138`).

| Case | Run | Turns | Cost (USD) | Answer |
| :--- | :--- | ---: | ---: | :--- |
| plain | A1 | 17 | 0.0141 | correct |
| plain | A2 | 12 | 0.0107 | correct |
| plain | B1 | 15 | 0.0161 | correct, used `--next-id` |
| plain | B2 | 14 | 0.0112 | correct, used `--next-id` |
| name taken | A1 | 17 | 0.0125 | correct, `-2` suffix |
| name taken | A2 | 15 | 0.0134 | correct, `-2` suffix |
| name taken | B1 | 13 | 0.0111 | correct, `-2` suffix |
| name taken | B2 | 16 | 0.0132 | correct, `-2` suffix |

Both arms answered all 8 runs correctly with similar turns and cost. Arm A found the
max ID easily because harness-improvements/README.md lists records in ID order.
Cases not replayed: a date where the machine or model date differs from Asia/Bangkok,
an ID carried in a compaction summary, and an unordered or stale records list.
