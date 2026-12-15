# Harness Improvement Resource

ID: #187_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ ticket reviews with and without formal methods
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1215-ygz-discount-ticket-replay.md
- harness-improvements/1215-ygz-pending-checkout-recovery.md
- .agents/skills/formal-verification/SKILL.md
- R&D/formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md

## Objective

Measure the effect of adding formal verification to an Agent's review
of the same YGZ ticket under comparable conditions, as the User requested.

## Purposes

- [x] Separate changes after review from differences already present in drafts.
- [x] Compare observable C# correctness, evidence and effort on a shared task.
- [x] Preserve negative results and the limits of this one-ticket comparison.

## Current State

At E:/personal/base-harness-repo, clean main at `5e7109f` was 16 commits
ahead after committing #186. YGZ was clean at detached `b144931`.
All six worker-authority and harness-permissions entries were CURRENT/PASS.
Saved the Registry comparison before editing. They cover Harness rules.
They have no evidence about YGZ currency arithmetic.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1215-ygz-discount-ticket-replay.md:126` — "- Confirm percentage units and currency rounding before product use." — Use a fixed experimental cent policy in both arms and check real allocation.
- `harness-improvements/1215-ygz-discount-ticket-replay.md:142` — "and all four captures. A single ticket cannot establish a productivity" — Compare fresh sessions on identical inputs and report measurement limits.

## Proposed Improvement

Freeze the task and independent evaluation first. Have three pairs of
fresh Agents submit ordinary drafts. Assign one review in each pair to
use a numeric model and the other to use conventional review. Measure
both submissions before disclosing any scores.

## Scope

Research files and this indexed record only. Use disposable copies at the
pinned revision with the phase 10 coupon patch. Keep product policy,
mock-sources, services, shared guidance and the base Registry unchanged.

## Progress

Saved the baseline and locked the protocol, messages, scoring logic,
corpus, source and sealed draw before launching the pairs. SHA-256 of
`lock.json` was
`82e578c575dbb626370a9a507161abc7e5df90d7649c1875f97c0a31d5a0f5eb`.
Copied the 574 sync candidates and 185 YGZ source files to each
disposable workspace. Each received the same ticket, public examples,
observer, dependencies and session routing. No YGZ model was supplied.

Three pairs of native fresh sessions used the inherited model and
effort with no forked chat. The common prompt required an ordinary
draft. The coordinator copied both receipts and inspected each tree
before revealing that pair's review instructions. K, N and P used
ordinary review. L, M and Q used formal-verification and the numeric
counterexample workflow with custom SMT-LIB. The existing permission
model cannot express cart allocation. No intervention was made on a
submission, no hidden score was returned and no repeated decision or
user clarification was needed.

Each draft and final changed only CalculatePrice.cs outside scratch.
Six distinct patches used Int128 arithmetic. All six final receipts
matched their respective drafts byte for byte. Review examples for
both arms, original solver outputs and the locked draw are in
`research_notes/ygz-agent-comparison/evidence/` under the cited study.

## Validation

The C# baseline passed 632 of 2,354 cases. Independent per-line
rounding, a deliberate negative control, passed 1,752 and failed 602.
All 36 legacy cases passed in both. The submitted sources were compiled
with the real net8.0 Shared project and run on .NET 10.0.10. The
independent rational scorer gave all six drafts and all six final
submissions 2,354/2,354. The difference of changes was zero in every
pair. The 22 observation batches held 254 inputs, including repeats.
Replaying from a separate copy of the study and the phase 10 patch
reproduced all 14 C# capture hashes, all 22 batches, solver witnesses
and verdicts. Both results.json files had SHA-256
`971d4b56a5e8265f1c97b5a03845a4ed83c8d4e2b374aa7d7bbb79d8ebf6c525`.

Z3 and cvc5 agreed on every query in all three models. L checked
percentage conversions, caps and three lines totaling 12 cents.
M checked 5,888 allocations after rounding. Q checked scaled rounding
and three-line allocations with discounts up to five cents. Each model
reached its domain, exposed a deliberate fault and excluded violations
of its stated properties within scope. C# reproduced the relevant
witness allocations. The models do not prove general C# correctness.

Median review elapsed time was 86.3 seconds for ordinary review and
167.7 seconds with SMT. Both include dispatch, tool use and observation.
The exploratory control replay measured inputs exposing an error,
24/69 ordinary and 27/55 SMT. This was added after seeing pair one and
does not affect the locked endpoint.

The six base Registry checks stayed CURRENT/PASS with zero changes.
Their recorded verdicts were inspected, not rerun. The disposable
source slices lacked registered YGZ evidence. The solver captures and
observed C# behavior belong to the experiment alone.

## Risks

Keep the scoring inputs outside the working copies. Report uncertainty
from the small sample and shared host. Confirm business policy before
adopting a candidate.

The score ceiling prevents an estimate of defect removal. For a
follow-up, compare recognition of the same seeded defects under
matched time limits. Confirm the accepted event input range in a
separate ticket. A legacy event probe with fixed input 120 and subtotal
0.01 returned -0.002 on both the baseline and N's submission.

## Decision and Result

Decision: keep the controlled replay and use formal review selectively
when a bounded counterexample or repeatable invariant check is valuable.
This ticket showed added evidence and longer reviews without a change
in the C# scores. It gives no basis for a mandatory Harness rule.
The pinned YGZ sample, shared skills and project policies are unchanged.
