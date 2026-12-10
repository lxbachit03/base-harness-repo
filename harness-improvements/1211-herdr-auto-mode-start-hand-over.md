# Harness Improvement Resource

ID: #154_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Hand the User a Skip-permission start command in auto mode instead of trying it first
CREATED: 2026-12-11
STATUS: active
REFERENCES:
- docs-harness/HERDR-APP.md
- .agents/skills/harness-retro/LOOP.md
- .claude/skills/harness-retro/LOOP.md

## Objective

`HERDR-APP.md` section 3 tells a session in Claude Code auto mode, with the Skip permission choice marked, to give the User the worker start command first, without trying it, and to ask the User before the first try when it cannot see its permission mode. `matt-retro` `LOOP.md` phase 1 points there instead of repeating the refusal rule.

## Purposes

- [x] Save the refused turn and the extra User prompt that a predictable refusal costs (handoff 2026-12-11, candidate 3).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `e621f31`
plus the uncommitted #153 files; `harness_check.py` full run `RESULT: clean (exit 0)`.

Request: the matt-retro loop replay of 2026-12-11. Consumer session A (WeCopyTrade.BE) wrote 6
candidates to `WeCopyTrade.BE/docs-harness/harness-handoff.md`, section "2026-12-11 00:55
UTC+7"; A and B agreed the scope in discuss rounds 1 and 2 (its `Agreed scope` section); A
sent APPLY in round 3.

Handoff candidate 3 (Navigation, low): `HERDR-APP.md` section 3 records the auto mode refusal of 2026-11-23, yet A ran `herdr-app do space.new ... --dangerously-skip-permissions` on 2026-12-10 about 10:21 UTC and the host answered `denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight]`; one turn and one User prompt were spent before the User ran the command. Recheck here: `HERDR-APP.md:109-112` reacts only after a refusal; `LOOP.md` phase 1 repeated that rule.

## Proposed Improvement

- `HERDR-APP.md` section 3: two sentences after the refusal paragraph.
- `LOOP.md` phase 1: the refusal sentence becomes a pointer to HERDR-APP.md section 3. Mirror synced.

## Scope

`docs-harness/HERDR-APP.md`, `LOOP.md` phase 1 in both skill trees, this record and its list entry.

## Progress

2026-12-11: record created before the edits; implemented as proposed; mirror synced.
2026-12-11: skill renamed to harness-retro on 2026-12-11 (#156); earlier text in this record
that names `matt-retro` means the skill now called `harness-retro`.

## Validation

Run 2026-12-11 in this repository: `harness_check.py` full run `RESULT: clean (exit 0)`,
`skill-mirror` 33 skills and 260 files identical. Doc-only change; the links in `LOOP.md` and
`HERDR-APP.md` resolve (`links` row).

Not attempted: a start of B in auto mode that follows the new sentence; the next loop replay
is the proof. Consumer result (A's round 4 file, 2026-12-11): the sync copied HERDR-APP.md
equal to base; A reports that its host states "auto mode is active" in its context, so at
least there the session sees its own mode; whether every host does stays unverified.

## Risks

- A session that misreads its mode hands over a command it could have run: one extra User
  step, no harm.

## Decision and Result

Decision (2026-12-11): keep; pending fresh rerun. Next case: the next matt-retro loop replay
starts B from a session in auto mode with Skip marked; pass when A hands the User the start
command without trying it. Owner: consumer session A, in that replay.
