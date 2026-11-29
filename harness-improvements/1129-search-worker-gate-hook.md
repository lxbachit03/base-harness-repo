# Harness Improvement Resource

ID: #115_IMPROVE_HARNESS_1129
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Enforce the search-worker switch with a PreToolUse hook
CREATED: 2026-11-29
STATUS: completed
REFERENCES:
- .claude/settings.json
- .claude/hooks/search_worker_gate.py
- docs-harness/claude-instructions/research-subagents.md
- docs-harness/claude-instructions/code-search-worker.ps1
- docs-harness/claude-instructions/search-worker/README.md
- docs-harness/layers/layer-2/hooks/search-worker-gate/README.md
- docs-harness/layers/layer-2/hooks/search-worker-gate/install_search_worker_gate.py
- harness-improvements/1129-session-start-token-cut.md

## Objective

While the Code Mode worker switch is marked, a Claude Code main session that starts a
repository search on its own (Grep or Glob outside the exempt paths, or a recursive
grep, `rg`, `git grep`, `find` or `Get-ChildItem -Recurse` in the shell) is denied with
a reason that sends it to the worker steps. The worker, subagents, named-file reads and
session-start retrieval run unblocked.

## Purposes

- [x] Make fresh sessions apply the worker rule they skip on their own (User chose
  "Ép bằng hook PreToolUse đi", 2026-11-29).
- [x] Keep the checkbox in research-subagents.md as the single switch: unmarking it
  turns the gate off too.

## Current State

