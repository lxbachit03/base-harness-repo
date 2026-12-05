# Harness Improvement Resource

ID: #119_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Herdr coordinators send a worker its open items, at most twice
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- docs-harness/HERDR-TUI.md
- docs-harness/HERDR-APP.md
- harness-improvements/0922-agy-done-signal-reliability.md
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5

## Objective

The review step of both Herdr guides tells the coordinator to check a worker's report
against what done looks like in the brief, to send open items that have no stated
blocker back to the same worker at most twice, and to report items still open to the
User.

## Purposes

- [x] Stop a coordinator from accepting a worker's report as finished work while items
  of the brief are still open (User, 2026-12-05: "Có, sửa #4", after the comparison of
  the Opus 5.5 and Sonnet 5.5 prompting guides).

## Current State

Baseline: `main` at `887df8a`, clean tree. Step 7 of `HERDR-TUI.md` and step 5 of
`HERDR-APP.md` said only "Send follow-up work to the same name"; neither said when to
send it, what to send, or when to stop. The Opus 5.5 prompting guide (read 2026-12-05)
reports that the model can end a turn on a text-only report while work is open, and
advises naming the open items and capping automatic continuations at two or three.
Local evidence is indirect: #029 saw false `done` and `idle` signals inside one long
turn. No worker in this repository has been observed stopping early on a report.

## Proposed Improvement

Add the check, the follow-up, the two-message cap and where blocked or still-open items
go to both review steps, and add "any items still open" to both Done lines.

## Scope

Two review steps and two Done lines, this record and its list entry. No constraint,
INDEX route, skill or hook change.

## Progress

2026-12-05: both guides edited. Replay 1 exposed a gap (no rule for a named blocker or
for items open after the cap); one sentence added to both guides, then replay 2 ran.

## Validation

- Quick and full harness check; inspect the diff.
- Fresh replay: a subagent given only the edited step and a worker report with one open
  item and no blocker says what it does next.

## Risks

- Extra follow-ups add worker turns and cost. Bounded by the cap of two.
- A coordinator may resend an item the worker could not do. Mitigation: only items whose
  report names no blocker are resent.

## Decision and Result

Replay 1 (fresh Claude Sonnet 5.5 subagent, about 56k tokens, 11 s, `HERDR-TUI.md` only,
three cases on a three-item brief):
- Open item, no blocker: sent the item by name to the same agent as follow-up 1 of 2,
  then re-read and re-inspected the diff. Pass.
- Named blocker: sent no follow-up and reported the item to the User. Pass, but only by
  inference from the Done line; the step had no rule for it.
- Still open after two follow-ups: sent no third message and reported to the User. Pass,
  by the same inference.

Revision: both guides now say that items with a named blocker and items still open after
the second follow-up go to the User in the report.

Replay 2 (fresh Claude Sonnet 5.5 subagent, about 56k tokens, 8 s, `HERDR-APP.md` only,
same three cases): all three passed, and cases 2 and 3 now quote the new sentence instead
of inferring. Remaining inferences are minor: its own follow-up wording, reusing the
`DONE-<N>` marker for a follow-up send, and counting only follow-ups about open items.

Decision: keep; STATUS completed. Limits: bounded scenarios with no real Herdr worker;
one model; no worker in this repository has yet been seen stopping early on a report.
