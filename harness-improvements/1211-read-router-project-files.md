# Harness Improvement Resource

ID: #160_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe read-router project-file notes (0.5.0) and the 0.4.0 files on/off measurement
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- harness-improvements/1211-read-router-0-3-0.md
- R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/v0.4.0/README.md

## Objective

The harness-usage-mods route says project files stay whole unless the User turns on
`/read-router files project on`, which then covers only listed extensions and never instruction
files, and the 0.4.0 measurement of files on and off is kept beside the earlier FRD test.

## Purposes

- [x] A later session can explain or change which project files read-router may summarise.
- [x] Harness rules (`docs-harness/` outside `tickets/`, AGENTS.md, skills) stay word for word
  whatever the User lists.

## Current State

Baseline: `main` at `f8baf62` (four commits ahead of `origin/main`), clean apart from the
untracked `v0.4.0` test folder. On 2026-12-11 the User asked to measure 0.4.0 with files on and
off on the FRD PDF and the research .md: all 8 runs answered 6/6 with complete summaries; files on
cut cost about 60% only for the .md outside the project, at 2-3 times the turn-1 time. The User
then asked why project files never get notes and asked for project files with a User-edited
extension list: `claude-mods` `10a3e61` (0.5.0), committed, not pushed or installed.

## Proposed Improvement

Rewrite the read-router file-notes sentence of the route: `.claude/` always whole, project files
whole unless `files project on`, the extension list and its commands, the instruction files that
always pass whole.

## Scope

The route line, this record and the v0.4.0 test folder. No settings or plugin install change.

## Progress

2026-12-11: route line, record and test folder written.

## Validation

- `harness_check.py --quick` and `--record` on this record.
- Live check of 0.5.0 from the `claude-mods` clone (Haiku main): with `files project off` a 59k-char
  ticket .md passed whole; with `files project on` the ticket .md and a .txt got notes,
  `docs-harness/guide.md` and an unlisted `src/big.ts` passed whole; after `ext add ts` big.ts got
  notes; `ext add .pdf` was refused and `foo/bar` skipped; reset to `files project off` and
  `ext default` (checked).

## Risks

The route describes 0.5.0 before it is installed; `claude plugin list` shows which version runs.
Listing code extensions makes Edit slower (exact reads needed); the mod warns when one is added.

## Decision and Result

Keep. The route matches the 0.5.0 build and its live check. No fresh replay: the change describes
mod behaviour, checked above.
