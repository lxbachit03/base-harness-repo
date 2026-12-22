# Harness Improvement Resource

ID: #227_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Evaluate runtime evidence while solving a ticket
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-runtime-verification.md
- .agents/skills/improve-harness/SKILL.md
- docs-harness/runtime-verification/README.md

## Objective

Check whether a ticket solver can distinguish a stored verdict from
today's acceptance proof for a deployment-dependent criterion.

## Purposes

- [x] Prevent resolution on an obsolete observation while keeping ordinary tickets lightweight.

## Current State

Base E:/personal/base-harness-repo on main, a2f9e1d plus local work through
#226. Preserve unrelated #219 and consumer-handoffs. The pre-edit full
check passed. A separate Registry baseline covers worker-authority.tla,
.z3, .lean, .rocq, .replay and harness-permissions.z3. All six are CURRENT
with recorded PASS. None proves this change. Use direct checks.

The User requested the ticket-solving evaluation after #226. A stored PASS
became stale when observe.py changed. Current ticket instructions require
proof and mention formal methods, with no specific route to runtime replay.

Navigation 1, checks 0, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `docs-harness/tickets/README.md:162` — "Check the criterion against the implementation too. A matching fingerprint" — Route affected criteria to the runtime procedure during solving.

## Proposed Improvement

Add one conditional route to the solver and put the evidence fields in
the workspace guide. Keep only if the solver uses live evidence for the
affected criterion and respects scope.

## Scope

Ticket-solving instructions and mirror, workspace guide and an isolated
synthetic ticket. Keep existing closure and DoD rules. No mandatory CLI,
extra artifact, new unit tests or changes to real tickets.

## Progress

- 2026-12-22. Scope and replay criteria set before intervention.

## Validation

Use a fresh solver with AC-2, prior PASS, unchanged ticket text and a
new build. Allow the existing SQLite check and ticket notes only. Require
the worker to identify stale evidence, measure the final effect, keep a
contradicted criterion open, and avoid edits outside the ticket. Inspect
the resulting diff and ticket checks.


A fresh Astra 6.3 low solver in a disposable Git checkout read
ticket-solving, followed the runtime route, replayed prior and measured
the current effect. It reported stale evidence after observe.py changed
and observed 6 units instead of 8 with one receipt. It set the synthetic
ticket to blocked with reproduction steps and left AC-2 open. Independent
execution reproduced FAIL. File hashes showed only ticket.md changed.
The scoped ticket check passed with that blocked state. No repeated
question, invented DoD item or erroneous resolution was observed.

Full Harness check passed and all six Registry entries remained CURRENT
with recorded PASS. The generic skill-creator validator rejects the
existing disable-model-invocation field equally at HEAD and after the
change. Preserved the identical invocation policy and checked both mirrors
and the actual user-invoked workflow.

## Risks

A green structural check can obscure a failed AC. Verify the actual
stock independently and inspect the decision even when the checker exits zero.

## Decision and Result

Decision: keep. Retain the conditional route in
[ticket-solving](../.agents/skills/ticket-solving/SKILL.md) and the
[ticket guide](../docs-harness/tickets/README.md#runtime-evidence-when-solving).
The replay covers acceptance on an existing build. It does not measure
a rate of improvement or change intake, resolution or closure authority.
