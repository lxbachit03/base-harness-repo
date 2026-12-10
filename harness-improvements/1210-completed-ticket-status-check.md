# Harness Improvement Resource

ID: #151_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Report a ticket in tickets/completed/ whose status is not completed as metadata drift
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- docs-harness/tickets/README.md

## Objective

The `metadata` check reports as drift each `ticket.md` under `docs-harness/tickets/completed/` whose front-matter `status` is not `completed`. A `resolved` ticket in `tickets/active/` gets nothing new.

## Purposes

- [x] The mismatch that `tickets/README.md` > Work and lifecycle says to report is caught by a script (handoff candidate 6).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `1c76164`, status `?? .claude/launch.json` (not touched). `harness_check.py` full and quick runs: `RESULT: clean (exit 0)`.

Request: a `matt-retro` handoff written in the consumer repository WeCopyTrade.BE
(`E:/lfglobaltech/harness-v8/WeCopyTrade.BE/docs-harness/harness-handoff.md`, 2026-12-10 10:15 UTC,
revision `825b93eeb` on `feature/payment-gateways-reconciliation`) listed 7 candidates from a
harness-check cleanup session (240 broken links and 65 folders without README brought to
`RESULT: clean`). This base session and the consumer session (terminal t1d) rechecked each candidate
against this repository in three read-only rounds; t1d then sent "APPLY ... with the User's approval"
for the agreed scope.

Handoff candidate 6 (Automated checks): 11 `resolved` tickets sat in `tickets/active/` while the `metadata` check passed, since it checks only plans.

Recheck here: `tickets/README.md` keeps a resolved ticket in `active/` until the User approves closure, and `--session` step 7 already prints each active ticket's status, so the backlog is visible. The rule "If a completed folder still declares active metadata, report the mismatch" has no check: `check_metadata` reads only files with an `ID:` line, and tickets have none.

## Proposed Improvement

`check_metadata` reads the `status:` front-matter field of each `ticket.md` under `tickets/completed/`; the `metadata` table row in `SKILL.md` names it. Mirror synced.

## Scope

The script, `SKILL.md` and its mirror, this record and its list entry.

## Progress

2026-12-10: record created before the edits; implemented as proposed; checked in this repository and a scratch consumer copy.

## Validation

Proof run 2026-12-10, this repository: `harness_check.py` full run `RESULT: clean (exit 0)`; `.agents/skills/harness-check` and `.claude/skills/harness-check` byte-identical (`cmp`). Scratch consumer copy (`AGENTS.md`, `docs-harness/`, `.agents/`, `.claude/skills/` copied into a fresh `git init` folder; git tracks nothing, so `consumer()` is true), with fixtures, checked by the HEAD script (`1c76164`) and the new one with `--root`:
- `docs-harness/tickets/completed/T-1-done/ticket.md: status resolved in tickets/completed/` is `metadata` drift; `T-2-ok` (`status: completed`) and the copied `TBD-code-graph-pilot-ygz` pass. The HEAD script reported `metadata` ok for the same copy.
- `T-3-code` in `tickets/active/` (`status: in-progress`) adds nothing. This repository: `metadata` ok, 1 ticket in `tickets/completed/`.

Not attempted: none for the script behaviour.

## Risks

- A ticket whose `status` is outside front matter is reported as `(none)`. The template puts it in front matter.

## Decision and Result

Decision (2026-12-10): keep; STATUS completed. Proven by the check runs above as in #116.
