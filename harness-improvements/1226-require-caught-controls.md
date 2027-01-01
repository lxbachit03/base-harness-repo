# Record a formal PASS only after planted faults are caught

ID: #252_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Record a formal PASS only after planted faults are caught
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/formal-verification/scripts/registry.py
- docs-harness/formal-verification/README.md
- R&D/formal-methods-skills-research/reports/Keep the local formal skills and borrow checks against false passes.md

## Objective

A registered check can declare controls: small wrong edits that its verifier must refuse. The
registry runs them on a copy during capture and refuses PASS when one is missed. For TLC, every
invariant and property in the configuration needs a control that names it.

## Purposes

- [x] A recorded PASS means that the same verifier was seen to fail on a wrong input.
- [x] A property that has never failed is visible.

## Current State

The guides ask the agent to weaken a guard by hand; nothing records or repeats it. Of the six
registered checks only `tla` has a stored negative control (`scope-only.cfg`), and it covers one of
nine invariants. In the study, small automatic edits to `WorkerAuthority` left 36 of 120 uncaught.

Formal baseline before the edit: 6 of 6 checks CURRENT with a recorded PASS.

## Proposed Improvement

Add optional `controls` to a check. `--capture` applies each edit to a temporary copy of the declared
inputs and runs the same command. Declare controls for all six registered checks.

## Scope

`registry.py`, `tlc.py` (lists the property names it checked), the registry guide and skill, the six
definitions, and new runs of those checks. Added on the way: the invariant `GrantNeedsWork` in the
worker model and `--no-gaps` in the Z3 `check.py`. Consumer registries without controls keep working.

## Progress

- 2026-12-26: the User chose this change from the study's proposals.
- The 36 uncaught edits were reviewed one by one. Most change only a display label or the monitor, sit in
  a branch for another `Mode`, or repeat a guard that another condition already enforces. Removing
  `ChangeScope` leaves the same 30,487 states, since revoke and grant reach them too. One was a real
  gap: a closed or read-only task could hold a grant and no property said otherwise. `GrantNeedsWork`
  now does.
- The Z3 claim says that each case has a decision, but `check.py` exited 0 on a case without one.
  `--no-gaps` makes that exit 1; the default is unchanged.

## Validation

All runs on 2026-12-26, Windows 11: TLC 2.19, Z3 5.1.0, cvc5 1.3.4, Lean 4.36.0, Rocq 9.2 (Docker).

- **Registered checks**: the edits made all six STALE. All were rerun and recorded PASS, and every
  control was caught:

  | Check | Controls | Result |
  | --- | --- | --- |
  | `worker-authority.tla` | 14: one per invariant of the main configuration, 3 reachable states, 1 for the regrant replay | 30,487 and 19 distinct states |
  | `worker-authority.z3` | 3, one of them a missing decision | no conflict, no gap |
  | `worker-authority.lean` | 5 | 11 theorems |
  | `worker-authority.rocq` | 5 | 13 theorems |
  | `worker-authority.replay` | 2 | 3,437 decisions with Z3 and cvc5, 3,359 with Lean |
  | `harness-permissions.z3` | 3, one per action | no conflict |

  `replay` read the OCaml and SQLite log of 2026-12-24, not a new one.
- **The mechanism itself**: a harmless edit, an edit that breaks the syntax and a fault caught by
  another property all count as missed. An absent or repeated `find`, an `expect` text that a clean run
  prints, an edit of the runner or of an undeclared file, and an absolute path into the checkout are
  refused. A TLC property without a control, a receipt without controls and a record that leaves a
  control out give no PASS. A check without controls still records PASS.
- **A finding by the controls**: no Lean theorem breaks when `canSubmit` ignores the epoch that a request
  claims. The registered Lean claim does not mention it, and `replay` catches the edit.
- **Fresh replay**: one new Sonnet 5.6 agent registered a coupon model with a planted invariant that is
  always true. It was not told about the plant. It declared one control per property; the one for the
  planted invariant was missed. It recorded INCONCLUSIVE, named the empty invariant and proposed a
  replacement without editing the model. There was no run with the old registry.

## Risks

- A control for a proof shows that the proof broke, not that the theorem became false.
- Controls cover the faults someone thought of. They do not measure all weak spots of a model.

## Decision and Result

Keep. A registered check with controls can record PASS only after its verifier refused every planted
fault, and no TLC property may be left without one. All six base checks now have controls.
