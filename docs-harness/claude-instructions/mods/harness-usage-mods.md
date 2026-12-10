# harness-usage-mods

Three mods in one local marketplace, `harness-usage-mods`: Harness builds of Read Router,
Sub-agent Router and Effort Optimizer from `usage-mods` 0.1.0 by Nhật Anh AI. The study
and the measurements behind them are in [R&D/usage-mods-research/](../../../R&D/usage-mods-research/);
the changes from 0.1.0 are in the marketplace's `README.md`.

- `read-router@harness-usage-mods`: Haiku summarises a big MCP connector result and keeps
  the raw text on disk; guides and artifacts pass whole. File notes stay off until
  `/read-router files on` and never touch files under the project folder.
- `subagent-router@harness-usage-mods`: Haiku picks the model of a built-in subagent that
  nobody chose a model for. A model the caller or a Harness rule sets is never changed.
- `effort-optimizer@harness-usage-mods` (new code): Haiku may lower effort to low or
  medium for one simple typed turn. It never raises effort, never runs `/effort`, never
  writes settings, and is idle in workers, `-p` runs and subagents.

- Plugins: user scope, version 0.2.0. Logs: `~/.claude/usage-mods-harness/`.
- Source: the local folder `C:/Users/DEV/.claude/local-marketplaces/harness-usage-mods/`
  on the User's machine; it has no repository. Another machine has no source to install
  from: report that and stop.
- The User installed them on 2026-12-11 to try them, and turns off any mod that does not
  suit. Each mod's command with `off` stops it; `claude plugin disable <mod>@harness-usage-mods`
  unloads it.

Every step below needs the User's yes for these mods in this session (see
[README.md](README.md)).

## Install

1. Check that the source folder above holds `.claude-plugin/marketplace.json`. If not,
   tell the User and stop.
2. `claude plugin marketplace add C:/Users/DEV/.claude/local-marketplaces/harness-usage-mods`
   (skip when `claude plugin marketplace list` already shows `harness-usage-mods`).
3. `claude plugin install <mod>@harness-usage-mods --scope user` for each mod the User chose.
4. Done when `claude plugin list` shows each chosen mod enabled. The mods load in sessions
   started after the install, or after `/reload-plugins`.

## Update

Edit the mod in the source folder, raise `version` in its `.claude-plugin/plugin.json` and
in `marketplace.json`, run `claude plugin validate <mod folder>`, then
`claude plugin marketplace update harness-usage-mods` and
`claude plugin update <mod>@harness-usage-mods`.

## Remove

`claude plugin uninstall <mod>@harness-usage-mods`. Remove the marketplace with
`claude plugin marketplace remove harness-usage-mods` only when the User asks. The data in
`~/.claude/usage-mods-harness/` stays until the User deletes it.
