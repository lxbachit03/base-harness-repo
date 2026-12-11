# harness-usage-mods

Three mods in the `claude-mods` marketplace: Harness builds of Read Router,
Sub-agent Router and Effort Optimizer from `usage-mods` 0.1.0 by Nhật Anh AI. The study
and the measurements behind them are in [R&D/usage-mods-research/](../../../R&D/usage-mods-research/);
the changes from 0.1.0 are in the repository's `README.md`, and the live test of the
originals against these builds is in
[live-tests/2026-12-11/](../../../R&D/usage-mods-research/live-tests/2026-12-11/README.md); the read-router test on the
FRD PDF is in [live-tests/2026-12-11-frd-pdf/](../../../R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md).

- `read-router@claude-mods`: Haiku summarises a big MCP connector result and keeps
  the raw text on disk; guides and artifacts pass whole. File notes stay off until
  `/read-router files on` and never touch `.claude/`. Files under the project folder stay
  whole unless `/read-router files project on` (0.5.0, built; installed after the push and
  update): then project files whose extension is in `/read-router ext` (default .md .txt .html
  .csv .log; `ext add|remove|default`) get notes too. Instruction files (AGENTS.md, CLAUDE.md,
  skills, memory, settings, `.agents/`, `docs-harness/` outside `tickets/`) always pass whole.
  Notes start at 10,000 tokens (`/read-router min <tokens|default>`, kept for
  every chat), and a Read the engine cut short passes whole. The User ranks accuracy above
  token savings: file notes stay off until the User turns them on. The Helper hand-offs pane
  opens on `/read-router pane`, or at each hand-off after `/read-router pane auto` (`pane on`);
  `pane manual` (`pane off`) is the default.
- `subagent-router@claude-mods`: Haiku picks the model of a built-in subagent that
  nobody chose a model for. A model the caller or a Harness rule sets is never changed.
- `effort-optimizer@claude-mods` (new code): a judge model picks the effort (low to max,
  lower or higher than the session's) for each typed prompt of three words or more. That
  turn runs at the pick and the status line shows it; the next turn starts at the session's
  level again. It never runs `/effort`, never writes settings, and is idle in workers,
  `-p` runs and subagents. The judge is Haiku at effort low until the User picks another:
  `/effort-optimizer judge <model|default>` and `judge-effort <level|default>`, kept for
  every chat; a chosen judge that gives no answer falls back to Haiku. The judge call has no
  time limit.

- Plugins: `<mod>@claude-mods`, user scope; `claude plugin list` shows each version. Logs:
  `~/.claude/usage-mods-harness/`.
- Source: private GitHub repository `lxbachit03/claude-mods`, folders `read-router/`,
  `subagent-router/` and `effort-optimizer/` (the same marketplace as
  [cache-watch](cache-watch.md)).
- The User installed them on 2026-12-11 to try them, and turns off any mod that does not
  suit. Each mod's command with `off` stops it; `claude plugin disable <mod>@claude-mods`
  unloads it.

Every step below needs the User's yes for these mods in this session (see
[README.md](README.md)).

## Install

1. The repository is private: the machine needs a git credential for github.com that can
   read it. Check with `git ls-remote https://github.com/lxbachit03/claude-mods.git`;
   "Repository not found" means no access. Then stop and tell the User; the User signs in,
   never you.
2. `claude plugin marketplace add lxbachit03/claude-mods` (skip when
   `claude plugin marketplace list` already shows `claude-mods`).
3. `claude plugin install <mod>@claude-mods --scope user` for each mod the User chose.
4. Done when `claude plugin list` shows each chosen mod enabled. The mods load in sessions
   started after the install, or after `/reload-plugins`.

## Update

Change the mod in the repository, raise `version` in its `.claude-plugin/plugin.json`, run
`claude plugin validate <mod folder>` and push. Then `claude plugin marketplace update
claude-mods` and `claude plugin update <mod>@claude-mods`.

## Remove

`claude plugin uninstall <mod>@claude-mods`. Remove the marketplace only when the User asks,
since cache-watch comes from it too. The data in `~/.claude/usage-mods-harness/` stays until
the User deletes it.

## The originals (nhatanhai-*)

The unchanged originals (`usage-mods` 0.1.0, names prefixed `nhatanhai-`) are installed
from the local marketplace `nhatanhai-usage-mods` at
`C:/Users/DEV/.claude/local-marketplaces/nhatanhai-usage-mods/` for side-by-side use. They
are not Harness mods: the session-start check does not offer them.

- Keep one mod of each pair enabled (`read-router` or `nhatanhai-read-router`, and so on):
  both of a pair act on the same events.
- While `nhatanhai-read-router` is enabled, a whole-file Read of a file over about 2,000
  tokens, `docs-harness/INDEX.md` included, returns Haiku notes instead of the file. Read
  Harness files in ranges (`offset` and `limit`, under 100 lines) or with `cat`; both pass
  whole.
- `nhatanhai-effort-optimizer` switches with `/effort`, which saves the level as the User's
  default for new sessions.
- Remove: `claude plugin uninstall nhatanhai-<mod>@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when none is left.
