# Harness Improvement Resource

ID: #110_IMPROVE_HARNESS_1128
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Start the Code Mode search worker with --dangerously-skip-permissions
CREATED: 2026-11-28
STATUS: active
REFERENCES:
- docs-harness/claude-instructions/research-subagents.md
- docs-harness/claude-instructions/code-search-worker.ps1
- docs-harness/harness-improvements/1125-code-mode-worker-terminal-panel.md

## Objective

Every start of the Code Mode search worker (Terminal panel TUI, Terminal panel `-p`,
Herdr app space) passes `--dangerously-skip-permissions`, so the worker raises no
permission prompt. `--disallowedTools Edit Write NotebookEdit Agent` stays.

## Purposes

- [x] A search worker never stops at a permission prompt that the User must answer
  (User request, 2026-11-28: "thêm flag `--dangerously-skip-permissions` khi khởi động
  claude với Code Mode").

## Current State

Baseline: `main` at `7e35714`; the only other change is the User's
`docs-harness/HERDR-APP.md`, left untouched. `code-search-worker.ps1` starts the TUI
with `--permission-mode default` (record #106, chose it because the TUI otherwise
inherited the User's auto mode) and `-p` with no permission flag; the Herdr steps say
"with no permission flag". All three steps tell the coordinator that a permission prompt
is the User's to answer.

## Proposed Improvement

- Script: TUI replaces `--permission-mode default` with `--dangerously-skip-permissions`;
  `-p` adds it.
- `research-subagents.md`: the script description, the Herdr start command and the
  three permission-prompt lines follow the flag.

## Scope

Changes only the worker's permission flag and the lines that describe it. The tool
denials, the read-only brief and `git status --short` after each answer stay.

## Progress

2026-11-28: record created; script and instruction edited.

## Validation

- Harness check clean.
- Replay (pending): one TUI search on the new flag shows the bypass banner, answers
  with `DONE-<N>`, and `git status --short` is unchanged.

## Risks

- The worker keeps Bash and Code Mode JavaScript, which could write files with no
  prompt. Mitigation: the brief says "write nothing", Edit/Write/NotebookEdit/Agent stay
  denied, and the coordinator runs `git status --short` after every answer.

## Decision and Result

Pending fresh rerun. Keep. Next case: the next Code Mode search in a session, owner
the coordinator of that session.
