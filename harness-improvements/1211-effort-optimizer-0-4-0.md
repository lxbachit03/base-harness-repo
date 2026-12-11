# Harness Improvement Resource

ID: #158_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe effort-optimizer 0.4.0 and the nhatanhai originals in the harness-usage-mods route
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs-harness/claude-instructions/mods/README.md
- harness-improvements/1211-harness-usage-mods.md
- R&D/usage-mods-research/live-tests/2026-12-11/README.md

## Objective

The harness-usage-mods route describes effort-optimizer as it now runs (0.4.0: a judge picks
low to max per typed turn; the User picks the judge's model and effort) and names the
`nhatanhai-*` originals installed beside the Harness builds, with how to read Harness files
while `nhatanhai-read-router` is on.

## Purposes

- [x] A later session describes, updates or removes effort-optimizer from the route without
  this conversation, and does not repeat the old "never raises" claim.
- [x] A session where `nhatanhai-read-router` is enabled still reads `docs-harness/INDEX.md`
  and other Harness files word for word.

## Current State

Baseline: `main` at `329f64c` (one commit ahead of `origin/main`), clean. On 2026-12-11 the
User asked to extend effort-optimizer: pick the effort per prompt, raising as well as
lowering, show the pick, return to the session level after the turn (0.3.0, `claude-mods`
`484c541`); then to choose the judge's model and effort and drop the judge time limit
(0.4.0, `8547221`). Both are installed (`claude plugin list`: effort-optimizer 0.4.0,
enabled). The route still said "never raises effort", named the plugins
`<mod>@harness-usage-mods` (the old local marketplace) and version 0.2.0, and did not name the
originals the User installed as `nhatanhai-*` the same day. In this session
`nhatanhai-read-router` returned Haiku notes for two 5-6k-character source files read whole;
`cat` returned them whole (the live test, R6, showed the same for `INDEX.md`).

## Proposed Improvement

Rewrite the effort-optimizer entry in `mods/harness-usage-mods.md` and `mods/README.md`; fix
the plugin ids; point to `claude plugin list` for versions; add a section on the originals:
local marketplace, one mod of each pair enabled, ranged or `cat` reads of Harness files while
`nhatanhai-read-router` is on, the `/effort` default save, and removal.

## Scope

The two route files and this record. No change to mod code, settings, the session-start
check, or which mods are enabled.

## Progress

2026-12-11: route files and record written.

## Validation

- `harness_check.py --quick` and `--record` on this record.
- The route's claims match `claude plugin list` (effort-optimizer 0.4.0 enabled;
  nhatanhai-effort-optimizer disabled) and the 0.4.0 command replies seen in this session
  (`/effort-optimizer judge default`).

## Risks

Which mods are enabled changes often; the route states the rule (one per pair), not the
current state. read-router and subagent-router @claude-mods are disabled now, so the
session-start check will offer them each session until the User re-enables them or marks
them `[ ]`.

## Decision and Result

Keep. The route matches the installed 0.4.0 and names the originals. No fresh replay: the
change corrects descriptions that existing reads use; the ranged/`cat` read guidance rests on
the live test (R6) and on reads observed in this session.
