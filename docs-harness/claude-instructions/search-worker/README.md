# Search worker steps

Step files for the Code Mode search worker that
[research-subagents.md](../research-subagents.md) switches on. Nothing in this folder
loads at session start: before the session's first search, research-subagents.md sends
you to the one file of the marked worker host.

- [terminal-panel.md](terminal-panel.md): both Terminal panel hosts (TUI + `--resume`,
  and `-p` + progress lines), run through [code-search-worker.ps1](../code-search-worker.ps1).
- [herdr.md](herdr.md): one worker kept for the session in a Herdr app space.

## Recover a failed search

State what failed and which evidence is missing. Ask one question covering
only the options that can answer it on this host. Wait for the User's choice.

- Retry the worker if the failure is recoverable, or switch to another
  available worker host. Use that host's steps above.
- Offer a Haiku Explore subagent at the marked effort when available.
- Offer a direct search only if the host permits that exact scope.
  With the Claude Code [gate](../../layers/layer-2/hooks/search-worker-gate/README.md)
  enforcing the worker switch, omit a main-session directory or repository
  search. If uncertain, leave it out. A User reply does not disable the gate.

The [ordinary exceptions](../research-subagents.md) still apply. Reading or
grepping one or two files the request names stays local. If no route works,
use the question to request a specific source or a narrower scope. Continue
independent work and leave the switches unchanged.

## User decisions

- 2026-11-24: Haiku 5.5 for every search; on failure ask the User.
- 2026-11-25: the Terminal panel hosts, TUI first.
- 2026-11-28: the script starts the worker with `--dangerously-skip-permissions`.
- 2026-11-29: the host steps moved here so they load only when a search runs.
- 2026-11-29: reading or grepping inside one or two files the request names stays in
  the session with the worker on too.
- 2026-11-29: a PreToolUse hook enforces the switch in Claude Code; the script sets
  `HARNESS_SEARCH_WORKER=1` so the worker is not blocked.
- 2026-11-29: the gate's canonical source and installer live in
  `layers/layer-2/hooks/search-worker-gate/`; a session installs it only after the User's yes.
- 2026-12-24: when the host denies the worker's start, use Haiku Explore without
  asking and report it in one line.

[Claude Instructions](../README.md)
