# Harness Improvement Resource

ID: #149_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Report docs-harness links to missing files outside docs-harness as info in a consumer, and write such code paths as text in tickets
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- docs-harness/tickets/README.md
- harness-improvements/1204-consumer-base-only-links.md

## Objective

In a consumer repository, a link from a file under `docs-harness/` to a missing file outside `docs-harness/` is an `info` row in `links` that lists every such link as `file:line: target`, and `SKILL.md` step 3 reports that row with a proposal. A missing target inside `docs-harness/` stays drift. `tickets/README.md` tells ticket and decision writers in a consumer to write such code paths as backticked text with their branch.

## Purposes

- [x] Ticket links to code on another branch stop showing as drift after each branch switch (handoff candidate 3).
- [x] Every such link stays listed and reported, so a truly gone file is still seen.

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `1c76164`, status `?? .claude/launch.json` (not touched). `harness_check.py` full and quick runs: `RESULT: clean (exit 0)`.

Request: a `matt-retro` handoff written in the consumer repository WeCopyTrade.BE
(`E:/lfglobaltech/harness-v8/WeCopyTrade.BE/docs-harness/harness-handoff.md`, 2026-12-10 10:15 UTC,
revision `825b93eeb` on `feature/payment-gateways-reconciliation`) listed 7 candidates from a
harness-check cleanup session (240 broken links and 65 folders without README brought to
`RESULT: clean`). This base session and the consumer session (terminal t1d) rechecked each candidate
against this repository in three read-only rounds; t1d then sent "APPLY ... with the User's approval"
for the agreed scope.

Handoff candidate 3 (Automated checks / Coding standards): 74 failing links pointed at code outside `docs-harness/` (for example `../../../../../TradingService/InternalControllers/RiskEaToolInternalController.cs`, `Migration/Scripts/...sql`, `obj/...`). The User confirmed that all 74 files exist on other branches and asked to convert them to text. In a consumer, git does not track `docs-harness/`, so a ticket stays the same on every branch while the code it links changes.

Recheck here: `tickets/README.md` > Proportional artifacts says "Implementation source stays in its normal repository location; link it", and its decision rule says "Each evidence link must resolve"; both assume the code is on the current branch. #116 already reports base-only misses in a consumer as `info`.

## Proposed Improvement

- `check_links`: in a consumer, a "missing target" whose source is under `docs-harness/` and whose target is outside it (and not base-only) goes to an `info` row listing every item.
- `SKILL.md`: the `links` table row names it; step 3 reports that row with a proposal. Mirror synced.
- `tickets/README.md`: one consumer exception in Proportional artifacts; the decision evidence rule points to it.

## Scope

The files above, this record and its list entry. `index-links` and the base repository behave as before.

## Progress

2026-12-10: record created before the edits; implemented as proposed; checked in this repository and a scratch consumer copy.

## Validation

Proof run 2026-12-10, this repository: `harness_check.py` full run `RESULT: clean (exit 0)`; `.agents/skills/harness-check` and `.claude/skills/harness-check` byte-identical (`cmp`). Scratch consumer copy (`AGENTS.md`, `docs-harness/`, `.agents/`, `.claude/skills/` copied into a fresh `git init` folder; git tracks nothing, so `consumer()` is true), with fixtures, checked by the HEAD script (`1c76164`) and the new one with `--root`:
- `docs-harness/tickets/active/T-3-code/ticket.md:9: ../../../../TradingService/Foo.cs` moved from `links` drift (old) to the new `info` row, which lists all 3 such links with `file:line`.
- Controls stay drift: the missing target inside `docs-harness/` (`ticket.md:11`) and a tracked consumer doc outside it (`docs/guide.md:3`). The base-only `info` row is unchanged. In this repository (not a consumer) the row never appears.
- The other 2 rows in that `info` list are links the copy lacks: `research-subagents.md:21` to `.claude/hooks/search_worker_gate.py` (hook not copied) and a sample ticket's link to the repository `README.md`; the old script reported both as drift.

Not attempted: a fresh agent replay that writes a ticket in a consumer and follows the `tickets/README.md` exception.

## Risks

- Any missing file outside `docs-harness/` that a `docs-harness/` file links, in a consumer, is now `info`, including a Harness link to an uninstalled `.claude/hooks/` file. Mitigation: the row lists every link and SKILL step 3 reports it with a proposal.

## Decision and Result

Decision (2026-12-10): keep; STATUS completed. Script behaviour proven in the consumer copy as in #116; the `tickets/README.md` text was reviewed in the diff; no fresh agent replay was run (cost; not requested).
