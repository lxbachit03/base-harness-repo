# Harness Improvement Resource

ID: #172_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Prove worker order properties in Lean and guide proof checks
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- .agents/skills/lean-proofs/SKILL.md
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/PermissionEpoch.lean
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/lean.md
- .agents/skills/tla-workflows/scripts/epoch.py
- .agents/skills/tla-workflows/assets/WorkerAuthority.cfg
- harness-improvements/1214-tla-workflows-skill.md
- harness-improvements/1214-z3-constraints.md

## Objective

Prove seven Permission Epoch claims with Lean 4, expose five broken designs
and compare the decisions with the local SQLite receiver. Evaluate the
official proof method against ordinary Lean use. Create a guided skill only
if the trials show a benefit.

## Purposes

- [x] Establish that old orders stay invalid across arbitrarily many regrants in the model.
- [x] Detect an over-restrictive check as well as one that accepts stale work.
- [x] Give users a short question-driven path to reproducible proofs when the evidence supports it.

## Current State

On 2026-12-14 the User requested the proposed pilot. Baseline
`E:/personal/base-harness-repo` was clean on `main` at `5bf68bc`,
one commit ahead of origin/main. The full check passed with 171 IDs and
36 mirrored skills. No tracked Lean source or Lean, Lake or Elan on PATH.
TLC checks a finite configuration. The Z3 model covers individual decisions.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/tla-workflows/assets/WorkerAuthority.cfg:5` — "  MaxGrants = 2" — Prove the stale-order property by induction for arbitrary finite histories.

## Proposed Improvement

Compare the pinned [lean-proof method](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/SKILL.md)
with ordinary Lean use. Borrow the axiom audit from
[ODIN](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-lean-proofs/SKILL.md).
A proof could cost more than bounded enumeration. Keep only guidance
that improves completion, diagnostics, verification or effort on this
trial. Retire the example if it no longer follows its receiver.

## Scope

This record and its listing, the Lean experiment under the formal methods
research folder and, conditionally, the new skill and its Claude mirror.
Use an isolated toolchain and disposable cooperative ledgers. Leave live
authority, existing skills, host settings and session startup unchanged.

## Progress

2026-12-14. Recorded the baseline before modeling. Selected the Windows
x64 Lean 4.36.0 release, the official method at `7d3da02` and the ODIN
guide at `8ce0e87`.

Verified SHA-256 before extracting the
[Lean release](https://github.com/leanprover/lean4/releases/tag/v4.36.0)
in scratch. Used Lean commit `611c117`, Lake 5.0.0-src and the standard
library. Left the host PATH and both upstream packages unchanged.

Developed the [Lean model](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/PermissionEpoch.lean>) against
[epoch.py](../.agents/skills/tla-workflows/scripts/epoch.py). Checked the
proof and mutation controls before adopting the skill. The official
one-step procedure cost more on the seven proofs. A separate comparison
showed a benefit for checking proof submissions. Kept that operation in
[audit.py](../.agents/skills/lean-proofs/scripts/audit.py). Use fine-grained
diagnostics for stuck proofs. The [guided entry](../.agents/skills/lean-proofs/SKILL.md)
routes to the [verification guide](../.agents/skills/lean-proofs/references/proving.md).

## Validation

### Proofs

The scratch Lake build passed. From the model directory run
`lean -DwarningAsError=true PermissionEpoch.lean` to reproduce the standalone
check. All seven declarations passed without holes or warnings. Both skill
copies independently checked all seven names. Each uses `propext`. L03 also
uses `Quot.sound`. Lean reported no other axioms for these targets.

| ID | Checked claim |
| --- | --- |
| L01 | A grant strictly increases the epoch of a non-closed task. |
| L02 | A stored epoch different from the current one rejects any request. |
| L03 | Revoke and regrant the same scope. An old order stays invalid through any finite list of subsequent grant, revoke and close events, even if relabeled. |
| L04 | A successful submission produces a row that rejects any further submission. |
| L05 | A different worker identifier cannot submit the order. |
| L06 | Closing an authority bars submission after any finite later history. |
| L07 | A newly issued, unused order with matching fields succeeds while active. |

The L03 induction proves that no later event lowers the grant counter.
L07 rules out a receiver that rejects every request. The abstraction starts
after order lookup. It assumes a single task per ledger, valid labels and
persistence of the returned row. It uses natural numbers without overflow.

### Five counterexamples

Used separate scratch copies. For each change Lean rejected the proof
suite. In a second copy with only the modified definitions, Lean proved
the violating instance by `decide` without axioms. After restoration it
reported that each same instance was false. The original proofs passed again.

Use active task `proof-pilot` at epoch 1, action `prove`, target `epoch`.
Let `o` be an order issued to `b`, and `r` its original request.

| Changed guard or update | Confirmed witness | Affected claim |
| --- | --- | --- |
| Remove the epoch equalities | After revoke and same-scope grant at epoch 2, the receiver accepts `o` and `r`. | L02, L03 |
| Preserve the epoch on grant | Regrant stays at 1 and accepts the old order. | L01, L03 |
| Remove the submitted check | A second submission succeeds on the row returned by the first. | L04 |
| Remove worker equality | Change only the request worker from `b` to `a`. It succeeds. | L05 |
| Set the acceptance condition to false | The matching fresh submission fails. | L07 |

### Two workers and the receiver

Two independent Codex workers returned their order fields and proof file
hashes. The coordinator verified the files and submitted to a disposable
SQLite ledger. No worker wrote to the ledger. Used the first order from
`a` before revocation. Held the result from `b` across revocation and
two same-scope regrants. Both prepared new proofs under new orders at
epoch 3. Accepted the new `b` result and closed the task before the new
`a` result. A grant attempt after close failed.

Replayed the recorded inputs in Lean, updating authority and accepted rows
from the model's own transitions. All four prechecks and thirteen submit
decisions agreed. The two successes were `a` at epoch 1 and `b` at epoch 3.
The eleven refusals covered a duplicate, wrong worker, revocation, four
epoch mismatches including relabeling, wrong target, wrong action and two
attempts after close. A new SQLite connection found exactly the expected
two result hashes across four orders and a closed task at epoch 3.

### Matched trials

For proof construction, two fresh sessions started with byte-identical
definitions, statements and seven placeholders. Both kept the statements,
finished all seven proofs and produced the same axiom sets. Timing runs
from the first scaffold check through the final compilation, excluding
session startup. The check count includes the initial scaffold.

| Procedure | Seconds | Lean checks | Corrections after failed steps |
| --- | ---: | ---: | ---: |
| Ordinary Lean | 38.81 | 2 | 0 |
| Official lean-proof | 133.52 | 26 | 4 |

The guided session also made eight deliberate goal probes with `done`.
The scaffold had compiled with seven warnings and seven `sorryAx`
dependencies. Exit status alone could not certify those proofs.

For review, two other fresh sessions checked the same six files against
seven required local theorem names. The manual reviewer used Lean,
`#print` and `#print axioms`. The assisted reviewer used the scratch
auditor. Both correctly passed two complete files and rejected the
other four. The manual run took 26.18 seconds including a Unicode output
retry. The assisted run took 16.58 seconds. This single pair is evidence
of a working review procedure, with no general speed estimate.

