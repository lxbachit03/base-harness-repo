# Harness Improvement Resource

ID: #164_IMPROVE_HARNESS_1212
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe mod-effort-optimizer 0.6.0 and mod-subagent-router 0.5.0 and 0.6.0 in the mods route
CREATED: 2026-12-12
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- harness-improvements/1211-mod-prefix-names.md
- harness-improvements/1211-subagent-router-pane-off.md

## Objective

The mods route says `mod-effort-optimizer` runs in the desktop app as well as the terminal, and
that a `mod-subagent-router` card shows the run's facts and the subagent's response with no
detail file.

## Purposes

- [x] A later session can tell where `mod-effort-optimizer` runs and why it was idle in the
  desktop app, without reading the mod.
- [x] A later session can tell that `mod-subagent-router` writes no detail file any more.

## Current State

Baseline: `main` at `51df1ad`, clean. On 2026-12-12 the User asked for `mod-effort-optimizer` to
run on the desktop app and the terminal, then for `mod-subagent-router` to show its details and
the subagent's response in the pane. The mods were pushed to `lxbachit03/claude-mods`
(`6522373`, `d619e0d`, `2afb193`) and updated on the machine: `mod-effort-optimizer` 0.6.0,
`mod-subagent-router` 0.6.0. The route did not say where the effort optimizer runs and
described neither the card facts nor the response.

## Proposed Improvement

Add the desktop-app rule to the `mod-effort-optimizer` entry and the card contents to the
`mod-subagent-router` entry.

## Scope

`docs-harness/claude-instructions/mods/harness-usage-mods.md`, this record and its README line.
No commit here. The usage guides `docs/claude-mods/effort-optimizer.md` and
`docs/claude-mods/subagent-router.md` and the version table in `docs/claude-mods/README.md` changed in the second step (the User asked "Cập nhật guide").

## Progress

2026-12-12: record and route entry written. Then the two usage guides were brought to 0.6.0:
the desktop-app rule and its diagnosis in `effort-optimizer.md`; the card contents, the
no-detail-file change and the machine state in `subagent-router.md`.

## Validation

- The User saw the effort toast and the card's Run facts and Response in the desktop app.
- `claude plugin validate` passed for both mods; no type check (no `tsc` on the machine).
- `harness_check.py --quick` and `--record` on this record.

## Risks

None known. The old `.md` detail files stay on disk until the User deletes them; the guide says so.

## Decision and Result

Keep. The route matches the installed mods. No fresh replay: the change describes mod
behaviour, which the User checked in the desktop app.