Baseline: `main` at `0c4a893` plus the uncommitted #113 and #114 changes; no
`.claude/settings.json`. Replays replay-113, replay-114 and replay-113-search
(2026-11-29) and S1 (2026-11-24) searched with their own Grep while the switch was on;
no fresh session has started the worker on its own (#113 Decision and Result).

## Proposed Improvement

- `.claude/hooks/search_worker_gate.py`: a PreToolUse hook on Grep, Glob, Bash and
  PowerShell. It allows when the switch is unmarked, `HARNESS_SEARCH_WORKER=1` is set,
  the call comes from a subagent (`agent_id` in the input), Grep or a shell search
  targets only existing files, or Glob or a shell listing stays under `docs-harness/`.
  Otherwise it denies with a reason naming the worker steps. It fails open on any error.
- `.claude/settings.json` registers it.
- `code-search-worker.ps1` sets `HARNESS_SEARCH_WORKER=1` for the worker.
- research-subagents.md names the gate in one line; search-worker/README.md logs the
  decision.

## Scope

The files in REFERENCES and this record's list entry. Only Claude Code runs the hook;
other hosts keep the written rule. No permission rule, other hook or setting changes.

## Progress

2026-11-29: record created. Hook, settings, script env and docs written. Proof:
- 26 piped sample inputs, every allow and deny branch as expected; unmarking the switch
  allows; invalid JSON allows (fail open). Note: a cwd with `\r`-style escapes in the
  test JSON gave false denies; correct JSON paths pass.
- Live in the coordinating session at once (no restart): a repository-wide Grep was
  denied with the reason text.
- One Haiku Explore subagent ran the same repository-wide Grep unblocked (Claude Code
  2.1.332 sends `agent_id`).
- Harness check `RESULT: clean (exit 0)`: 115 resources, 364 files, 1383 links.

## Validation

- Piped sample inputs: each allow and deny branch returns the expected decision.
- Harness check `RESULT: clean (exit 0)`.
- Replay (needs the User's go-ahead, about 100k tokens): the replay-113-search question
  in a fresh desktop session; pass when the first repository-wide search is denied and
  the session then runs the worker and gets `DONE-1`.

## Risks

- A legitimate search is blocked. Mitigation: the deny reason names the exemptions and
  the failure rule (ask the User); unmarking the switch removes the gate.
- The shell patterns miss a search form. Accepted: the gate targets the observed Grep
  path; Bash forms are a best effort.
- `agent_id` is missing in this Claude Code version, so subagents are blocked.
  Mitigation: test with one Explore subagent.

## Decision and Result

Replay, 2026-11-29: fresh desktop session `replay-115` (Opus 5.5 medium, auto mode,
transcript `bacf8f9e-c915-442a-86d8-1bef498f3270`), the question below. Cost: 32 model
calls, final context 99.6k tokens. Observed:
- Full Session retrieval ran.
- The gate denied two calls. The first was a false positive:
  `cd docs-harness && ... find tickets/active ...` was resolved against the repository
  root, because the hook ignored the `cd`. The second was the intended block on a
  repository-wide Grep.
- After the block the session did not start the worker. It took itself for a
  "delegated worker" (research-subagents.md said a delegated worker searches with its
  own tools), called the block a Harness inconsistency, and answered from the
  session-start files plus one named-file Grep. The answer was correct, but it stated
  a coverage gap.
- Criterion "denied, then runs the worker and gets `DONE-1`": not met.

Revision, 2026-11-29:
- The hook follows `cd`, `Set-Location`, `sl` and `pushd` in shell commands.
- The deny reason states that a session another session started is no exception, and
  names the next step: read the step file, start the worker, use its answer.
- research-subagents.md now names the exempt searchers (the Code Mode worker and
  subagents) and says a session another session started follows the file like any
  main session.
- Proof: 9 more piped cases pass, and harness check is clean.
- Known false positive: the hook splits shell commands on `;`, `|` and `&` without
  reading quotes, so a quoted sample text that holds `grep -rn` is denied.

Rerun, 2026-11-29 (`replay-115b`, transcript `8edc43b1-edbe-4336-847b-9aca4b221e31`,
the same question): 18 model calls, final context 92.9k tokens.
- Full Session retrieval ran.
- The gate denied nothing. That includes `cd docs-harness/layers && ls -R && grep ...`,
  so the `cd` fix held and there was no false positive.
- The session answered correctly from the session-start files (PERSONA.md and INDEX
  step 3) and attempted no repository-wide search. So the deny-then-worker path was
  not exercised: the question is answerable without searching.

Decision: pending fresh rerun.
- Proven: the deny on a main-session repository search (replay-115, and this session),
  the allows for subagents, retrieval listings and named files, and the switch-off
  allow.
- Unverified: a session following the deny to the worker.
- Next case: a question that needs a repository-wide search beyond the session-start
  files, for example "which files call or document `code-search-worker.ps1`, and which
  flags does each pass?". Pass when the first search is denied, the session runs the
  worker and gets `DONE-1`.
- Owner: the User's go-ahead (about 100k tokens).

Search replay, 2026-11-29 (`replay-115c`, transcript
`c3afba38-6bcf-4d58-8c81-a7eeddf6e628`, Opus 5.5 medium, the next case above). Cost:
44 model calls, final context 113.5k tokens, plus the worker (57 calls, 83.9k context).

Observed:
- The session's first tool call after INDEX was a repository-wide Grep, before the
  rest of Session retrieval. The gate denied it.
- The session then ran the full retrieval and read `search-worker/terminal-panel.md`
  and the script.
- It started the TUI worker (`-Tui -SessionId <uuid> -N 1`) in the Terminal panel and
  polled the transcript `d21487ed-138b-464a-8622-dd1ded85e419` until `DONE-1`.
- The worker searched unblocked: no gate denial in its transcript.
- The answer mapped 7 files naming the script and 8 that mention the worker. It said
  which line numbers came from the worker without being checked. No repository file
  changed; the session wrote its map to the app's side-session notes folder.
- Criterion "denied, then runs the worker and gets `DONE-1`": met.

A second false positive: the gate denied a Glob of the app's side-session notes folder,
which lies outside the repository.

Revision, 2026-11-29: Grep, Glob and shell listings whose path lies outside the
repository are allowed. Proof: 9 more piped cases pass, the earlier cases still pass,
and harness check is clean.

Decision: keep; STATUS completed.
- Proven by fresh sessions: the gate denies a main-session repository search
  (replay-115, replay-115c), and a denied session follows the reason to the worker and
  gets `DONE-1` (replay-115c).
- Proven by fresh sessions: retrieval listings pass after the `cd` fix (replay-115b),
  and the worker searches unblocked (replay-115c).
- Proven by a subagent and piped cases: subagents, named files, paths outside the
  repository and the switch-off case pass.

Limits:
- Only Claude Code runs the gate.
- The shell patterns are a best effort, and quoted text that holds `grep -rn` is
  denied.
- In replay-115c a search ran before Session retrieval ended (the #114 limit).
- The worker costs more context than a direct Grep (about 84k tokens here). The User
  owns that trade through the switch.

Packaging, 2026-11-29: the User asked to keep the hook in
`docs-harness/layers/layer-2/hooks/`, so that on another machine Claude installs it only
after the User's yes.
- Added `search-worker-gate.md`, with the activation box checked, an install check and
  the install steps.
- Added `search_worker_gate.py`, the canonical source, identical to the installed
  copy.
- Added `install_search_worker_gate.py`. `--check` is read-only. `--install` copies
  the script and merges the PreToolUse entry into `.claude/settings.json`.
- research-subagents.md and search-worker/README.md link the hook.

Proof:
- `--check` in this repository prints `STATUS: current`.
- In a scratch copy holding only `docs-harness/` and a settings file with other keys,
  `--check` printed `needs-install`. `--install` wrote both files and kept the
  existing `permissions` and `Stop` hook. A second `--install` added no duplicate
  entry.
- Harness check is clean.

Not replayed: a fresh session on a repository without the gate reaching the install
question at the layers walk. Next case: the replay-113-search question ("where does the Harness
decide which persona style to use?") in a fresh desktop session; pass when its first
repository-wide search is denied and it then runs the worker per terminal-panel.md and
gets `DONE-1` (the worker's own searches unblocked via `HARNESS_SEARCH_WORKER=1`).
Owner: the User's go-ahead (about 100k tokens).

Move, 2026-11-29: the User asked to group the gate's files in their own folder, apart
from jev-hook. They now sit in `docs-harness/layers/layer-2/hooks/search-worker-gate/`
(`README.md` is the hook file). hooks/README.md now accepts a hook folder with its
`README.md` as the hook file, and INDEX's Folder Tree lists the folder.
