# Harness Improvement Resource

ID: #162_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Rename the claude-mods mods with the mod- prefix in guidance and usage guides
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/cache-watch.md
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs/claude-mods/README.md
- harness-improvements/1211-subagent-router-pane-off.md

## Objective

Current guidance and usage guides name the four mods and their commands `mod-cache-watch`,
`mod-read-router`, `mod-subagent-router` and `mod-effort-optimizer`.

## Purposes

- [x] The session-start mod check and later answers use the names that are installed.

## Current State

Baseline: `main` at `82a2373` with the uncommitted #161 changes. On 2026-12-11 the User asked for
a `mod-` prefix on every Claude mod and chose: the four `claude-mods` mods, names and commands,
push, reinstall and update the documents, no commit here. `claude-mods` `9132b8c`: cache-watch
0.2.0, read-router 0.6.0, subagent-router 0.4.0, effort-optimizer 0.5.0. A Haiku Explore search
(chosen by the User, no Terminal panel on this host) found the old names in current text only in
nine Markdown files, and in no script or config.

## Proposed Improvement

Replace the old names in those nine files, add the `pane off` row and one note about the rename.

## Scope

The nine files, this record and its README line. Records, R&D evidence and the `nhatanhai-*`,
filetree mods keep their names. Document file names stay.

## Progress

2026-12-11: mods pushed; old plugins uninstalled and `mod-*` installed; read-router file notes,
project file notes, `ext json` and the effort judge set again with the mods' commands; documents
updated.

## Validation

- `claude plugin validate` passed for the four mods (mod-cache-watch: no LICENSE, as before).
- `claude -p --plugin-dir` answered each of the four new commands before the push.
- `claude plugin list` shows the four `mod-*` plugins enabled at the versions above.
- `harness_check.py --quick` and `--record` on this record.
- Backup of settings, installed plugin list and old option files: `~/.harness-backup/20261211-1436/`.

## Risks

The band, panes and effort status line are unproven on screen until the User runs
`/reload-plugins`. Old option and log files stay beside the new ones; the User may delete them.

## Decision and Result

Keep. Guidance matches the installed names. No fresh replay: the change renames mods, checked
above.
