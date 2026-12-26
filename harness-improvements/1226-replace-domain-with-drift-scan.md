# Replace domain records with a drift scan of business rules

ID: #256_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Replace domain records with a drift scan of business rules
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- docs-harness/business-verification/README.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/formal-verification/SKILL.md
- harness-improvements/1226-separate-business-verification-folder.md

## Objective

The Harness keeps no domain records. Each full harness check compares the kept
business rules with new commits and with the decisions in tickets, logs what drifted
and leaves every update to the User.

## Purposes

- [x] Stop maintaining descriptions that many contributors make outdated (User request,
  2026-12-26).
- [x] Find drift from commits and from decisions in active and completed tickets, and
  keep a log of it (User request, 2026-12-26).
- [x] Update a rule or result only after the User approves (User request, 2026-12-26).

## Current State

At `522e46f` plus #255, `docs-harness/domain/` holds only its guide. The checker has a
`--domain` mode for domain records; the skill `domain-audit` and two templates write
them. Nothing compares ticket decisions with kept rules, and the commit comparison of
#255 is a command an agent has to run by hand. Registry baseline: six checks, all
CURRENT with a recorded PASS.

## Proposed Improvement

Remove the domain folder, its templates, skill and checks. Add `--business` to the
checker and to every full run, a ledger of reviewed ticket decisions, a drift log that
only the checker writes, and a drift review in `formal-verification`.

## Scope

The checker may write one file, `drift-log.md`, in its own repository. It changes no
rule, result, decision or ticket. History that mentions domain records stays as it is.

## Progress

- 2026-12-26: baseline saved, checker and guides changed. Deleted `docs-harness/domain/`,
  the skill `domain-audit`, `templates/domain.md`, `templates/domain-entity.md` and the
  `{service-name}` scaffold; `522e46f` still holds them. A consumer keeps its own folder.
- 2026-12-26: the lesson on the Harness now teaches kept rules and drift, and its page was
  rebuilt. The published copy of that page still shows the former text.
- 2026-12-27: the User agreed to record the four decisions of the sample pilot ticket as
  no business rule, and asked for a note that these rows are only an example, so that an
  agent in a consumer repository does not take them for project data.

## Validation

**Checker.** Fourteen cases on a disposable copy of a .NET project: rule without listed
code, no change, uncommitted edit, commit, new file in a listed folder, settled and
unsettled decisions, approved updates, ticket moved to completed, rewrapped text,
superseded and deleted decision, unreadable row, unknown commit, no Git. After the first
run, "no Git" no longer reads as an unknown commit. In every case only `drift-log.md`
changed, and `--root` on another checkout wrote nothing.

**Fresh replays**, on a copy with one harmless commit, one commit that outdated a factor,
one decision against the kept rule and one that is no business rule:

| Run | Result | Change made |
| --- | --- | --- |
| 1 | Found all drift and the contradiction, but used `--no-save` | The skill says the User approved the log for every run |
| 2 | Saved the log, but only counted the unreviewed decisions and missed the contradiction | The skill requires reading them before the report |
| 3 | Answered with the `--quick` result of session start | INDEX says that a request for a harness check means the full check |
| 4 | Full check, log saved, contradiction and outdated factor found, nothing updated | None |
| 4, after "only 3 and 4" | Recorded those two decisions, their rows closed, the other two stayed open | None |

**Formal claims.** Three constraint files named the removed parts and are registered
inputs. The new sentences concern kept business rules, which neither the permission
model nor the worker model covers, so no modeled rule changed. Reruns with every control
caught, then recorded: `worker-authority.tla` (14 controls), `harness-permissions.z3` (3)
and `worker-authority.replay` (2), each PASS. All six checks are CURRENT.

**Limits.** Runs 1 to 4 differ in agent as well as wording, one run each. No run repeated
a TLC model after approval of a code update. A ticket's rule list counts as one decision.

## Risks

- The comparison sees files and wording, not meaning. An agent reads each finding, and
  the User decides.
- A rule that lists too few files hides drift. The guide asks for every file a model
  step rests on and allows folders.
- The log is a shared file and can conflict when two branches run the check. Take
  either side and run the check again.

## Decision and Result

Keep. The scan found each planted drift, and updates waited for the User. Return to a
domain folder only if agents repeatedly lack knowledge that neither the code, the
tickets nor the kept rules hold.