All six files compiled with default Lean settings. With warnings promoted
to errors Lean caught a helper with a placeholder and a proposition declared
as a definition. The auditor also rejected a renamed theorem and an
unapproved axiom reached through a helper. Verified separately that an
imported theorem and a local function cannot satisfy a theorem target.

### Fresh skill replay

A fresh Codex worker retrieved the skill. The bare invocation yielded a
single Vietnamese question with five choices. A combined proof and runtime
comparison asked for existing observations or a disposable trial. Choosing
refutation without a statement offered concrete examples. The question
flow was simulated in text.

A complete request went straight to Lean. The worker proved
`min n limit ≤ limit` for natural numbers. It used `n = 1` and `limit = 0`
to prove the corresponding universal claim about `max` false.
All three declarations passed the auditor. Added a direct link to
`epoch.py` and clarified how to negate existential claims. The follow-up
resolved that link and proved `¬ (∃ n : Nat, n + 1 ≤ n)` without axioms.

## Risks

- The translation may drift. Compare the same orders and effects with the receiver.
- A missing proof may compile. Inspect each target's axiom dependencies.
- One pair of sessions cannot establish general speed. Record the scope and cost.
- An unrelated or weakened theorem can have acceptable axioms. Review the
  statement and hypotheses against the requested claim before accepting it.

## Decision and Result

Keep the guided skill and the standalone audit. Use incremental checks
when blocked instead of requiring a tool call per tactic. The measured
benefit is repeatable rejection of incomplete proof sets and unexpected
assumptions through one command. Both review sessions reached the same
verdicts.

Reviewed the final diff, routing, both skill validators and four matching
file pairs. Findings, record and full Harness checks passed. No existing
constraint or receiver changed. The Lean proof does not certify the Python
interpreter, SQLite concurrency, finite counter storage or caller identity.
The pilot did not exercise a live question widget, automatic skill discovery,
other hosts, Mathlib projects or an independent proof kernel.
