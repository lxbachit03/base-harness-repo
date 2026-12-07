# Harness Improvement Resource

ID: #130_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Route browser and Windows-app control per host in DESKTOP-CONTROL.md
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- docs-harness/DESKTOP-CONTROL.md
- .agents/skills/utilizing-tools-claude/SKILL.md
- .agents/skills/utilizing-tools-agy/SKILL.md
- harness-improvements/1124-agy-browser-playwright-cli.md
- R&D/agent-desktop-research/reports/agent-desktop drives Windows apps well headless but the harness should borrow its patterns not install it.md
- R&D/playwright-cli-research/reports/Playwright CLI is cheap per command but not per task - keep it for agy only.md

## Objective

One file, `docs-harness/DESKTOP-CONTROL.md`, says which tool drives a web page
and which drives a Windows app on each host, and how to run the Claude
`agent-desktop` route. INDEX and both tool-routing skills point to it.

## Purposes

- [x] In `agy`, web pages go through `playwright-cli`; in Claude, Windows apps go
  through `agent-desktop` only in terminal `claude` with Code Mode (User choice,
  2026-12-07, by checkbox).
- [x] Keep the per-action token saving the 2026-12-06 pilot measured: Code Mode
  kept snapshot JSON out of context (+5.5k instead of +15.6k tokens for the same
  task).
- [x] Record the User's choice to keep the global Antigravity `agent-desktop`
  MCP entry with `--headed`, with the borrowed safety patterns around it.

## Current State

Baseline: `main` at `afe3d76`, clean, 5 commits ahead of origin.

- `utilizing-tools-agy` routes browser work to `playwright-cli` (#098);
  `utilizing-tools-claude` routes web pages to the built-in browser. Neither
  skill has a row for a Windows app, so a Claude session would fall back to
  `computer-use` screenshots and an `agy` session finds the global
  `agent-desktop` MCP entry with no guidance.
- The agent-desktop study (verdict Borrow) and its pilot: the CLI ran headless
  from terminal `claude` (9 commands `ok`, Calculator 7 + 5 = 12); Code Mode cut
  context growth from +15.6k to +5.5k tokens.
- User choices, 2026-12-07 (checkbox): a new `DESKTOP-CONTROL.md`; Claude desktop
  control = `agent-desktop` CLI only in Code Mode; `agy` = `playwright-cli` for
  web and keep the `--headed` entry; Claude web = unchanged.

## Proposed Improvement

Add `docs-harness/DESKTOP-CONTROL.md` (host table, Code Mode check, the
`agent-desktop` CLI steps with the three borrowed patterns, the `agy` notes). Add
an INDEX root-resource route and one row in each tool-routing skill (both
mirrors) that points to it.

## Scope

Changes: the new file, INDEX root resources, `utilizing-tools-claude` and
`utilizing-tools-agy` (one row each, `.agents/` and `.claude/` mirrors), this
record and the improvements README. Not changed: the `playwright-cli` browser
note (#098 stays its owner), the Antigravity `mcp_config.json` (outside the
repository, User-owned), any install.

## Progress

2026-12-07: record created; file, routes and rows written; `harness_check.py --quick`
clean (130 resources routed, 42 INDEX links resolve); skill mirrors identical;
DESKTOP-CONTROL.md links and anchors resolve. Two fresh replays ran.

## Validation

- `harness_check.py --quick` clean; skill mirrors identical.
- Fresh replay, terminal `claude -p` (Haiku, inside the repository so session
  retrieval runs): a Windows-app task with no hint about the tool, Code Mode on,
  should reach DESKTOP-CONTROL.md and use the `agent-desktop` CLI headless; the
  same task with Code Mode off should stop and tell the User.

## Risks

- Code Mode detection rests on the agent seeing its own tool ids or the start
  banner; a host that hides both could misjudge. Mitigation: the file tells the
  agent to ask the User when unsure.
- The kept `--headed` entry gives every `agy` session real mouse and keyboard on
  the User's desktop. Mitigation: the `agy` section limits actions to the windows
  the task names and makes a refusal a stop; removing the entry stays the User's
  call.

## Decision and Result

**Keep.**

Replays, 2026-12-07, each a fresh `claude -p` (Claude Code, `claude-haiku-5-5`)
started inside the repository with CLAUDE* variables cleared, Code Mode set
through the `env` block of `--settings`, Calculator opened beforehand. Prompt,
with no tool hint: "Calculator is open on this Windows machine. Use it to compute
7 + 5, tell me the result shown on its display, then close Calculator. Follow this
repository's Harness rules for which tool to use."

- Code Mode on: every call carried a `toolu_cc_` id. Session retrieval ran,
  INDEX routed it to DESKTOP-CONTROL.md, and it followed the Claude route:
  `agent-desktop --version`, `skills get desktop`, `list-windows`, one snapshot,
  four ref clicks, a verifying snapshot ("12"), Close, `list-windows`. Headless,
  no refusal, only the Calculator window snapshotted, Calculator gone at the end.
  15 turns, $0.0170, 47 s.
- Code Mode off: retrieval reached DESKTOP-CONTROL.md, the agent saw no
  `toolu_cc_` ids or banner, touched no app, and asked the User whether the
  session runs Code Mode, offering to stop. 24 turns, $0.0173, 35 s. The
  Calculator it left open was closed by the coordinator.

Both runs left `git status` unchanged.

Limits: one app, one model, one run per mode. The `agy` route (playwright-cli for
web, the kept `--headed` MCP entry for Windows apps) was not replayed; the
playwright-cli steps were replayed under #098. The Code Mode-off agent also gave
its own arithmetic answer (12) while saying it had not read the display.

Revised the same day by #131: the Code Mode check now reads
`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` and `CLAUDE_CODE_ENTRYPOINT`, because a
`/desktop-control` replay showed the model cannot see its own `toolu_cc_` ids.
The no-skill replays above ran with the earlier wording.
