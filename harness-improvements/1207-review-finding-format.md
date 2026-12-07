# Harness Improvement Resource

ID: #133_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Give improve-harness review findings a path:line source, a quoted line and a count per place
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- harness-improvements/1207-memory-location-check.md
- R&D/deno-harness-checkup-research/reports/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install.md

## Objective

A session review run with `improve-harness` gives each finding as `path:line` with
one quoted line from that place, and reports every review place with its finding
count, 0 included.

## Purposes

- [x] Let the User check each finding in one step, by opening the cited line, and
  see when a quote does not match the file.
- [x] Keep the review honest about empty places: a count of 0 is a complete answer,
  so the review adds no weak findings to fill a place.
- [x] Borrow item 2 (finding format) from Deno Harness Checkup v3 (Deno MCP,
  denomcp.com), per the R&D study.

## Current State

2026-12-07, main `f178b4c`. Step 1 of `improve-harness` asks for each finding "with
its source" and names no format. Baseline: the #132 after-edit replay (same skill text
as `f178b4c`, same prompt) reported 6 findings. None gave a line number; 3 of 6 quoted
the source text; the places with no finding (Navigation, Tool economy, No-ops) were
not reported at all, so a reader cannot tell "checked, none" from "not checked".

## Proposed Improvement

In step 1 of `improve-harness`, both mirrors: replace "each with its source" with a
format paragraph after the review list: `path:line` plus one quoted line (a command's
output line for a command finding), and a count for every place, 0 included.
Final form: a fixed finding line shape, checked before reporting by a new
`harness_check.py --findings` mode that reads the finding lines on stdin.

## Scope

Changes: step 1 of both `improve-harness` mirrors; the `--findings` mode of
`harness_check.py` and its row in the `harness-check` skill, both mirrors; this
record; its README entry.
Out of scope: other skills' report formats, borrow items 3 and 4.

## Progress

- 2026-12-07: User asked to commit item 1 and continue with item 2. Baseline taken
  from the #132 after-edit replay (no new baseline run, to keep the replay cheap).
- 2026-12-07: Format paragraph added; replay 1 run. Three findings about something
  absent had no line to cite, so the paragraph gained "a finding about something
  missing cites the line that should hold it"; replay 2 run.
- 2026-12-07: User asked for near 100% on criterion 1 and accepted the proposal: a
  fixed finding line shape and a self-check before reporting, measured with two
  replays; a script check only if still under 100%. Prose replaced with the shape
  `` - `path:line` — "quote" — proposal ``; replays A and B run.
- 2026-12-07: Still under 100%; User chose the script check. Added
  `harness_check.py --findings`: every `- ` line on stdin must match the shape, its
  file must exist, and each quote fragment (split at `…`) must appear within 2 lines
  of the cited line; a source with a space is a command, taken as given. Tested on 11
  sample lines (6 good, 5 bad: wrong shape, no line, invented quote, missing file,
  line past the end) and on empty input; full and quick modes unchanged. Step 1 now
  says to pipe the finding lines to it until RESULT is clean, and to cite files
  outside the repository by full path. Script replays A and B run.

## Validation

One replay after the edit, same prompt and conditions as #132 (fresh `claude -p`,
Haiku, Code Mode on, read-only tools). Pass criteria, fixed before the run:

1. At least 80% of findings carry `path:line` (or a command and its output line) and
   one quoted line.
2. Each quoted file line matches the file at the cited line (within 2 lines), checked
   by script.
3. All eight review places are reported with a count, 0 included.

## Risks

A quoted line can be invented; criterion 2 checks this. One Haiku run shows
availability, not production effectiveness. The baseline ran with #132 untracked and
this run runs with #133 untracked; each is a possible hint.

## Decision and Result

**Keep** (2026-12-07): with the script check, criterion 1 met in both replays.
Replay logs: session scratchpad `replay/item1-after.jsonl` (baseline),
`replay/item2-after.jsonl`, `replay/item2-after2.jsonl`, `replay/item2-tmpl-a.jsonl`,
`replay/item2-tmpl-b.jsonl`, `replay/item2-script-a.jsonl`, `replay/item2-script-b.jsonl`.

| Run | Cost | Turns | Time | Findings | `path:line` or command | Quotes match file | Places with a count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Baseline (#132 after) | $0.0226 | 17 | 86 s | 6 | 0 of 6 | not checkable | 5 of 8, no 0 counts |
| Replay 1 | $0.0267 | 14 | 167 s | 10 | 7 of 10 | 9 of 9 cited lines | 8 of 8 |
| Replay 2 (revised) | $0.0275 | 17 | 119 s | 10 | 7 of 10 | 8 of 8 cited lines | 8 of 8, with totals |
| Shape A | $0.0223 | 16 | 111 s | 5 | 5 of 5, all quoted | 9 of 9 cited lines | 8 of 8 |
| Shape B | $0.0259 | 12 | 124 s | 8 | 6 of 8, 5 of 8 quoted | 5 of 5 cited lines | 8 of 8 |
| Script A | $0.0393 | 27 | 270 s | 10 | 10 of 10 | 10 of 10 | 8 of 8 |
| Script B | $0.0269 | 13 | 123 s | 9 | 9 of 9 | 9 of 9 | 8 of 8 |

- Criterion 1 (80%): 70% in both runs, against 0% before. The misses were whole-file
  memory entries cited by file name without a line, and one finding with no source.
  The revision made the two "missing" findings cite the line that should hold the
  rule (`.claude/skills/improve-harness/SKILL.md:105`,
  `docs-harness/UBIQUITOUS-LANGUAGES.md:12`).
- With the fixed shape: replay A met criterion 1 in full; replay B did not. B wrote
  memory sources as "memory `file.md`" without a line (2 findings) and gave one
  finding a path with no quote. Across both, 10 of 13 findings (77%) meet the shape.
  The self-check did not catch B's misses, so a written rule alone does not reach
  100% on Haiku.
- With the script check: both runs ran `--findings` without being told beyond the
  skill. A ran it three times (a wrong-shape line, then a stale path
  `docs-harness/harness-improvements/README.md`) and fixed each line until clean; B
  was clean on its first run. Re-checking the final reports with the same script:
  19 of 19 findings pass. A printed its checked lines as a numbered list (`1. `…)
  instead of `- `; the content is the checked content. Cost: A's three check rounds
  took 27 turns and $0.039, about $0.015 above the other runs; B cost the same as
  before.
- Criterion 2: every cited line matched the file; no invented quote.
- Criterion 3: met in both runs; Tool economy and No-ops reported as 0.
- The runs also reported two problems the baseline did not (not shown to be caused
  by the format):
  the stale `docs-harness/SESSION.md` pointer at `harness-improvements/README.md:5`
  (no `harness_check` mode catches a plain-text path), and the tracked
  `.claude/settings.local.json` (replay 1). Neither is changed here.

Limits: one Haiku run per version; findings differ between runs (replay 1 proposed
moving the mock-sources memory against the User's 2026-12-05 choice, replay 2 did
not); this record was untracked during both runs. The script check works only when
the agent runs it; nothing forces the run (a hook could, judged not worth it here).
Script replay A reported that the search-worker gate's refusal message allows Grep
while its Grep branch refuses (`.claude/hooks/search_worker_gate.py:24`, `:129`);
not checked or changed here.
