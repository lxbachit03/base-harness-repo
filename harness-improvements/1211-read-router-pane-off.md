# Harness Improvement Resource

ID: #163_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe mod-read-router 0.7.0 pane off in the mods route and usage guide
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs/claude-mods/read-router.md
- harness-improvements/1211-mod-prefix-names.md

## Objective

The mods route and the usage guide say `/mod-read-router pane off` closes the open pane and goes
back to opening it only on request.

## Purposes

- [x] A later session can answer how to close the hand-offs pane without reading the mod.

## Current State

Baseline: `main` at `82a2373` with the uncommitted #161 and #162 changes. `pane off` was an alias
of `pane manual` and left an open pane open. On 2026-12-11 the User asked for `pane off` on
mod-read-router, then to push, update the installed mod and the documents: `claude-mods`
`3abbc70` (0.7.0).

## Proposed Improvement

Describe `pane off` apart from `pane manual` and raise the version in the guide.

## Scope

The route entry, the two usage guide files, this record and its README line. No commit here.

## Progress

2026-12-11: mod pushed and updated 0.6.0 to 0.7.0; documents and record written.

## Validation

- `claude plugin validate` passed; no type check (no `tsc` on the machine).
- `claude -p` with the installed 0.7.0: `/mod-read-router pane off` answered `pane closed.`
- `harness_check.py --quick` and `--record` on this record.

## Risks

`claude -p` draws no pane, so the pane closing on screen is unproven until the User tries it.

## Decision and Result

Keep. The documents match the installed 0.7.0. No fresh replay: the change describes mod
behaviour, checked above.
