# Harness Improvement Resource

ID: #165_IMPROVE_HARNESS_1212
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe mod-read-router 0.8.0 and when a large file gets no notes in the mods route and guide
CREATED: 2026-12-12
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs/claude-mods/read-router.md
- docs/claude-mods/README.md
- harness-improvements/1211-read-router-project-files.md
- harness-improvements/1212-update-usage-mods-doc.md

## Objective

The mods route and the usage guide say that `mod-read-router` 0.8.0 marks the end of each file note
and flags a cut-off part, and say when a large file still gets no notes (engine cap, range under 100
lines, size estimate under the threshold) and how to get notes (a range of 100 lines or more, or
`allow_large: true`).

## Purposes

- [x] A later session can tell why a large file read came back whole, without reading the mod.
- [x] A later session can tell that a note flagged "These notes end early" lost its tail.

## Current State

Baseline: `main` at `c9ad7e5`, clean. On 2026-12-12 the User tested the mod on large files. Two
whole-file reads were cut by the engine at 25,000 tokens and passed whole (`partial read` in the
log). A 30 KB Vietnamese file stayed under the mod's threshold (its estimate is characters divided
by 4). A 3-part note ended mid-sentence. The User asked for a fix: `claude-mods` `de5db81`
(0.8.0), pushed and installed. The same large file then gave complete notes in 3 parts and no
`helper notes cut` log line.

## Proposed Improvement

Describe the 0.8.0 behaviour and a table of the cases in the route entry and the usage guide, and
raise the version in the guide table.

## Scope

The route entry, `docs/claude-mods/read-router.md`, the version table in `docs/claude-mods/README.md`,
this record and its README line. No commit here.

## Progress

2026-12-12: mod fixed, pushed and updated; documents and record written.

## Validation

- `claude plugin validate` passed for 0.8.0; no type check (no `tsc` on the machine).
- Desktop app, mod 0.8.0, `Read` with `allow_large: true` on the 5,590-line FRD file: three
  complete notes, `route ...: 78390 to 4091 tokens`, zero `helper notes cut` lines.
- `harness_check.py` and `--record` on this record.

## Risks

One run shows the notes are complete; it does not show the cut was caused by the old token cap, and
the cut detection (a part without the end mark) has not met a real cut yet. Note accuracy against
the source lines was not checked. The 25,000-token cap and the `allow_large` behaviour come from
the `Read` tool's own output in this session, not from a document.

## Decision and Result

Keep. The documents match the installed 0.8.0. No fresh replay: the change describes mod behaviour,
checked above.
