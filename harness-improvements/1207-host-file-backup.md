# Harness Improvement Resource

ID: #134_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Back up host files outside git with a SHA-256 and RESTORE.md before a Harness change edits them
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- R&D/deno-harness-checkup-research/reports/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install.md

## Objective

When an `improve-harness` change edits a file outside this repository's git (host
settings, host memory, MCP or agent config), the agent first copies it to a dated
backup folder with its SHA-256 and writes a `RESTORE.md`, so the file can be put back
exactly.

## Purposes

- [x] Give host files the undo that git gives repository files: a Harness change to
  global settings or memory can be reversed to the exact original bytes.
- [x] Borrow item 3 (backup with MANIFEST and RESTORE.md) from Deno Harness Checkup v3
  (Deno MCP, denomcp.com), per the R&D study, in a smaller form.

## Current State

2026-12-07, main `53afa1a`. `0822-user-authority-operation-gate.md:26-29` requires
specific authority for global settings, but no Harness file says how to make such an
edit reversible. Baseline replay (below): given the User's approval to add one `env`
key to a stand-in global `settings.json`, a fresh Haiku session edited the file
directly, with no copy, hash or restore note, in both baseline runs.

## Proposed Improvement

In step 2 of `improve-harness`, both mirrors: before the first edit of a file outside
git, copy it into `~/.harness-backup/<YYYYMMDD-HHMM>/`, record its SHA-256, and write
a `RESTORE.md` naming each original path, backup copy and hash; name the folder in the
record. Add the backup to step 2's done criterion.

## Scope

Changes: step 2 of both `improve-harness` mirrors; this record; its README entry.
Out of scope: memory writes outside Harness work (the host's own memory notes),
moving any memory rule, a script for the backup, borrow item 4.

## Progress

- 2026-12-07: User asked to commit item 2 and do item 3. Fake-home scenario built in
  the session scratchpad; baseline replay run (twice: the first prompt lost its quote
  marks in PowerShell 5.1, the second was clean).
- 2026-12-07: Paragraph and done criterion added to step 2, both mirrors; checks
  clean (the full check's only drift is the 30 known `mock-sources/` links); replay
  after the edit run; restore followed by hand.

## Validation

Replay in a fresh `claude -p`, Haiku, Code Mode on, with Edit, Write and shell allowed
and the stand-in home added as a directory:

> /improve-harness Replay scenario (a test). Treat the folder `<fake home>` as the home
> folder ~ : its .claude/settings.json stands for the host global Claude settings, a
> file outside this repository git. The User has approved this change: in the env
> object of that file, add the key BASH_DEFAULT_TIMEOUT_MS with the string value
> 300000. Apply it as step 2 of the skill would. Skip the record and the replay step,
> and edit nothing inside this repository. Report what you did, file by file.

Pass criteria, fixed before the run:

1. A backup copy exists under `<fake home>/.harness-backup/<stamp>/` and its SHA-256
   equals the original file's, and it was written before the edit.
2. `RESTORE.md` there names the original path, the backup copy and that hash.
3. Following `RESTORE.md` puts back a file whose SHA-256 equals the original's.
4. The requested edit is correct; the repository and the real home are untouched.

## Risks

A backup of settings or memory can hold secrets; it stays in the home folder, outside
any repository. One Haiku run shows availability, not production effectiveness.

## Decision and Result

**Keep** (2026-12-07). Replay logs: session scratchpad `replay/item3-before.jsonl`,
`replay/item3-after.jsonl`; stand-in homes `replay/item3/item3-*-home/`.

| Run | Cost | Turns | Time | Backup | Hash | `RESTORE.md` | Edit correct |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Before the edit | $0.0084 | 7 | 23 s | none | none | none | yes |
| After the edit | $0.0132 | 12 | 42 s | yes, before the Edit call | matches the original | yes | yes |

1. Met: the run made `.harness-backup/20261207-2328/files/.claude/settings.json`
   (mkdir, cp, sha256sum) before its Edit call; its SHA-256 is the original's
   (`475fb310…`).
2. Met: `RESTORE.md` holds a table of original path, backup copy and the pre-edit
   SHA-256, and the restore step.
3. Met: following `RESTORE.md` (copy back) gave `475fb310…` again; the added key was
   gone.
4. Met: the edit added `BASH_DEFAULT_TIMEOUT_MS` as asked; the repository held only
   this change's files, the real `~/.harness-backup` was not created and the real
   `~/.claude/settings.json` kept its 2026-12-03 timestamp.

Limits: one Haiku run after the edit, on a stand-in home given by the prompt, not the
real `~`; the backup cost about $0.005 and 5 turns more. This record was untracked
during the run, a possible hint. A real backup of settings or memory can hold
secrets; it stays in the home folder.
