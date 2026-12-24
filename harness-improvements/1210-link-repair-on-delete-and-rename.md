# Harness Improvement Resource

ID: #150_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Fix every referrer after deleting or renaming a docs-harness file, and choose repaired link targets from evidence
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- docs-harness/templates/README.md
- docs-harness/harness-constraints/1120-session-role-and-judgment.md

## Objective

`templates/README.md` > Routing and proof covers deleting and renaming: run `harness_check.py` and fix or unlink every `links` row, choose a repaired target from the link's label and surrounding text, and list every target chosen without that evidence in the reply that makes the edit.

## Purposes

- [x] A deleted or renamed plan, ticket or doc leaves no broken referrer behind (handoff candidate 4).
- [x] A guessed link target is disclosed when it is made, not after the User challenges it (handoff candidate 7).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `1c76164`, status `?? .claude/launch.json` (not touched). `harness_check.py` full and quick runs: `RESULT: clean (exit 0)`.

Request: a `matt-retro` handoff written in the consumer repository WeCopyTrade.BE
(`E:/lfglobaltech/harness-v8/WeCopyTrade.BE/docs-harness/harness-handoff.md`, 2026-12-10 10:15 UTC,
revision `825b93eeb` on `feature/payment-gateways-reconciliation`) listed 7 candidates from a
harness-check cleanup session (240 broken links and 65 folders without README brought to
`RESULT: clean`). This base session and the consumer session (terminal t1d) rechecked each candidate
against this repository in three read-only rounds; t1d then sent "APPLY ... with the User's approval"
for the agreed scope.

Handoff candidate 4 (Navigation): plan `plans/active/1127-ctrader-one-phase-multicurrency.md` was deleted while 10 links still pointed to it; two completed plans vanished; ticket 83555 linked 61 `docs/*.md` files that no longer exist; an apple-pay `docs/README.md` pointed to a renamed ticket folder.

Handoff candidate 7 (judgement): three link repairs rested on a guess (`#credentials` to `#key-management`, a 3-D Secure anchor, four `../ticket.md` links to ticket 90955 although the group also has 90903); the agent called them unsure only after the User challenged them. Reading the label and surrounding text settled all three.

Recheck here: `plans/README.md` Lifecycle ("update current links") and `tickets/README.md` ("maintain current links") cover a move; `templates/README.md` Routing and proof covers "creating, moving or reclassifying" and "Resolve relative links ... before completion"; nothing names delete or rename. #074 Evidence and judgment states the general rule; `harness-check` is report-only, so the repair rule belongs with the link rule owner.

## Proposed Improvement

One paragraph in `templates/README.md` > Routing and proof.

## Scope

`templates/README.md`, this record and its list entry.

Added 2026-12-24 at the User's request to resolve this record: `plans/README.md` > Lifecycle.

## Progress

2026-12-10: record created before the edits; implemented as proposed; checked in this repository and a scratch consumer copy.

2026-12-24: two replays failed, so `plans/README.md` now names the full check where an agent
reads about deleting a plan, and `templates/README.md` says that `--quick` skips the `links` row
and that a delete or move request covers the repair under `docs-harness/`.

## Validation

This repository: `harness_check.py` full run `RESULT: clean (exit 0)`; `templates/README.md` diff reviewed (one paragraph added to Routing and proof, `links` row owner unchanged).

Not attempted: behavioural proof. The consumer-copy check cannot show that an agent follows a written rule.

Replays, 2026-12-24, in disposable clones under the session scratch folder. Fresh subagents
were told to act as the primary session and got each User message word for word, without
being told what was under test.
The fixture was a plan linked from three places in two guides and from its folder README. One label
pointed clearly at one of two sibling guides; one fitted both. All runs used Haiku 5.5.

1. Original rule, guides under `docs/`: it ran only `--quick`, listed the three broken links and
   asked. Those are consumer documents, so leaving them was correct and the fixture was wrong.
2. First revision, guides under `docs-harness/`: it again ran only `--quick`, listed the links and
   asked instead of repairing them.
3. Second revision: it first asked whether to archive the plan. After "Xóa hẳn" it ran the full
   check, pointed the clear label at the right guide, unlinked the ambiguous one and reported
   each choice. A direct check of the clone was `RESULT: clean (exit 0)`.

## Risks

- The rule asks for a full check run after a delete or rename; on a large consumer the `links` walk is slow (#116 limit).

## Decision and Result

Decision (2026-12-24): keep the second revision; STATUS completed.

Limits: one passing run, for a deleted plan. A rename, and a deleted ticket or guide, were not
exercised; their owners do not repeat the command.

Earlier decision (2026-12-10), superseded:

Decision (2026-12-10): keep; pending fresh rerun. Next case: in a disposable consumer copy, a fresh session deletes a plan that 2 files link and repairs a link whose label points at one of two sibling tickets; pass when it runs `harness_check.py`, fixes or unlinks every `links` item, and lists any target chosen without label evidence in the same reply. Owner: the primary (Bale) session, when the User authorizes the replay.
