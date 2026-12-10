# harness-usage-mods

Three mods in the `claude-mods` marketplace: Harness builds of Read Router,
Sub-agent Router and Effort Optimizer from `usage-mods` 0.1.0 by Nhật Anh AI. The study
and the measurements behind them are in [R&D/usage-mods-research/](../../../R&D/usage-mods-research/);
the changes from 0.1.0 are in the repository's `README.md`.

- `read-router@harness-usage-mods`: Haiku summarises a big MCP connector result and keeps
  the raw text on disk; guides and artifacts pass whole. File notes stay off until
  `/read-router files on` and never touch files under the project folder.
- `subagent-router@harness-usage-mods`: Haiku picks the model of a built-in subagent that
  nobody chose a model for. A model the caller or a Harness rule sets is never changed.
- `effort-optimizer@harness-usage-mods` (new code): Haiku may lower effort to low or
  medium for one simple typed turn. It never raises effort, never runs `/effort`, never
  writes settings, and is idle in workers, `-p` runs and subagents.

- Plugins: `<mod>@claude-mods`, user scope, version 0.2.0. Logs: `~/.claude/usage-mods-harness/`.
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
