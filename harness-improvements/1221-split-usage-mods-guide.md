# Harness Improvement Resource

ID: #219_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Split the harness-usage-mods guide into one file per mod
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs-harness/claude-instructions/mods/read-router.md
- docs-harness/claude-instructions/mods/subagent-router.md
- docs-harness/claude-instructions/mods/effort-optimizer.md
- docs-harness/claude-instructions/mods/README.md
- harness-improvements/1212-read-router-0-12-2.md

## Objective

Each of the three harness mods (`mod-read-router`, `mod-subagent-router`, `mod-effort-optimizer`) has its own
guide file. `harness-usage-mods.md` keeps only what the three share.

## Purposes

- [x] A session that works on one mod loads only that mod's text, not the other two (the User's request).
- [x] Later changes to one mod, such as read-router 0.12.x, touch one file.

## Current State

Baseline: `main` at `7941966`, with other work uncommitted. `harness-usage-mods.md` held the three mod
sections (about 45 lines, read-router alone about 25) plus Install, Update, Remove and the originals.
The mods README routed all three mods to it.

## Proposed Improvement

Move each mod's text word for word into `read-router.md`, `subagent-router.md` and `effort-optimizer.md`
next to `cache-watch.md`; keep Install, Update, Remove and the originals in `harness-usage-mods.md` with a
list that links the three files; point the README routes at the new files.

## Scope

The four files above, the mods README and this record with its README line. No change to the mods and no
change of wording in the moved text, except an intro line and a source line in each new file.

## Progress

2026-12-21: files split, routes changed, record written.

## Validation

`harness_check.py` (links, README per folder) and `--record` on this record.

## Risks

Other documents that link `harness-usage-mods.md` for a mod's details now reach the shared file; the check
lists broken links, not links that point to the wrong place.

## Decision and Result

Keep. No fresh replay: the change moves text and routes.
