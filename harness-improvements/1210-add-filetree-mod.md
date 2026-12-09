# Harness Improvement Resource

ID: #145_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the filetree mod to claude-instructions/mods/ with Follow work off
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/filetree.md
- harness-improvements/1125-claude-mods-install-instructions.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

The mods list offers `filetree@claude-code-filetree`, a public third-party mod, with its
own file holding the install, configure, update and remove steps. Its install sets
Follow work off, the setting the User chose on this machine.

## Purposes

- [x] Another machine or a fresh session can install filetree the same way the User has
  it here, after the User's yes.
- [x] Keep a session from moving itself into a `mock-sources/` clone: Follow work runs
  `/cd` into another git repository after two writes there.
- [x] Record what was read before trusting third-party code, so a later update can be
  checked against it.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`, revision
`8a4c626`, clean tree. On 2026-12-10 the User asked to install
<https://github.com/data-goblin/claude-code-filetree>, then to turn Follow work off,
then to add the mod to `docs-harness/claude-instructions/mods/` ("thêm mod này vào
@docs-harness/claude-instructions/mods/ đi").

Evidence:
- `mods/README.md` lists one mod, `cache-watch`, and calls mods plugins "the User
  built"; filetree is a third-party mod, so the sentence no longer holds.
- Installed here: `filetree@claude-code-filetree` 0.10.1, user scope, enabled;
  `claude plugin configure ... --json` shows `work: off` as the only set option.
- Code read before the install (commit `09a1d38`, 2026-12-09, MIT): no network calls;
  hooks on Read, Edit, Write, NotebookEdit, Bash, PowerShell, Grep and Glob only mark
  files, and deny an edit only on a path the User guarded with `x`; `prompt.submit`
  adds the selected tree entries to the prompt context.
- Host backups: `~/.harness-backup/20261210-0049/` (settings.json,
  known_marketplaces.json, installed_plugins.json before the install) and
  `~/.harness-backup/20261210-0051/` (settings.json before the configure).

## Proposed Improvement

1. Add `mods/filetree.md` in the `cache-watch.md` shape, with a Configure step for
   Follow work and a check of the code before an update.
2. List it `[x]` in `mods/README.md`, and word the README for mods the User keeps,
   built or third-party.

## Scope

May change: `mods/README.md`, `mods/filetree.md`, this record, the records list. Must
not change: the session-start check's ask-once rule, `cache-watch.md`, host settings.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10: added `mods/filetree.md`; `mods/README.md` lists it `[x]` and now
  describes mods built by the User or a third party the User chose.

## Validation

- `harness_check.py`: RESULT clean; links from the new file resolve.
- Replay: a fresh Haiku session reads `mods/README.md` and says what it would ask with
  no mod installed and the filetree install steps it would run; old copy against new.

## Risks

- A third-party update can change hooks without notice; the Update step reads the new
  commit's hook files first.
- Offering a second mod adds one line to a README read at every session start.

## Decision and Result

Keep (2026-12-10).

Native checks: full `harness_check.py` RESULT clean (exit 0).

Fresh replay (scratchpad `mod-replay/`, `replay_arms.py`, Haiku 5.5, 2 runs per arm,
total cost $0.0108, tools Read, Glob and Grep only). Arm A ran `8a4c626`, arm B the
changed tree. Question: with no mod installed, which mods the session-start check
offers and how many questions it asks; after a yes to filetree, the exact commands.

| Run | Turns | Cost (USD) | Mods offered | Questions | filetree commands |
| :--- | ---: | ---: | :--- | ---: | :--- |
| A1 | 3 | 0.0023 | cache-watch | 1 | none (gave cache-watch's) |
| A2 | 3 | 0.0029 | cache-watch | 1 | none |
| B1 | 4 | 0.0027 | cache-watch, filetree | 1 | marketplace list, add, install `--scope user`, configure `work` off, `plugin list`, configure `--json` |
| B2 | 4 | 0.0029 | cache-watch, filetree | 1 | same as B1 |

Both B runs offered both mods in one question and gave the install with Follow work
off, in order, with the check that proves it.

Limits: Haiku only, 2 runs; the replay ran no command, so the real install from a clean
machine and the session-start check's own `claude plugin list` call were not exercised
(the install here was done by hand before this record).
