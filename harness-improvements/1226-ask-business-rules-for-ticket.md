# List a ticket's business rules before formal verification

ID: #254_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: List a ticket's business rules before formal verification
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/formal-verification/references/ticket-files.md
- docs-harness/tickets/README.md
- docs-harness/tickets/active/01-sample-ticket/docs/formal-verification/README.md

## Objective

When the User calls `/formal-verification` for a ticket without naming a rule,
the agent lists the business rules that the ticket puts at stake, with their
sources, and the outside factors that could break them, then asks which rules to
check.

## Purposes

- [x] Let the User start from a ticket instead of phrasing a rule such as "never
  sell more than the stock" (User request, 2026-12-26).
- [x] Keep the User in charge of which business rules are true before a model
  is built on them.
- [x] Surface as many possible faults as the evidence supports, including those from
  the environment, stored data and third parties (User request, 2026-12-26).
- [x] Keep the list, the choice and the results in the ticket, so a later session
  continues from them (User request, 2026-12-26).

## Current State

At `e859444` the skill's "Guide the user" section covers a bare call (a
seven-choice menu), a missing target, changes and an ambiguous claim. It has no
path for a ticket. "A rule ID, workflow name, file or short example can suffice"
lets an agent treat a ticket name as a complete request and choose the rule alone.

The registry baseline shows six checks, all CURRENT with a recorded PASS.

## Proposed Improvement

Add a ticket route to `formal-verification`: read the ticket and the code it
touches, list the rules with source and origin, ask, and check only the confirmed
rules.

## Scope

`SKILL.md` of `formal-verification` and its `.claude/skills/` mirror. The route
applies to a call by the User. `ticket-solving` keeps using acceptance criteria
without this question. For a ticket folder under `docs-harness/tickets/` the skill
writes `docs/formal-verification/`, its manifest rows and its folders in the INDEX
tree. The ticket's other files stay unchanged.

## Progress

- 2026-12-26: baseline saved, route added.
- 2026-12-26: the first replay asked six questions, one unrelated to any listed
  rule. Revised to at most three, each tied to a rule number with a suggested
  answer, and replayed.
- 2026-12-26: the User asked for every relevant rule and for outside factors
  (environment, data in the database, third parties). Removed the limit of seven
  rules, added the factor table and passed the factors on to the check.
- 2026-12-26: the User asked for a file skeleton in `01-sample-ticket`, then for the
  skill to create such files itself. Added `references/ticket-files.md`, the save steps
  in `SKILL.md` and a pointer in `docs-harness/tickets/README.md`.
- 2026-12-26: two replays named unclear points. Clarified the manifest rows, the INDEX
  tree, the gaps to report, the result of an unbuilt feature and saved fault configs.

## Validation

Native checks: `harness-check` is clean with identical skill mirrors. The registry
comparison with the baseline reports 0 changed checks and 6 CURRENT.

Replay on 2026-12-26 with fresh Sonnet 5.6 agents, one run per case, in partial
copies holding the YGZ Ordering and Catalog code and a sample ticket "cancel a paid
order". The ticket had five criteria and a planted conflict: a fee of 10% in AC3 and
5% in the BA note. The criteria were set before the runs.

| Case | Observed |
| --- | --- |
| Old text, ticket only | Restated the criteria, chose two checks alone and asked one question, about the fee. No list to choose from. |
| New text, ticket only | Seven rules with origin and source, including unstated ones: refund once, cancel only one's own order, a forged payment notice. Raised the fee conflict, recommended a set, asked and stopped. Six extra questions. |
| Revised text, ticket only | Same behavior with three questions, each with a rule number and a suggestion. |
| Revised text, simulated answer "only number 2" | Checked rule 2 alone, listed the other six as unchecked and kept the model outside the checkout. |
| New text, ticket plus a named rule | Went straight to that rule without the list. |

File hashes were unchanged in the old and new copies after the first three runs.
Two findings were confirmed in the code: the VNPay notice endpoint is anonymous and
its signature result is unused. Three of the agent's TLC configurations were run
again with the same results: `current` and `no_guard` violate the refund rule,
`fixed` completes with 289 states.

After the second request, two more fresh runs used the same ticket with the shared
code and compose files added:

| Case | Observed |
| --- | --- |
| Ticket only | Fourteen rules in three groups with one numbering, and 17 outside factors in the four groups, each tied to rule numbers and marked seen or to check. Named the services it had not read, asked three questions and stopped. |
| Ticket plus the rule "stock returned equals stock deducted" | No list or question. Nine outside factors for that rule, then the proposed method. |

Confirmed in the code: the order has no payment time, no transaction number and no
version column, and domain events are dispatched before the save completes. The first
case found the seven earlier rules and added others, so the earlier limit did hide
rules.

After the third request, two fresh Sonnet 5.6 agents worked one after the other in a new
copy; the second had only the saved files and a simulated answer:

| Case | Observed |
| --- | --- |
| Ticket only | Twelve rules and 13 factors saved in `business-rules.md`, with a README, a new manifest and the INDEX tree. The reply showed both tables, asked three questions and stopped. No model. |
| New session, "only 2 and 10, fee 10%, the other two as you suggest" | Read the saved list, did not ask again, copied the answer, wrote two models and `results.md` with all twelve rules, ten marked not checked. Factors A, C, F, I and K were in the models. |

The saved configurations were run again: both complete (595 and 644 states), all four
protections of rule 10 are caught when removed, and two single changes of rule 2 are
caught. The agent did not claim more than that. One factor was settled by running the
real enum with Ardalis.SmartEnum 8.2.0: every `EOrderStatus` has value 0, so
`PAID != PENDING` is false and the status guards block nothing. Reading the code alone
had led an earlier analysis in this work to the opposite conclusion.

The last clarifications of `ticket-files.md` were made after these runs and have not been
replayed. The first agent wrote and removed one temporary file outside its copy, and
printed values of a development settings file in its own output.

Limits: one ticket and one run per case. A longer list still gives no guarantee that every fault is found. The skill was given by path, so automatic
selection was not tested, nor was a call from `ticket-solving` or another host.

## Risks

- A rule read from code can be a bug rather than an intention. Each rule carries
  its origin, and the User confirms it before a check.
- A long list moves the work back to the User. The list is ordered by harm,
  grouped above ten, and comes with a recommended set.

## Decision and Result

Keep. The old text let the agent choose the claims; the new text gives the User a
sourced list to choose from, and a named rule still skips it. Remove or shorten the
route if Users often answer "all" without reading the list.
