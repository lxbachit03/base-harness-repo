# Report vacuous TLC runs as inconclusive

ID: #251_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Report vacuous TLC runs as inconclusive
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/tla-workflows/scripts/tlc.py
- .agents/skills/tla-workflows/references/model-checking.md
- R&D/formal-methods-skills-research/reports/Keep the local formal skills and borrow checks against false passes.md

## Objective

`tlc.py` returns `inconclusive` (exit 2) with a reason when a completed search checked no
property, or when no step reached a state beyond the initial ones.

## Purposes

- [x] A green TLC run means that a named property was tested on states the model reached.
- [x] The script, not the agent's memory, catches the two empty cases.

## Current State

Both traps ran on 2026-12-26 at `25ade21` with TLC 2.19 and returned `completed`, exit 0:

- `Vac`: an invariant, but the guard `x > 5` never holds from `x = 0`; 1 distinct state.
- `Noinv`: 4 states, no invariant or property in the configuration.

The guide asks the agent to check coverage by hand. The script printed the counts without a warning.

Formal scope: `tlc.py` is an input of `worker-authority/tla`, and `worker-authority/replay`
requires that check. Baseline before the edit: 6 of 6 checks CURRENT with a recorded PASS.

## Proposed Improvement

After a clean TLC finish, read the staged configuration for a named invariant or property, and
compare the distinct states with the initial states that TLC reports.

## Scope

`tlc.py`, its guide, the Claude mirror, and new runs of the two affected registered checks. No
change to the models, the registry definitions or the earlier records.

## Progress

- 2026-12-26: the User chose this change from the study's proposals.

## Validation

All runs on 2026-12-26, Windows 11, TLC 2.19, Java 21.

- **Traps**: `Vac`, `Noinv`, a commented-out property, an empty `INVARIANTS` list, a self-loop only
  and 2,000 initial states without a step all give exit 2 with a reason.
- **Unchanged verdicts**: a violated initial state and a liveness loop give exit 1. A safety model, a
  liveness model and one with duplicate initial states give exit 0. The last one first came out
  inconclusive, because TLC reports duplicates under message 2191; the script now reads both.
- **Registry**: the edit made `worker-authority/tla` and `worker-authority/replay` STALE and touched
  no other check.
  - `tla` was rerun and recorded PASS: `WorkerAuthority` 30,487 distinct states and `EpochRegrant`
    19, both from 2 initial states. The control `scope-only.cfg` still violates `RegrantNeedsNewOrder`.
  - `replay` was rerun and recorded PASS: 3,437 decisions with Z3 5.1.0 and cvc5 1.3.4, 3,359 with
    Lean 4.36.0. It read the OCaml and SQLite log made on 2026-12-24. Its sources equal the current
    files and its hash equals the one in #174. The log itself was not produced again.
  - Final state: 6 of 6 CURRENT with a recorded PASS.
- **Fresh replay**: one new Sonnet 5.6 agent checked a refund model with a planted double refund that
  no step could reach. The old script returned `completed`, exit 0. With the new one the agent
  called the first run vacuous, found the missing delivery step and, on a copy with that step, the
  trace with two refunds. It was not told about this change. There was no run with the old script by
  an agent, so this shows that the message is understood, not that an agent would have missed the fault.

## Risks

- A model that only enumerates initial states, or that checks only for deadlock, now gives exit 2.
  The reason in the output says why; the guide names both cases.
- The configuration is read as text. A keyword the reader does not know could hide a property and
  give exit 2, never a false pass.

## Decision and Result

Keep. A run without a property, or without a step to a new state, can no longer exit 0. A model that
is vacuous in part still passes; the guide keeps the reachability witness for that.
