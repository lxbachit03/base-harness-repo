# mod-effort-optimizer

New code in the `claude-mods` marketplace as `mod-effort-optimizer@claude-mods`; the idea comes from the
Effort Optimizer of `usage-mods` 0.1.0 by Nhật Anh AI. Install, update, remove and the originals:
[harness-usage-mods.md](harness-usage-mods.md). The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md).

A judge model picks the effort (low to max, lower or higher than the session's) for each typed
prompt of three words or more. That turn runs at the pick and the status line shows it; the next
turn starts at the session's level again. It never runs `/effort`, never writes settings, and is
idle in workers, `-p` runs and subagents. It runs in the terminal and in the desktop app (0.6.0): the
desktop app is an SDK host, so `isInteractive` is false there and its prompts have kind `sdk`, as in a
`-p` run; a prompt counts as typed by a person when its kind is `composer` or `bridge`, or
`sdk` with a client surface attached (a `-p` run has none). The first skipped prompt of a
session is logged with its kind and surfaces, and `/mod-effort-optimizer` prints them. Before
0.6.0 the mod stayed idle in the desktop app. The judge is Haiku at effort low until the User picks another:
`/mod-effort-optimizer judge <model|default>` and `judge-effort <level|default>`, kept for
every chat; a chosen judge that gives no answer falls back to Haiku. The judge call has no
time limit.

Source folder: `mod-effort-optimizer/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

[Claude Code mods](README.md)
