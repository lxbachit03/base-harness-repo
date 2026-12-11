# Harness Improvement Resource

ID: #161_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe subagent-router 0.3.0 pane off in the harness-usage-mods route
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- harness-improvements/1211-harness-usage-mods.md

## Objective

The harness-usage-mods route says `/subagent-router pane off` closes the pane and leaves the
routing as it was.

## Purposes

- [x] A later session can answer how to close the subagent-router pane without reading the mod.

## Current State

Baseline: `main` at `82a2373`, clean. On 2026-12-11 the User asked how to close the pane after
`/subagent-router pane off` opened it: 0.2.0 had no such argument. The User asked to add it, then
to push it, update the installed mod and describe it here: `claude-mods` `14b000a` (0.3.0).

## Proposed Improvement

Add one sentence to the subagent-router entry of the route.

## Scope

The route entry, this record and its README line. No commit in this repository.

## Progress

2026-12-11: `claude-mods` pushed, `subagent-router@claude-mods` updated 0.2.0 to 0.3.0, route entry
and record written.

## Validation

- `claude plugin validate` passed on the mod; no type check (no `tsc` on the machine).
- `claude -p` with the installed 0.3.0: `/subagent-router pane off` answered `pane closed. Routing
  stays on.`
- `harness_check.py --quick` and `--record` on this record.

## Risks

`claude -p` draws no pane, so the pane closing on screen is unproven until the User tries it.

## Decision and Result

Keep. The route matches the installed 0.3.0. No fresh replay: the change describes mod behaviour,
checked above.
