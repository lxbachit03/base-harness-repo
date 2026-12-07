# Harness Improvement Resource

ID: #131_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add a user-invoked desktop-control skill that runs a UI task by DESKTOP-CONTROL.md
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- .agents/skills/desktop-control/SKILL.md
- docs-harness/DESKTOP-CONTROL.md
- harness-improvements/1207-desktop-control-routing.md
- docs/tools/claude/README.md

## Objective

The User types `/desktop-control <task>` to have the agent drive a web page or a
Windows app with the tool DESKTOP-CONTROL.md names for the current host, verify
the result and report it.

## Purposes

- [x] Give the User one name to call when a task needs UI control (User request,
  2026-12-07: "tạo ra 1 skill để làm việc này (khi cần thì tôi sẽ gọi skill để
  trigger)").
- [x] Add no always-loaded text: the skill is user-invoked, and DESKTOP-CONTROL.md
  stays the single owner of the host table and tool steps (#130).

## Current State

Baseline: `main` at `afe3d76` plus the uncommitted #130 change (DESKTOP-CONTROL.md,
INDEX route, one row in each tool-routing skill), `harness_check.py --quick`
clean. A desktop task reaches DESKTOP-CONTROL.md only through INDEX routing; the
User has no command to call it directly.

## Proposed Improvement

Add `desktop-control` (`disable-model-invocation: true`) to `.agents/skills/` and
`.claude/skills/`: take the task, find the host's route in DESKTOP-CONTROL.md,
run it, verify, close what it opened, report. List it among the user-invoked
skills in `docs/tools/claude/README.md` §7.3.

## Scope

Changes: the skill (both mirrors), the skill list in `docs/tools/claude/README.md`,
this record and the improvements README; after replay 1, the Code Mode check in
DESKTOP-CONTROL.md. Not changed: any install or host configuration.

## Progress

2026-12-07: record created; skill written in both mirrors and listed in
`docs/tools/claude/README.md` §7.3 (33 skills). Full `harness_check.py`:
`skill-mirror` 33 skills identical, IDs #001–#131 unique; its only drift is 30
pre-existing broken links inside the `mock-sources/YGZ-harness-replay` clone.
Replay 1 failed (see below); the Code Mode check in DESKTOP-CONTROL.md (#130)
was rewritten to read two environment variables, and replay 2 passed.

## Validation

- `harness_check.py --quick` clean; skill mirrors identical.
- Fresh replay: `claude -p "/desktop-control …"` (Haiku, Code Mode on, inside the
  repository) on the Calculator task; it should use the `agent-desktop` CLI
  headless, verify the display and close Calculator.

## Risks

- A second document about the same routing could drift from DESKTOP-CONTROL.md.
  Mitigation: the skill names no tool and copies no step; it reads the file.

## Decision and Result

**Keep.**

Replays, 2026-12-07: fresh `claude -p` (`claude-haiku-5-5`) inside the
repository, CLAUDE* variables cleared, Code Mode on through `--settings`,
Calculator open, prompt `/desktop-control Calculator is open on this Windows
machine. Compute 7 + 5 in it, tell me the result shown on its display, then
close Calculator.`

- Replay 1: the skill loaded and the agent reached DESKTOP-CONTROL.md, but it
  stopped before touching Calculator: it could not confirm Code Mode, because the
  old check named tool ids (`toolu_cc_`) and a start banner that the model does
  not see. 5 turns, $0.0087.
- Probe: a terminal `claude -p` shell shows `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`
  as `1` or `0` following `--settings`, and `CLAUDE_CODE_ENTRYPOINT=sdk-cli`. The
  Claude desktop app shell shows the flag `1` (from `~/.claude/settings.json`)
  with `CLAUDE_CODE_ENTRYPOINT=claude-desktop`. The check now reads both.
- Replay 2: `printenv` gave `1` and `sdk-cli`; the agent ran `agent-desktop
  --version`, `skills get desktop`, `list-windows`, ref clicks 7 + 5 =, each
  verified by a fresh snapshot ("12"), clicked Close and confirmed by
  `list-windows`. Headless, no refusal, only Calculator snapshotted. 17 turns,
  $0.0117, 56 s. `git status` unchanged; no Calculator left.

Limits: one app, one model; the interactive terminal entrypoint value `cli` is
taken from Claude Code's naming, not measured; the agent took two snapshots
after some clicks where one would do; the `agy` route was not replayed.
