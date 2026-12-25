# Harness Improvement Resource

ID: #246_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Install and run the whole target in every rnd study
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/rnd/SKILL.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- harness-improvements/1225-original-teach-anatomy-visual-explainer.md

## Objective

An `rnd` study installs the complete target in a trial copy, runs its main features, and plans
the integration from the complete target instead of from reading alone.

## Purposes

- [x] Research to the end before deciding (User, 2026-12-26: "khi mà research R&D thì hãy
  research cho tới cùng, có nghĩa là cứ cài đầy đủ theo cái repo, xong rồi mình sẽ nghiên cứu
  tích hợp vào cái harness repo hiện tại, chứ không phải là theo kiểu an toàn như vậy").

## Current State

Baseline: `main` at `7d054f9`, clean. `rnd` said "It installs nothing, runs none of the target's
code", and its note brief and evals repeated it. Verdicts rested on reading. One effect the
User named: the adapted `visual-explainer` (#233) lacks the fonts, video, PPTX and MCP of upstream.

## Proposed Improvement

- Step 1 lists everything the full install needs and asks once for the whole list. #009 asks for
  specific authority for installs, and a skill cannot grant it.
- New step 4: trial copy, complete and unmodified install, every documented feature marked ran,
  failed or not run.
- Step 5: plan the integration from the complete target, change only proven clashes, and let
  the User decide each part to leave out. A risk alone is no reason to cut.

## Scope

`rnd` in both mirrors, its line in `docs/tools/codex/README.md`, this record and its list entry.
#009, INDEX and other skills stay as they are.

## Progress

2026-12-26: record created; skill, references and evals changed.

## Validation

- `harness_check.py` full: `RESULT: clean`, mirrors identical.
- Fresh replays, one Sonnet 5.6 subagent each, in an isolated copy with the changed skill:
  - Step 1 for `nicobailon/visual-explainer`: one message with every optional part (MCP, PPTX,
    video, `ffmpeg`, npm packages, host folders, voice keys) and one question for the whole
    list. It installed nothing before an answer.
  - Steps 4 and 5 for `grill-me` with the install approved: both skill folders installed
    whole in a trial copy, a table of ran and not run features with what was missing, an
    integration plan with no part left out, verdict Pilot.
- The replays named unclear points. Added after them: the meaning of "whole", earlier work and
  targets already installed, uncommitted changes, taken names, how to run a skill, and where
  `trial.md` starts.

Not run: the skill after those additions, a complete study, a trial with real packages or global
installs, and the changed evals. No formal claim is affected.

## Risks

- A trial runs outside code on this machine. The scratch copy keeps files apart but is no
  sandbox. The install list, the script reading and the backups stay for that reason.
- Studies take longer and cost more.

## Decision and Result

Keep; completed 2026-12-26. Limits: see "Not run" above.
