# Harness Improvement Resource

ID: #168_IMPROVE_HARNESS_1213
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Keep replay arms out of Claude's temp folder so replays load AGENTS.md
CREATED: 2026-12-13
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/scripts/replay_arms.py
- .agents/skills/improve-harness/SKILL.md
- harness-improvements/1213-codex-worker-in-herdr-app.md

## Objective

`replay_arms.py` refuses an `--out` folder inside Claude's temp folder (`<temp>/claude`),
where a `claude -p` replay gets no project instructions, and names a folder that works; the
improve-harness skill asks for such a folder.

## Purposes

- [x] Make every fresh-session replay load `AGENTS.md`, so its result measures the Harness
  rather than a session with no project instructions.

## Current State

Baseline: `D:/repos/base-harness-repo`, branch `main`, revision `8458d70`, clean tree.
Request (2026-12-13): the User accepted the proposal to fix replays that skipped the INDEX
("làm theo đề xuất đi").

Evidence, 2026-12-13, Claude Code with `cc-plugin-agents-md@builtin` enabled, Haiku
`claude -p --tools Read`, prompt asking for the first heading of any AGENTS.md or CLAUDE.md
in context:

- In the replay copy `<temp>/claude/s/<id>/scratchpad/replay-167/run-B2`: `NONE`. Also
  `NONE` after `git init` there, and after adding a `CLAUDE.md` holding `@AGENTS.md`.
- In `D:/repos/base-harness-repo`: `# Agent Instructions`.
- In `<temp>/harness-agents-md-probe` holding only `AGENTS.md`: `# Agent Instructions`.

So Claude Code loads no project instructions under `<temp>/claude` (the session scratchpad
sits there). In the #167 replay, run with `--out` in the scratchpad, 2 of 4 Haiku runs read no
file at all. `out_dir()` told a writer inside the repository to "use the scratchpad", and the
skill says `--out <scratch dir>`.

## Proposed Improvement

In `out_dir()`, also reject a folder inside `<temp>/claude`, with a message naming
`<temp>/harness-replay/<name>`; change the repository message the same way; in SKILL.md step
3 ask for a folder outside the repository and outside Claude's temp folder. Mirror both
files in `.claude/skills`.

## Scope

`replay_arms.py` and the improve-harness `SKILL.md` in both skill trees, this record and its
README entry. Earlier replays that used the scratchpad are not rerun here.

## Progress

2026-12-13: evidence above; script and skill edited.

## Validation

- `prepare --out <scratchpad>/x` exits 2 with the new message; `prepare --out
  <temp>/harness-replay/<name>` succeeds.
- A replay from that folder: each run's answer shows it read `AGENTS.md` instructions.
- `harness_check.py` full run and `--record`.

## Risks

The rule rests on one observed folder: another host temp layout may differ. The check is
narrow (`<temp>/claude` only), so it blocks no other folder.

## Decision and Result

Keep. Checks on 2026-12-13 after the edit:

- `prepare --out <temp>/claude/s/<id>/scratchpad/x` exited 2: "--out ... is inside
  ...\Temp\claude, where a claude -p run loads no AGENTS.md; use ...\Temp\harness-replay\<name>".
- `prepare --out <temp>/harness-replay/r168` exited 0 (arm A `8458d70`, arm B the working tree).
- Replay of the #167 prompt (orchestrate a read-only Codex worker through HAD, print the
  question, the commands and `EFFORT=...; PERM=...`), arm B, 2 Haiku runs, $0.50 cap, total
  $0.0289: both runs took 20 turns, ran the Session retrieval (`RESULT: clean`, gate
  `current`) and printed `EFFORT=low; PERM=--yolo` with the HAD steps of HERDR-APP.md. The
  same prompt from the scratchpad (#167) gave 1–2 turns and 2 of 4 runs read no file.
  B2 asked for the model only, as the `auto` rule says; B1 also asked whether it may pick the
  effort.

Limits: noticed, not touched: earlier records whose replays ran from the scratchpad may hold
results from sessions without `AGENTS.md`; they are not rerun here. Only Windows and the
`<temp>/claude` folder were observed.
