# Harness Improvement Resource

ID: #166_IMPROVE_HARNESS_1212
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe mod-read-router 0.9.0 to 0.12.2 (section notes, English notes, max, words) in the mods route and guide
CREATED: 2026-12-12
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs/claude-mods/read-router.md
- docs/claude-mods/README.md
- harness-improvements/1212-read-router-0-8-0.md

## Objective

The mods route and the usage guide describe `mod-read-router` 0.12.2: file notes are cut by section
with real line numbers, always in English, with settings `min`, `max` and `words`.

## Purposes

- [x] A later session can tell what a file note holds (copied, translated or summarized sections) and that a summary is lossy, without reading the mod.
- [x] A later session can tell which command sets which limit (`min`, `max`, `words`, `words long`, `words cut`) and its default.

## Current State

Baseline: `main` at `c9ad7e5`, with the #165 files not yet committed. The route and guide stopped at
0.8.0. `claude-mods` `86e4138` (0.12.2) is pushed and installed. Changes since 0.8.0: pane tiles and
mascot (0.9.x); `max` ceiling and `min` may be 0 (0.10.0); a script cuts the file into sections, short
ones copied, long ones summarized by the helper (0.11.0); notes always English, short non-English
sections translated line by line, falling back to the original when the line count differs
(0.11.1 to 0.11.5); `words` settings (0.12.0 to 0.12.2). The line check of 0.9.x was removed in 0.11.0.

## Proposed Improvement

Rewrite `docs/claude-mods/read-router.md` for 0.12.2, raise the version in the guide table and
describe the new design and commands in the route entry.

## Scope

The route entry, `docs/claude-mods/read-router.md`, the version in `docs/claude-mods/README.md`,
this record and its README line. No change to the mod.

## Progress

2026-12-12: documents and record written.

## Validation

- Tests on the 5,590-line FRD file, lines 1-700 with `allow_large: true` (9,858 tokens before): 0.11.5
  at 50 words gave 2,947; 0.12.0 at 50 words 4,441; 0.12.0 at 100 words 3,571 and 3,772. Whole file at
  0.11.0: 78,390 to 13,042.
- `claude plugin validate` passed for 0.12.2.
- `harness_check.py` and `--record` on this record.

## Risks

Summaries lose detail (long quoted text, some ids); the word count is a request to the helper and
varies from run to run. The token estimate under-counts Vietnamese by about half, so a large
Vietnamese file may pass whole. The Sumsub FRD was not tested with the section design. Translation
accuracy was only spot-checked. The 0.12.2 `words` commands were not run after install.

## Decision and Result

Keep. The documents match the installed 0.12.2. No fresh replay: the change describes mod behaviour,
checked above.
