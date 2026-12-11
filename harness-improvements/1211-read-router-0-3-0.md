# Harness Improvement Resource

ID: #159_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Describe read-router 0.3.0 and 0.4.0 and the FRD accuracy test in the harness-usage-mods route
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- harness-improvements/1211-effort-optimizer-0-4-0.md
- R&D/usage-mods-research/live-tests/2026-12-11-frd-pdf/README.md

## Objective

The harness-usage-mods route describes read-router as it now runs (0.3.0: file notes from
10,000 tokens, a threshold the User sets, cut reads passed whole), states that file notes stay
off because the User ranks accuracy above token savings, and links the FRD test behind it.

## Purposes

- [x] A later session keeps read-router file notes off and knows why, without this conversation.
- [x] A later session can set or explain the file threshold (`/read-router min`) from the route.

## Current State

Baseline: `main` at `c600875` (two commits ahead of `origin/main`), clean apart from the
untracked FRD test folder. On 2026-12-11 the User asked for a test of both read-router versions
on `docs-harness/tickets/active/01-sample-ticket/FRD_Package with multi currency.pdf`, ranking
accuracy above token savings. The test (README in the referenced folder) found: both versions
pass `.pdf` reads untouched; on the 137 KB text copy, Claude Code's Read stopped at line 1316 of
2,876 and both versions summarised that part as the whole file, so 4 of 6 turn-1 summaries left
out sections 7.17-7.31. The User then asked for read-router 0.3.0 with a settable threshold
(`claude-mods` `4beca37`), its install, and the switch from `nhatanhai-read-router` to
`read-router@claude-mods`. `claude plugin list`: read-router 0.3.0 enabled,
nhatanhai-read-router disabled. The route still described 0.2.0.

## Proposed Improvement

Rewrite the read-router entry in `mods/harness-usage-mods.md`: 10,000-token start,
`/read-router min <tokens|default>`, cut reads passed whole, `.claude/` paths whole, file notes
off by the User's choice; link the FRD test folder.

## Scope

The route file and this record. The plugin change, install and enable were separate User-approved
steps; this record changes no settings. Backup of `~/.claude/settings.json` taken before the
enable and disable: `~/.harness-backup/20261211-1055/`.

## Progress

2026-12-11: route entry and record written.
2026-12-11: the User asked for the hand-offs pane to open by itself on request: read-router 0.4.0
(`claude-mods` `9a20c80`), `/read-router pane auto|manual` (aliases `pane on|off`); route line added.

## Validation

- `harness_check.py --quick` and `--record` on this record.
- The route matches the live check of 0.3.0 from the `claude-mods` clone (Haiku main): a cut
  Read of the 2,876-line file passed whole and the `allow_large` re-read got notes headed
  "(lines 1-2876 of 2876)"; a 21 KB file passed at the 10,000 default and got notes after
  `min 3000`; `min 50` was refused; settings put back to `min default` and `files off`.
- 0.4.0: `pane auto`, `pane on`, `pane manual`, `pane off` answered as written and the status
  line showed each mode; left at manual. The pane opening by itself was not seen: `-p` draws no pane.

## Risks

A `.claude/` path counts as an instruction path, so a big non-instruction file there is never
summarised; kept on purpose, since Claude's own saved tool outputs live under
`~/.claude/projects/`.

## Decision and Result

Keep. The route matches the installed 0.3.0. No fresh replay: the change corrects a description
existing reads use, and the behaviour rests on the live checks above.
