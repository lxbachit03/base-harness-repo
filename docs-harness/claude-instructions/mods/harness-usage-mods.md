# harness-usage-mods

Three mods in the `claude-mods` marketplace: Harness builds of Read Router,
Sub-agent Router and Effort Optimizer from `usage-mods` 0.1.0 by Nhật Anh AI. Each mod has
its own file; this file holds what the three share. The study and the measurements behind
them are in [R&D/usage-mods-research/](../../../R&D/usage-mods-research/); the changes from
0.1.0 are in the repository's `README.md`.

- [mod-read-router](read-router.md): `mod-read-router@claude-mods`, notes for big connector results and files.
- [mod-subagent-router](subagent-router.md): `mod-subagent-router@claude-mods`, a model for a subagent nobody chose one for.
- [mod-effort-optimizer](effort-optimizer.md): `mod-effort-optimizer@claude-mods`, an effort level for each typed prompt.

- On 2026-12-11 every `claude-mods` mod and its command took the `mod-` prefix; options saved
  under the old names do not carry over. Records before that date use the old names.
- Plugins: `<mod>@claude-mods`, user scope; `claude plugin list` shows each version. Logs:
  `~/.claude/usage-mods-harness/`.
- Source: private GitHub repository `lxbachit03/claude-mods`, folders `mod-read-router/`,
  `mod-subagent-router/` and `mod-effort-optimizer/` (the same marketplace as
  [mod-cache-watch](cache-watch.md)).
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
since mod-cache-watch comes from it too. The data in `~/.claude/usage-mods-harness/` stays until
the User deletes it.

## The originals (nhatanhai-*)

On some machines the unchanged originals (`usage-mods` 0.1.0, names prefixed `nhatanhai-`) are
installed from the local marketplace `nhatanhai-usage-mods` for side-by-side use;
`claude plugin list` shows whether they are. They are not Harness mods: the session-start check
does not offer them. When they are installed:

- Keep one mod of each pair enabled (`mod-read-router` or `nhatanhai-read-router`, and so on):
  both of a pair act on the same events.
- While `nhatanhai-read-router` is enabled, a whole-file Read of a file over about 2,000
  tokens, `docs-harness/INDEX.md` included, returns Haiku notes instead of the file. Read
  Harness files in ranges (`offset` and `limit`, under 100 lines) or with `cat`; both pass
  whole.
- `nhatanhai-effort-optimizer` switches with `/effort`, which saves the level as the User's
  default for new sessions.
- Remove: `claude plugin uninstall nhatanhai-<name>@nhatanhai-usage-mods`, then
  `claude plugin marketplace remove nhatanhai-usage-mods` when none is left.
