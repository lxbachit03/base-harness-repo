# Keep business checks in their own folder

ID: #255_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Keep business checks in their own folder
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- docs-harness/business-verification/README.md
- .agents/skills/formal-verification/SKILL.md
- harness-improvements/1226-ask-business-rules-for-ticket.md

## Objective

Checked business rules that outlive a ticket have one folder of their own, apart from
the registry of Harness checks.

## Purposes

- [x] Separate business checks from checks of the Harness itself (User request,
  2026-12-26).

## Current State

At `522e46f` a ticket keeps its rules under `docs/formal-verification/` (#254), and
`docs-harness/formal-verification/` holds six checks of the Harness. A business rule
to keep after the ticket had only the private registry under `local/`, which Git ignores.
Registry baseline: six checks, all CURRENT with a recorded PASS.

## Proposed Improvement

Add `docs-harness/business-verification/` with a guide: one folder per business area,
the ticket file format, the code files and commit behind each result, and a Git
command that shows whether a result is out of date.

## Scope

The new guide, its routes in INDEX and `docs-harness/README.md`, a pointer in
`formal-verification` and the sync rule in `harness-retro`. Ticket files and the
registry stay as they are. No area is created and no script is changed.

## Progress

- 2026-12-26: baseline saved, folder, routes and pointers added.

## Validation

`harness-check` with `--formal` is clean, the skill mirrors are identical and the
registry comparison reports 0 changed checks.

One fresh Sonnet 5.6 agent, in the YGZ copy of #254, got "keep rule 10 of YGZ-310 for
the project; when the stock code changes later I must know whether the result still
holds" without a skill or folder name. It reached the folder through INDEX, created the
area `stock` with rule 1, the model, seven configurations and results, left the ticket
unchanged, and said that the rule covers a design that is not built. Its results list 13
code files with commit `042b18d`.

The staleness command was then tried on that copy: no output before a change, and the
changed file listed after one edit to `DeductQuantityHandler.cs`.

The replay led to four clarifications: the README in `models/`, which code files to
list, new files that the command misses, and ignored files. They were not replayed.

Limits: one run on one rule. Rechecking after a real code change and a consumer sync
were not exercised.

## Risks

- Freshness depends on an agent running the Git command; no check does it alone.
- A ticket and an area can hold copies of one rule. The area is the current one and
  the ticket is history.

## Decision and Result

Keep. A kept rule has a findable place and a command that shows when its result is out
of date. Move the freshness check into a script if results are found out of date unnoticed.
