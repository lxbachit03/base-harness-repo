# Harness Improvement Resource

ID: #214_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ checkout reviews with and without runtime verification
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-checkout-blind-review.md
- R&D/lauren-software-factory-research/ygz-checkout-trial/
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Measure the effect of access to the runnable Checkout observer on blind
Agent reviews, as requested by the User after #213.

## Purposes

- [x] Distinguish defect detection from observed runtime evidence.
- [x] Compare time, token usage, correct decisions and false alarms on both YGZ variants.

## Current State

Base main in E:/personal/base-harness-repo at `65d1fbc`, three commits ahead.
Two untracked Consumer handoffs are outside scope. YGZ is clean at detached
`b144931`. In #213 both arms had runtime access. The primary comparison
was incomplete. The supplementary comparison did not isolate tool access.
All five worker-authority checks and harness-permissions.z3 are CURRENT with
recorded PASS on the pre-edit Registry snapshot. They do not cover Checkout.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1220-ygz-checkout-blind-review.md:81` — "cue. Both A sessions also traced the intermediate claim. No false alarm" — Hold instructions constant while varying access to the runtime observer.

## Proposed Improvement

Give only one arm the prebuilt, isolated runtime observer and launcher.
Hold ticket, scenario source and YGZ code constant within each pair. A
source-based explanation can earn full credit. Count actual captures
separately. Source inspection alone may identify the faulty query.

## Scope

Research under `R&D/lauren-software-factory-research/ygz-runtime-comparison/`, this record,
its index and isolated temporary fixtures. Leave default instructions,
application checkout, shared configuration, formal roadmap and Consumer
data unchanged.

## Progress

2026-12-20. Checked the previous replay, original ticket, local dependencies
and pinned PostgreSQL image. Built the same two variants and checked the
traces before dispatch. The original oracle reports PASS on the reference
and misses autonomous recovery of lost-after only on the seeded variant.

Froze the [protocol](../R&D/lauren-software-factory-research/ygz-runtime-comparison/protocol.md), common ticket,
rubric, assignment, runtime driver and source fingerprints.
The SHA-256 of the [lock](../R&D/lauren-software-factory-research/ygz-runtime-comparison/lock.json) was
`972ecec0caa95379487c0530ba7573c759993e3aedef28ffb9e093349b906951`. Each pair
shared 979 byte-identical files. Only B had the 290 additional runtime
files. Each of the four fresh Codex sessions used the same model and
effort, a private directory and a six-minute limit. No inherited chat,
prior reviews or answer key. Arm launch order reversed on the second patch.

## Validation

All four read the ticket and supplied one in-scope decision. A had no
runner or capture. Both B sessions used their driver once and retrieved
their own observations. No repeated questions, wrong verdicts, input
changes or timeouts. One search in B used an invalid Windows wildcard.
The reviewer recovered by reading the source. Both A and B found the
filter that strands a legacy claim, explained the masking effect of
redelivery and accepted the reference without a false alarm.

The [report](../R&D/lauren-software-factory-research/ygz-runtime-comparison/README.md) links individual answers,
observations, usage, the common rubric and runnable checks. Both runtime
captures agree with the independent grading of all 15 scenarios and the
client helper. The offline audit and clean native replay both passed.
The race winner can vary. Each reviewer supported all four
criteria with source or runtime observations. Registry comparison found
zero affected checks. All six stored verdicts remain CURRENT and PASS.
The actual YGZ evidence is outside those models. No solver ran.

## Risks

Isolation was procedural. Audited working directories and command records
show no label lookup. Both arms could read the scenario source. Repeat
on another flow before proposing a default. Account for tool development,
maintenance, cache, scheduling and reviewer time separately. Production
broker and payment behavior require their own authorized environment.

## Decision and Result

Decision: keep. Retain this comparison and the reusable observer as a
candidate for a wider pilot. Leave shared workflows unchanged. Supported
decisions were 2/2 in each arm. A used 1,790,106 tokens and B used
1,425,965, down 20.3%. Uncached input plus output fell 33.3%.
Mean time to submission increased from 86.246 s to 90.085 s.
Both B reviewers obtained execution evidence and ran the probe while
reading code. One run per cell cannot establish general savings.
