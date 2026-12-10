# Harness Improvement Resource

ID: #148_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Print every harness_check row and RESULT before the item lists, and give each links item its line
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- .claude/skills/harness-check/

## Objective

`harness_check.py` prints one line per row and the RESULT line first, then each row's item list. Each `links` item names `file:line`. `SKILL.md` step 1 sends a full run to a file and step 3 takes every number from the rows.

## Purposes

- [x] A host that cuts long command output keeps RESULT and every row summary (handoff candidate 1, severity high).
- [x] The agent reports counts and classes from the script, not from its own partial scan or resolver (handoff candidates 1 and 2a).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `1c76164`, status `?? .claude/launch.json` (not touched). `harness_check.py` full and quick runs: `RESULT: clean (exit 0)`.

Request: a `matt-retro` handoff written in the consumer repository WeCopyTrade.BE
(`E:/lfglobaltech/harness-v8/WeCopyTrade.BE/docs-harness/harness-handoff.md`, 2026-12-10 10:15 UTC,
revision `825b93eeb` on `feature/payment-gateways-reconciliation`) listed 7 candidates from a
harness-check cleanup session (240 broken links and 65 folders without README brought to
`RESULT: clean`). This base session and the consumer session (terminal t1d) rechecked each candidate
against this repository in three read-only rounds; t1d then sent "APPLY ... with the User's approval"
for the agreed scope.

Handoff candidate 1 (Tool economy / Automated checks): the full run printed 55818 bytes; Claude Code returns a failing command's output (exit 1 is drift) with only part kept and no spill file, so 30000 bytes were kept and the `links` rows after the cut, `skill-mirror`, `folder-readmes` and `RESULT` were lost. The agent reported "55 of 240 links seen", then a false estimate of "60 code links + 14 Risk EA links" (real: 74 code links, 0 Risk EA links); the User asked "sau nãy giờ nhận định sai hoài vậy?".

Handoff candidate 2 (Navigation / Information access): the agent built its own link scanner, which kept the `<` of `[x](<../docs/a b.exe>)` targets and reported 27 valid links as broken, and the User was asked a decision on that false premise.

Recheck here: `Report.emit()` printed each row followed by its items, and `main()` printed RESULT last, so a cut drops RESULT first. The script already strips `<...>` targets (`LINK_RE`, `links()`). A `links` item gave file, raw target and class, without a line.

## Proposed Improvement

- `Report.emit()` prints every row line, then `RESULT`, then each row's items under a `[status] check items:` line; the four modes stop printing RESULT themselves.
- `Checker.link_lines()` yields the line of each link; `check_links` items read `file:line: target (problem)`.
- `SKILL.md` step 1: redirect a full run to a file and read it; step 3: every count comes from the rows, and link failures come from the `links` items, not a resolver of your own. Mirror synced.

Rejected in the discussion: `--only`, `--out`, `--group-links`, `--json` (a redirect covers volume; each item already names its class). Candidate 2b (allow `git ls-files` through the search gate) needs no change: the gate already allows it.

## Scope

The script, `SKILL.md` and its `.claude/skills` mirror, this record and its list entry. No change to which checks run or to RESULT semantics.

## Progress

2026-12-10: record created before the edits; implemented as proposed; checked in this repository and a scratch consumer copy.

## Validation

Proof run 2026-12-10, this repository: `harness_check.py` full run `RESULT: clean (exit 0)`; `.agents/skills/harness-check` and `.claude/skills/harness-check` byte-identical (`cmp`). Scratch consumer copy (`AGENTS.md`, `docs-harness/`, `.agents/`, `.claude/skills/` copied into a fresh `git init` folder; git tracks nothing, so `consumer()` is true), with fixtures, checked by the HEAD script (`1c76164`) and the new one with `--root`:
- Order: every row line, then `RESULT: drift in 4 check(s) (exit 1)`, then the item lists; `--quick`, `--quick --session`, `--next-id`, `--record` and `--findings` print RESULT once, before their items or extra lines.
- Cut: with 600 extra broken links the output was 55597 bytes (old) and 58766 bytes (new). In the first 30000 bytes the old output has no RESULT, `skill-mirror` or `folder-readmes` row; the new output has all three.
- Line: `docs-harness/tickets/active/T-3-code/ticket.md:11: ../../../plans/active/gone-plan.md (missing target)` and `docs/guide.md:3: ../src/Missing.cs (missing target)` name the fixture lines.

Not attempted: a fresh agent replay that follows SKILL step 1 (redirect, read the file) and step 3; a repository-wide search for other readers of the output layout (the Code Mode search worker needs the Terminal panel tools, which this session does not have; `improve-harness`, `INDEX.md` step 2 and `SKILL.md`, the readers read here, do not depend on RESULT being last).

## Risks

- A reader that took the last line as RESULT now gets an item or a Session reads line. None found among the files read; see the search gap above.
- Output grows by one header line per row with items.

## Decision and Result

Decision (2026-12-10): keep; STATUS completed. The change is script output and skill text, proven by the check runs above as in #116; no fresh agent replay was run (cost; not requested).
