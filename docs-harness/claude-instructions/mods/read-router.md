# mod-read-router

Harness build of Read Router from `usage-mods` 0.1.0 by Nhật Anh AI, in the `claude-mods`
marketplace as `mod-read-router@claude-mods`. Install, update, remove and the originals:
[harness-usage-mods.md](harness-usage-mods.md). The study and the measurements behind it are in
[R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the live test of the originals against
this build is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md), and the
test on the FRD PDF is in
[live-tests/2026-12-11-frd-pdf/](../../../R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md).

Haiku summarises a big MCP connector result and keeps the raw text on disk; guides and artifacts
pass whole. File notes stay off until
`/mod-read-router files on` and never touch `.claude/`. Files under the project folder stay
whole unless `/mod-read-router files project on` (0.5.0, built; installed after the push and
update): then project files whose extension is in `/mod-read-router ext` (default .md .txt .html
.csv .log; `ext add|remove|default`) get notes too. Instruction files (AGENTS.md, CLAUDE.md,
skills, memory, settings, `.agents/`, `docs-harness/` outside `tickets/`) always pass whole.
Notes start at 10,000 tokens (`/mod-read-router min <tokens|default>`, kept for
every chat), and a Read the engine cut short passes whole. The User ranks accuracy above
token savings: file notes stay off until the User turns them on. The Helper hand-offs pane
opens on `/mod-read-router pane`, or at each hand-off after `/mod-read-router pane auto` (`pane on`);
`pane manual` is the default; `pane off` (0.7.0) sets it and also closes the open pane.

Since 0.8.0 each file note ends with a mark; a part whose reply the helper's token cap cut off
(no mark) loses its last unfinished line and carries a line naming the lines to read. The cap is
`words * 6 + 800` and the token estimate counts accented text at 2 characters a token (the
threshold stays a rough estimate). A whole-file Read the engine cuts at its 25,000-token cap passes
whole, since the mod sees only a partial read; `allow_large: true` or a range of 100 lines or more
gets notes.

Since 0.11.0 a script cuts the file into markdown sections and writes the note with real line
numbers (the 0.9.x line check is gone): a section of 600 characters or less is copied, a longer one
shows `Lx-Ly <heading>` and a helper summary. Notes are always English (0.11.1 to 0.11.5): a short
non-English section is translated line by line and the original is copied when the line count
differs. A summary is lossy: read the exact lines before quoting or editing. Settings: `max <tokens>|off`
(0.10.0 ceiling), `words <n>` (100), `words long <n>` (180, sections over 3,000 characters),
`words cut <n>` (260), `words default`. The pane also shows three tiles (0.9.0). The token
estimate under-counts Vietnamese by about half, so a large Vietnamese file may pass whole.

Source folder: `mod-read-router/` in `lxbachit03/claude-mods`. Log: `~/.claude/usage-mods-harness/`.

[Claude Code mods](README.md)
