# Harness Improvement Resource

ID: #153_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Continue matt-retro in a consumer repository as a two-session loop with the base Harness repo
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/harness-retro/SKILL.md
- .agents/skills/harness-retro/LOOP.md
- .claude/skills/harness-retro/
- docs-harness/HERDR-APP.md
- harness-improvements/1210-harness-check-summary-first-output.md

## Objective

When the User runs `matt-retro` in a consumer repository, the skill offers, after the
handoff is written, a loop between the consumer session (A) and a session in the base
Harness repository (B): start B through the Herdr app, discuss the candidates in capped
rounds until both agree on scope and order, let B change the base repository through
`improve-harness` after the User's yes, sync the agreed delta to the consumer with a
file-by-file baseline check, test it in the consumer, and loop until both agree. The User's
yes to the loop authorizes local, unstaged drafts in both repositories; the User keeps,
changes or drops them, and asks for any commit or push, at the end.

## Purposes

- [x] A retro's candidates reach the base Harness and come back to the consumer in one
  supervised loop instead of hand-carried messages (User request relayed by t1d, 2026-12-10).
- [x] Every number exchanged between the sessions carries its source, so a wrong figure is
  caught when it is sent, not rounds later.
- [x] A consumer file that differs from the base baseline is never overwritten blindly.
- [x] The User stays the final approver of the solutions; disagreement and round caps
  escalate to the User.

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `e621f31`,
status `?? .claude/launch.json`. `matt-retro` (`.agents/skills/matt-retro/SKILL.md`, mirror
identical, consumer copy in WeCopyTrade.BE identical by `diff`) ends at step 5: it writes the
handoff and changes this repository's Harness only on request.

Evidence (this session, 2026-12-10): the consumer retro wrote 7 candidates to
`WeCopyTrade.BE/docs-harness/harness-handoff.md`. The User then carried the work between two
sessions by pasting `hc` messages: 3 read-only rounds, an APPLY round that produced records
#148-#152 and commit `e621f31`. In round 2 the consumer session stated "5 of our 74 targets
outside docs-harness were truly gone"; it had no source for that number and withdrew it in
round 3 after the User confirmed all 74 files exist on other branches; the base session had
already accepted a design on it (round 2, item 3(b)). The consumer reported that syncing the
change needed a file-by-file check: its `docs-harness/tickets/README.md` was an older
version than the base, so a whole-file copy would have dropped consumer content.
`HERDR-APP.md` section 3 records that Claude Code auto mode refused the
`--dangerously-skip-permissions` start command on 2026-11-23 and says to give the command
to the User or offer Ask.

## Proposed Improvement

- `SKILL.md`: step 6 offers the loop in a consumer repository and points to `LOOP.md`; the
  handoff template asks for a source with every number.
- `LOOP.md` (new, disclosed): the loop phases with a completion criterion each, round caps,
  the source rule, the sync baseline check, and escalation to the User. It points to
  `HERDR-APP.md`, `harness-check` and `improve-harness` instead of restating them.
- `evals/`: two skill-creator test cases for the single-session parts (source rule, sync
  check).
- Mirror `.claude/skills/matt-retro/` identical.

## Scope

The `matt-retro` skill folder in both skill trees, this record and its list entry. No change
to `HERDR-APP.md`, `harness-check` or `improve-harness`.

## Progress

