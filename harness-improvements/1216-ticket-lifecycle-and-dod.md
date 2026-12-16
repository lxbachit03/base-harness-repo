# Harness Improvement Resource

ID: #192_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check ticket lifecycle and Definition of Done before handoff
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- docs-harness/tickets/README.md
- docs-harness/templates/ticket.md
- docs-harness/templates/ticket-DoD.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/ticket-solving/SKILL.md
- harness-improvements/1123-ticket-awaiting-user.md
- harness-improvements/1210-completed-ticket-status-check.md

## Objective

Catch inconsistent ticket state, missing records and unresolved User
items during ticket work and full Harness checks.

## Purposes

- [x] Give every agent the same reproducible checks before resolution.
- [x] Identify blocked work without asking the User to settle optional items.
- [x] Preserve the distinction between resolution and authorized closure.

## Current State

Clean main at `622bd18` in E:/personal/base-harness-repo, 22 commits
ahead. The User selected #192 after the deterministic checks review.
Saved the Registry baseline. The five worker-authority checks and
harness-permissions.z3 were CURRENT with recorded PASS verdicts.
They cover separate claims from ticket acceptance.

The full checker passed the base repository. It also returned clean
on a disposable checkout with a resolved ticket under active/ and
required item U1 still open. Existing checks cover Markdown links,
folder READMEs and the completed folder's status.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `docs-harness/tickets/README.md:135` — "Acceptance proof marks a ticket resolved, and only while `ticket-DoD.md`" — Check for open required items before resolution and for terminal records.
- `docs-harness/tickets/README.md:21` — "Every ticket needs ticket.md, initialized from templates/ticket.md, and its own" — Verify each ticket's files, decision index and applicable manifest.

## Proposed Improvement

Use one read-only check in harness-check for the full inventory and
one selected workspace. Exercise the resolution rules before changing
status. Keep acceptance judgment and closure authority with their owners.
Retire duplicate checks if the ticket format acquires a native validator.

## Scope

Both copies of harness-check and ticket-solving, the ticket guide,
this record and its index. Preserve real tickets, decision history,
User answers, Registry data and quick session retrieval.

## Progress

2026-12-16. Reproduced the missed blocker and inspected the existing
pilot and ticket templates before editing.

Added [ticket checks](../docs-harness/tickets/README.md#automated-ticket-checks)
to the full inventory and a scoped `--ticket` mode. The
[ticket workflow](../.agents/skills/ticket-solving/SKILL.md) invokes the
checker at intake and handoff, with `--check-resolution` before marking
a ticket resolved. Only an authorized move changes a ticket to completed.
Both skill trees carry the same implementation.

## Validation

**Before and after.** On the same disposable T-42, the checker from
`622bd18` returned 0. The new full run returned 1 and named U1,
the required item still open on a resolved ticket. Quick mode retained
the structural checks. Session output matched the previous script for
GPT-6 and for Claude and Gemini on Antigravity.

**Lifecycle.** With a required question open, intake, ready, in-progress
and blocked passed current-state inspection and failed the resolution
check. An optional question with a default passed both before resolution.
Leaving it open on a resolved record returned 1. A resolved active
ticket and a completed ticket with closed items both passed.

**Records.** Across 42 disposable cases, 32 deliberately inconsistent
records returned 1 and 10 valid or review-only cases returned 0. These
covered missing files, wrong folders, empty evidence, duplicate IDs and
fields, dates, unresolved items, defaults, waivers, decision indexes,
manifest entries and broken anchors. The first run missed duplicate
artifacts and rejected a validation log in a fenced block. Corrected
both cases and reran the set. Invalid command combinations and paths
outside the ticket workspace returned 2. File hashes stayed unchanged.

**Existing evidence.** Copies of four YGZ research tickets passed the
resolution check. The completed code-graph pilot passed after allowing
a parenthetical note on a decision status. Its unchecked criterion and
the example default U4 surfaced for review. The source-only sample
remained outside the ticket inventory. A disposable Git consumer kept
the existing informational handling of a missing branch-specific link.
A raw attachment named ticket.md did not become a second ticket.

**Fresh replays.** A read-only worker distinguished C-11's required
blocker from C-12's closed item and found C-13's inconsistent resolution
and broken decision link. C-12 stayed clean despite its sibling.
The worker identified ambiguous optional-item wording and reused labels
in the sample data. Clarified the guidance and separated the example
questions. A second fresh worker reported U1 as the blocker, offered
U2's default without waiting for an answer, and retained the closure
boundary. No repeated questions or edits. Both snapshots retained
their original hashes.

**Repository.** Finding quotes, record structure, metadata, links,
routes, mirror and diff checks passed. The Registry reported zero
changes from baseline. Six checks retained CURRENT and recorded PASS.
No solver rerun was needed.

## Risks

Free text can describe a changed scope or missing evidence. Surface
uncertain cases for review and never grant closure or infer acceptance.

## Decision and Result

Decision: keep. The checker catches structural conflicts before
resolution and leaves the working records untouched. It checks the
current snapshot. Reviewers still verify actual product behavior,
the authority for decisions and any approval to close a ticket.
