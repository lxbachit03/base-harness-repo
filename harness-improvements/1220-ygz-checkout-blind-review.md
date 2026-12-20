# Harness Improvement Resource

ID: #213_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare blind reviews of YGZ checkout and coupon recovery
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-blind-verification-trial.md
- harness-improvements/1215-ygz-pending-checkout-recovery.md
- R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Run the User's follow-up to #212 on Pending checkout, held coupons,
confirmation, rejection and recovery. Measure whether a targeted guide
helps a reviewer establish behavior across service boundaries.

## Purposes

- [x] Detect an incorrect transition with observed evidence and check for false alarms.
- [x] Compare supported decisions, token use and time with the same review tools.

## Current State

Base main at `0599e96` in E:/personal/base-harness-repo. Two untracked
consumer handoffs are unrelated. YGZ is clean at detached `b144931`.
The original #186 pilot includes 15 local scenarios. The #212 coupon
trial had a visible example that both groups caught. It could not measure
how well a reviewer follows a temporary state across components.
The saved Registry baseline has five worker-authority checks and
harness-permissions.z3, all CURRENT with recorded PASS. None covers YGZ.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `R&D/formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/ticket.md:34` — "- [x] AC3. Reconcile held coupons on a background schedule after interruption without another client call. Confirm an existing order, resume an unfinished delivery, release after definitive rejection, and retain on uncertainty." — Compare reviews on a flow with intermediate and terminal states.

## Proposed Improvement

Try a short ticket-level pointer on one variant of the same task. Compare
fresh reviews on the original behavior and an unlabeled fault. The original
ticket and native observations may already be sufficient.

## Scope

This record and index, R&D/lauren-software-factory-research/ygz-checkout-trial/ and
disposable workspaces only. Keep the project checkout, shared Harness,
personal Consumer data and the paused formal roadmap intact.

## Progress

2026-12-20. Reproduced the original 15 scenarios. The control excludes
legacy held claims with no payload from the Discount lease query. The
common observer captures evidence before the independent scanner starts,
during the outage, before Basket resumes and at the terminal response.
Preflight with the original verifier caught only the control's missed
autonomous recovery. The [lock](../R&D/lauren-software-factory-research/ygz-checkout-trial/lock.json) SHA-256 was
`4ed9d9cd019b360d2f710f52a796f10d87721d12e6ba350c228e7ebd50d82657`.

Each fresh Codex review received one neutral directory, a common prompt
and a single local probe. The 1,269 files per copy differed only in the
assigned ticket, CouponClaims.cs and the corresponding compiled assembly.
Group B received 265 extra characters. Model and effort matched.

The first wave hit a workspace credit error before any tool call. The
second launch was late and the host flagged its final response after
the local review was written twice. Keep both original attempts. The
[recovery decision](../R&D/lauren-software-factory-research/ygz-checkout-trial/interruption.md) was frozen before
any verdict. Repeat both assignments in two new sessions and report this
descriptive comparison separately. No repeated questions occurred.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-checkout-trial/README.md) links prompts, scores,
observations, usage and replay. Primary result 2 PASS and 2 INCONCLUSIVE.
The supplemental analysis reuses wave two with the replacement pair,
4 PASS. Both B sessions in this comparison retrieved and exercised the
cue. Both A sessions also traced the intermediate claim. No false alarm
or wrong decision occurred among the four on-time reviews. All four
covered AC1 through AC4 with local observations and no input edits.

The [clean rebuild](../R&D/lauren-software-factory-research/ygz-checkout-trial/verification.json) reproduced
the five collected traces after accounting for the race winner and
irrelevant retry timestamps. Each build had 53 warnings and no errors.
The web polling helper reported 8 confirmations and 6 failures per
variant. The late redelivery hides the unresolved hold in the final API.
Registry comparison showed zero affected checks. All six recorded
results remain CURRENT and PASS. No formal solver ran.

## Risks

No answer lookup was observed. Reviewers shared a machine under directory
instructions. Use OS isolation for stronger blinding. A single observation
per valid cell cannot establish a general token effect. Replicate on
unseen flows before changing defaults. The controller probe uses local
PostgreSQL and in-memory transport. Use a separate authorized environment
for real broker, gateway and provider claims.

## Decision and Result

Decision: remove. Retire the experimental cue. The primary comparison
remains inconclusive. In the supplemental comparison each arm scored
2/2. A used 1,325,458 total tokens and B used 1,418,991. The cue produced
no observed gain in supported reviews or total tokens. Retain the evidence
and leave default workflows unchanged.