2026-12-10: record created before the edits; old skill snapshot at
`<scratchpad>/matt-retro-snapshot` for a before/after comparison. Implemented `SKILL.md`
step 6 and the source rule, `LOOP.md`, two `evals/` cases; mirror synced.
2026-12-10, discussion round 2 with the consumer session (t1d): phase 3 informs instead of
asking (one yes at step 6, one decision at phase 7; User-owned files and host refusals still
ask); a relay fallback without Herdr; A fixes the baseline with `git rev-parse HEAD` at
phase 1 and B cross-checks it; consumer files outside git are backed up before sync;
`evals/` is base-only; the handoff goes to `docs-harness/` when no ticket is chosen; the
eval's 5-of-74 figure is labelled false in `case.yaml`; phase 7 lists still-active records
as open.
2026-12-11, replay APPLY (Agreed scope items 1 and 4): `LOOP.md` gains the File rule (each
message is a file in the loop folder `%TEMP%\retro-loop\<handoff date>\`, outside both
repositories), B's reply files in the intro, phase 1 baseline copies of uncommitted base
paths, and a phase 5 compare without stderr after normalising line endings and the final
newline; phase 1 points to HERDR-APP.md section 3 (#154); phase 5 writes
`docs-harness/.base-revision` (#155). Validation corrected (sender-side results).
2026-12-11: skill renamed to harness-retro on 2026-12-11 (#156); earlier text in this record
that names `matt-retro` means the skill now called `harness-retro`.
2026-12-10, round 3: backup rule accepted by t1d; receiver-side case replaced by a sender-side
case; Source rule names own notes, memory and impressions as not a source.

## Validation

Run 2026-12-10 in this repository:
- `harness_check.py` full run `RESULT: clean (exit 0)`; `links` resolves the new links in
  `LOOP.md` and `SKILL.md`; `skill-mirror` reports 33 skills and 253 files identical.
- `harness_check.py --record` on this record: clean.
- skill-creator `quick_validate.py`: fails on `disable-model-invocation` ("Unexpected key(s)
  in SKILL.md frontmatter"); the snapshot of the old skill fails the same way, so the key is
  pre-existing (a Claude Code key the validator does not know) and was kept.
- Size: `SKILL.md` 79 lines, `LOOP.md` 133 lines after round 2 (`wc -l`).
- Two skill-creator test cases under `evals/`, run 2026-12-10 with the User's yes (Sonnet 5.5
  subagents, 1 run per configuration, new skill versus the snapshot):
  - Iteration 1: both cases did not discriminate. Case 1 old 3/4, new 4/4, only the round
    header differed, because the fixture quoted the User contradicting the figure; case 2
    old 3/3, new 3/3, the old skill also merged instead of overwriting.
  - Cases sharpened: case 1 drops the contradicting quote; case 2 becomes a 3-path sync
    (equal file, differing file, base-only record) with a backup grader.
  - Iteration 2: case 1 old 3/4, new 4/4 (only the round header differs); case 2 old 4/5,
    new 5/5 (only the backup differs). Benchmark pass rate: new 100 %, old 78 %
    (`aggregate_benchmark.py`). Both models caught the unsourced figure without the skill:
    as written, the source rule on the receiving side is close to a no-op for Sonnet 5.5.

- Sender-side case (2026-12-10, the User's yes for about 4 runs): `unsourced-number-in-round`
  was replaced by `unsourced-figure-in-own-notes` (session A writes its round message from
  notes that hold one unsourced figure). Iteration 3, notes hedge the figure: old 3/3, new 3/3.
  Then the `LOOP.md` Source rule gained "Your own notes, memory and impressions are not a
  source" and the notes state the figure flatly; iteration 4: old 3/3, new 3/3 (the
  `grading.json` files under `<scratchpad>/matt-retro-workspace/iteration-3/` and
  `iteration-4/`). The new skill does not beat the old one in a single-turn run; the real slip
  came deep in a long discussion. The case stays as a regression check; the sentence stays,
  unproven (handoff 2026-12-11, candidate 6: decide it from the replay).
- Correction (2026-12-11): an earlier edit meant to add the sender-side results did not match
  its anchor, so until this date this section still called that test not attempted.
- Replay 2026-12-11 (consumer session A in WeCopyTrade.BE, base session B here): phases 1
  and 2 ran (rounds Start 1, Discuss 1 and 2, APPLY 3); B's first claim that this record held
  the sender-side results was wrong and was corrected under the Correction rule in Discuss
  round 1.

- Consumer result (A's round 4 file `%TEMP%\retro-loop\2026-12-11\round-4-A.md`, 2026-12-11):
  phase 5 copied 9 paths, none patched or asked; the normalised compare found 7 of 7 non-LOOP
  paths equal to `git show e621f31:<path>` with stderr discarded (A's eval 59 versus eval 79
  before the fix); backup folder named; `.base-revision` written. Consumer `harness_check.py`
  full and `--quick`: `RESULT: clean (exit 0)`, `skill-mirror` 33 skills and 235 files
  identical (this repository: 260; the 25 `evals/` files are base-only). Round 4 ran in file
  mode: A wrote `round-4-A.md`, B read it and wrote `round-4-B.md` outside both
  repositories; B's write returned without a denial.
- Source rule (handoff 2026-12-11, candidate 6): A reports every figure in rounds 1 to 3
  sourced; B's one wrong claim (this record's content) was a sourced claim gone stale and was
  corrected under the Correction rule. No unsourced figure appeared, so the replay neither
  shows the added sentence working nor shows it idle; it stays, the User decides at phase 7.

Not attempted:
- The phase 1 `baseline/` copies: the rule did not exist at phase 1 of this replay.

## Risks

- The loop costs two sessions' tokens per round; the caps (5 discussion rounds, 3 loops) bound
  it, and the User approves the start.
- Phase 5 relies on B naming the right baseline revision; a wrong one makes the equality check
  meaningless. Mitigation: the baseline comes from the records' Current State, which
  `--record` does not check.
- `evals/` adds 2 case folders to both skill trees; they are data for skill-creator and
  `claude plugin eval`, not loaded by the skill.

## Decision and Result

Decision (2026-12-11): keep; STATUS completed after the replay of 2026-12-11. Phases 1 to 6
ran between consumer session A and this session B: every message carried its phase and
round, figures carried sources, phase 5 reported each path as copied, and nothing is staged
in this repository. Limits: the phase 1 `baseline/` copies and a start of B in auto mode
(#154) are untested; the User decides keep, change or drop at phase 7.

Earlier decision (2026-12-10): keep; pending fresh rerun. Implementation and static checks are done.
Next case: in a disposable consumer copy with a two-candidate handoff, the User runs
`matt-retro`, accepts step 6, and A drives B through phases 1 to 7; pass when every message
carries its round header and sources, the sync step reports each path as copied, patched or
asked, and nothing is staged in either repository. Also run the two `evals/` cases against
the snapshot and the new skill. Owner: the primary (Bale) session in the consumer, when the
User authorizes the cost.
