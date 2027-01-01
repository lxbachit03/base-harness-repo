# Harness Improvement Resource

ID: #264_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Remove the harness-usage-mods guide and give each mod its own steps
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/read-router.md
- docs-harness/claude-instructions/mods/subagent-router.md
- docs-harness/claude-instructions/mods/effort-optimizer.md
- harness-improvements/1221-split-usage-mods-guide.md

## Objective

`docs-harness/claude-instructions/mods/harness-usage-mods.md` is gone, and each of its three
mods has its Install, Update, Remove and original-mod notes in its own file.

## Purposes

- [x] One file per mod holds everything about that mod (the User's request).

## Current State

Baseline: `main` at `838e072`, with record #263 uncommitted. Record #219 split the mod
descriptions but left the shared steps and the notes on the `nhatanhai-*` originals in
`harness-usage-mods.md`. Five links in five files pointed to it.

## Proposed Improvement

Move the remaining text into the three mod files, with each mod's own name in the commands.
Point the mods README and `docs/claude-mods/README.md` away from the file, then delete it.

## Scope

The deleted file, the three mod files, the mods README, one link in
`docs/claude-mods/README.md`, this record and its README entry. Older records keep their
references to the deleted path as history; its last version is at `838e072`.

## Progress

2026-12-24: text moved, links changed, file deleted, record written.

## Validation

`harness_check.py` full (links, guide routes) and `--record` on this record: clean. The
commands were not run again.

## Risks

- The common steps now stand in three files, so a change to them needs three edits. The User
  chose one file per mod. Proposed response: change all three together.

## Decision and Result

Keep. No fresh replay: the change moves text and routes. One note was not moved: on
2026-12-11 the mods took the `mod-` prefix, options saved under the old names did not carry
over, and earlier records use the old names (record #162 holds the rename).
