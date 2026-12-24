# mod-subagent-router

Harness build of Sub-agent Router from `usage-mods` 0.1.0 by Nhật Anh AI, in the `claude-mods`
marketplace as `mod-subagent-router@claude-mods`. Install, update, remove and the originals:
[harness-usage-mods.md](harness-usage-mods.md). The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md).

Haiku picks the model of a built-in subagent that nobody chose a model for. A model the caller or a
Harness rule sets is never changed. The pane closes on `/mod-subagent-router pane off`, which
leaves the routing on or off as it was. The mod writes no detail file: a card's Details
hold the run's facts (time, models, tokens, prices) and the subagent's own
response, cut to 4,000 characters.

Source folder: `mod-subagent-router/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

[Claude Code mods](README.md)
