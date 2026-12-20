# Harness Improvement Resource

ID: #212_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare blind YGZ reviews with and without a feature verification hint
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- R&D/lauren-software-factory-research/
- R&D/formal-methods-skills-research/research_notes/ygz-agent-comparison/
- harness-improvements/1215-ygz-formal-methods-controlled-trial.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Test the User's requested comparison of two unlabeled YGZ patches. Measure
the marginal effect of a ticket-level verification hint during review.

## Purposes

- [x] Detect a reproducible coupon defect while avoiding a false report on the passing patch.
- [x] Check whether observed results or measured costs justify a wider trial.

## Current State

Base main at `83ab39a` in E:/personal/base-harness-repo, one commit ahead.
Two untracked consumer handoffs are outside scope. The detached YGZ checkout
is clean at `b144931`. The earlier trial #187 saw a ceiling on all six drafts.
Independent rounding still failed 602 of 2,354 cases in its negative control.
The pre-edit Registry report shows CURRENT and recorded PASS for the five
worker-authority checks and harness-permissions.z3. None models YGZ pricing.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `R&D/formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md:32` — "Run `python -I trial.py probe` for the public batch. Optional extra cases" — Measure whether pointing from the feature to an independent comparison improves a blind review.

## Proposed Improvement

In disposable copies only, add a short cue to compare line discounts in
cents with an independent calculation. The existing observer and public
examples stay available in both conditions. A public example may already
be enough. Drop the proposed cue if the predeclared comparison finds no gain.

## Scope

This record, its index and research data under
`R&D/lauren-software-factory-research/ygz-blind-trial/`. Keep the source
checkout, shared workflows, private Consumer data and Registry untouched.
The study concerns on-demand verification guidance. The paused formal
methods roadmap stays paused.

## Progress

2026-12-20. Verified the Base and YGZ revisions, prior grader, source
extraction, local package source and observer. Reproduced the original
2,354-case scores for the baseline (632), M-final (2,354) and the
independent-rounding control (1,752). Locked the [protocol](../R&D/lauren-software-factory-research/ygz-blind-trial/protocol.md),
rubric, source fingerprints and shuffled draw before dispatch. The
[lock](../R&D/lauren-software-factory-research/ygz-blind-trial/lock.json) SHA-256 was
`646f432e37e02a6581ed03b0920a0dcff59f0fc6500364b1c5dc9caf7ecc7d42`.

Two waves used four separate copies and fresh Codex sessions with the
same model and effort. All received the common prompt, changing only
the absolute workdir. Across the 758 input files, only the assigned
ticket and C# implementation differed. Both B sessions received the
247 additional characters. Both A sessions already compared real
observations with policy. All four opened the ticket and exercised
the available observer. No repeated questions or incorrect verdicts.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-blind-trial/README.md) links submissions, receipts,
metrics, scoring and the replay command. All four reviews passed all
four criteria. Both arms found the allocation and precision issues on
the faulty patch and gave bounded passes on M-final. Commands ran in
the assigned roots. The recorded ticket reads confirmed that only B
saw the cue. No input file outside scratch changed.

Fresh extraction, builds and [replay](../R&D/lauren-software-factory-research/ygz-blind-trial/verify.py)
reproduced all three score and output hashes, 52 probe inputs including
repeats, cross-patch comparisons and offline scores. Registry comparison
found zero impacted checks. All six initial results remain CURRENT with
recorded PASS verdicts. No solver ran. YGZ arithmetic is outside those
models. Real C# and the independent exact-rational grader supplied the
application evidence.

## Risks

The coordinator knew the design. Reviewers had neutral working directories,
no inherited chat and no grading files. The command audit found no answer
lookup. This was procedural isolation on a shared host. Use stronger
isolation for an adversarial evaluation. The public batch caught the defect.
Use an unseen multi-step scenario to investigate harder discovery problems.
Cache use varied. Keep total tokens and cached input separate. No currency
cost was available.

## Decision and Result

Decision: remove. Retire the experimental cue with the disposable copies.
Keep the research evidence. Both arms scored 2/2. Total tokens were 519,550
for A and 613,458 for B. Uncached input plus output fell from 48,266 to
44,175. The primary decision rule used total tokens. With no improvement
in supported reviews or total token use, leave shared guidance unchanged.
This trial does not compare having an observer with having none.
