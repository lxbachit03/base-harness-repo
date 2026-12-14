# Harness Improvement Resource

ID: #174_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Align Permission Epoch issuance across TLA+, Z3, Lean, Rocq and SQLite
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-tla-workflows-skill.md
- harness-improvements/1214-z3-constraints.md
- harness-improvements/1214-lean-proofs.md
- harness-improvements/1214-rocq-proofs.md
- .agents/skills/tla-workflows/references/worker-orders.md
- .agents/skills/tla-workflows/scripts/epoch.py
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/epoch-alignment.md

## Objective

Resolve the disagreement about issuing an order when the same worker still
has an unanswered order from a previous grant. Compare the four formal
models and the cooperative SQLite receiver on the same decisions.

## Purposes

- [x] Catch a model that blocks legitimate work even when all its safety checks pass.
- [x] Keep old results invalid while allowing the worker to act on a new order.

## Current State

The User requested phase 1 at `E:/personal/base-harness-repo`, clean
`main` at `891c479`, three local commits ahead of origin/main. Session
check passed with 173 resources. The [order guide](../.agents/skills/tla-workflows/references/worker-orders.md)
and [#169](1214-tla-workflows-skill.md) require a new order after a regrant.
The receiver and the Rocq implementation scoped pending orders to a worker
and epoch. The default Z3 model covered other actions. Lean started with
an order already issued.

The original TLC search completed at 1,012 distinct states. In a temporary
copy, an extra check required the coordinator to be able to issue when
a real earlier order remained, the grant was active and no live order
existed for that worker. With one worker, one target and two grants,
grant → issue A → revoke → grant violated the check. The unmodified CLI
issued B at epoch 2, refused another issue and rejected A at both claimed
epochs. Only B acquired a result.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `python -I scripts/tlc.py --spec WorkerAuthority.tla --cfg guard.cfg` — "Invariant IssueMatchesHistory is violated." — Check issuance against history and track each worker's outstanding orders by epoch.

## Proposed Improvement

Use the receiver's current behavior as the comparison target. A previous
grant cannot block a fresh order. A pending order for the current grant
must still block a duplicate. An old result must still fail with a new
order outstanding. A model that replaces the old order would hide that
attempt. Preserve it and require a trace with both orders. Revisit this
projection if the receiver changes its key or permits concurrent orders
for one worker in one epoch.

## Scope

Change the TLA+ example and its references in both skill trees, the
formal-methods pilot evidence and this record and route. Preserve the
runtime, default constraint checks, permission policy and existing proof
claims. No host configuration, real grants, routing skill or CI change.

## Progress

2026-12-14. Reproduced the gap on the baseline before editing the models.
Changed [WorkerAuthority](../.agents/skills/tla-workflows/assets/WorkerAuthority.tla)
and both configurations. Keep unanswered orders across grants, key the
issue guard by worker and epoch, and check its availability against a
separate set of live orders. Retain failed attempts. Separate unissued
requests at epoch zero from real dispatch. Model a repeated grant without
revocation too. Updated the two on-demand guides and the Claude copies.

Added [two bounded histories](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/EpochRegrant.tla>),
[Z3 guards](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-guards.json>), Lean issuance properties and
an independent Rocq issuance predicate. Extended the extracted receiver
replay with those histories. [The comparison](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/compare-epochs.py>)
projects each applicable pre-state onto the Lean and Z3 inputs. It rejects
the old log at the first missing regrant history.

## Validation

See [scope, scenarios and reproduction](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>).
Ran the documented commands using disposable ledgers on 2026-12-14.

- TLC 2.19 with Java 25.0.3 generated 224,261 states, 30,487 distinct,
  zero queued. Both regrant histories reached the final issue in a
  separate 19-state search. One-worker probes with explicit revocation
  reached overlapping A and B and successful execution in epoch 2.
  Blocking on any pending epoch or allowing a duplicate broke
  `IssueMatchesHistory`. Dropping A on issue broke `MatchesLedger`.
  Ignoring the epoch broke `RegrantNeedsNewOrder` with B still pending.
- Z3 5.1.0 and cvc5 1.3.4 found both permission and refusal reachable,
  with no overlap or gaps for either modeled decision. Adding a refusal
  for an older pending order conflicted with fresh issuance. Omitting
  the stored epoch from a proposed grant conflicted with stale rejection.
  Restored the original queries. The default policy model was unchanged.
- Lean 4.36.0 checked ten properties and `epochBound` with only
  `propext` and `Quot.sound`. Rocq 9.2 checked 22 proof declarations
  and `Implementation.step` with no extra assumptions. Kernel check
  reported no axioms. In separate scratch copies the old all-epoch
  restriction blocked B in both tools and broke their proofs.
- OCaml 4.14.2 and SQLite matched on 4,449 steps across 103 histories,
  including all 21 new steps. Both extraction routes produced the same
  normalized log (SHA-256 `a58dc134f2fb4426cdec02aa4c8079b8aed9b30ef3de16ed4e789daf44c3da2d`).
  Both solvers matched all 3,437 order decisions. Lean matched 3,359,
  excluding 78 missing IDs. The other 1,012 steps changed authority.

A fresh Codex worker retrieved both guides and ran the original and
restored search, the scope control, two reachability probes and two
mutations. The worker independently replayed both grant sequences
through constrained TLC actions and the CLI. The duplicate issue and
late A were denied, B succeeded and only B held a result. No extra
questions. Separate reachability probes alone could miss the sequence
with A still pending. The two retained histories check it directly.

## Risks

- Safety checks can pass with issuance disabled. Check enabledness and a
  concrete regrant with both orders still outstanding.
- Agreement on a projection can miss differences in stored data. Compare
  complete SQLite rows with extracted Rocq after each step and list what
  the other models omit.
- The bounded example has no UUID history. Keep the relabeled request
  and completed-ID replay in the ledger comparison.

## Decision and Result

Keep the corrected TLA+ model and the focused comparison. The first
divergence at issue B is resolved in both histories. The Python receiver
and Rocq algorithm did not change. Reviewed the routes, mirror, claims,
proof outputs and diff. Findings, record and full Harness checks passed.

This is evidence for the shared decisions under the documented assumptions.
It does not prove arbitrary cross-model equivalence, concurrent database
behavior, caller identity or external effects. The fresh session ran on
Codex. The Claude mirror was checked by file content only.
