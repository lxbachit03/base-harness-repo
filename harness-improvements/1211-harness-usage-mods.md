# Harness Improvement Resource

ID: #157_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: List the three harness-usage-mods in the Claude mods route
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- R&D/usage-mods-research/

## Objective

The Claude mods route lists `read-router`, `subagent-router` and `effort-optimizer` from
the User's `claude-mods` marketplace, with install, update and remove steps, so the
session-start mods check knows them.

## Purposes

- [x] Later sessions can check, install, update or remove the User's customised usage mods
  without this conversation.
- [x] The session-start check offers them only with the User's yes, as for other mods.

## Current State

Baseline: `main` at `ce14a90`, clean. On 2026-12-11 the User asked to customise the three
mods from https://nhatanh.ai/claude-usage/ and install them, and to turn off any that does
not suit. The R&D study (`R&D/usage-mods-research/`) rejected the originals; the Harness
builds 0.2.0 address its findings. They were installed at user scope, and
`docs-harness/claude-instructions/mods/README.md` did not list them.

## Proposed Improvement

Add `mods/harness-usage-mods.md` (one file for the three mods of one marketplace) and three
`[x]` entries in `mods/README.md`.

## Scope

Only the two mod files and this record. No change to the mods' code, to settings, or to the
session-start check itself.

## Progress

2026-12-11: mods built in `C:/Users/DEV/.claude/local-marketplaces/harness-usage-mods/`,
validated with `claude plugin validate`, installed at user scope; route files written.
2026-12-11: at the User's request, moved to the private repository `lxbachit03/claude-mods`
(commit `ebec383` on `main`); reinstalled as `<mod>@claude-mods`; the local marketplace
`harness-usage-mods` was removed from the settings (its folder stays on disk).

## Validation

- `claude plugin list` shows all three `@claude-mods` plugins enabled, version 0.2.0,
  so the session-start check counts them as installed and asks nothing.
- `harness_check.py --quick` and `--record` clean.

## Risks

The repository is private: a machine without a GitHub credential that reads it cannot
install them, and the mod file says to stop and tell the User. Runtime behaviour of the mods is unproven; the User turns off a
mod that does not suit.

## Decision and Result

Keep. The route lists the mods and the install check passes. No fresh replay: the change
adds a listing that the existing check reads, and the check's outcome on this machine
(installed, nothing to ask) was observed directly.
