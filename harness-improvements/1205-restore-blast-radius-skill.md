# Harness Improvement Resource

ID: #118_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Restore the blast-radius skill after the main rollback, retested on YGZ
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- .claude/skills/blast-radius/SKILL.md
- .agents/skills/blast-radius/SKILL.md
- .agents/skills/blast-radius/LICENSE-pstack.md
- R&D/pstack-cursor-plugin.md
- docs/tools/claude/README.md
- docs/tools/codex/README.md
- docs/tools/antigravity/README.md
- docs-harness/harness-constraints/1120-work-shape-proof-completion.md

## Objective

The model-invoked skill `blast-radius` is back in `.claude/skills/` and `.agents/skills/`,
byte for byte as first added in commit `7d27b26` (ported from pstack, MIT notice kept), and
the three tool READMEs list it again.

## Purposes

- [x] Give agents a skill that finds what a change breaks outside its diff and proves the
  fact its safety depends on with a script that runs the real code (User, 2026-12-05:
  "oke thêm skill này vào harness repo đi", after the YGZ retest below).

## Current State

Baseline: `main` at `486426c`, clean tree. The skill was added in `7d27b26` (old record
`#116_IMPROVE_HARNESS_1130`, three replays) and left `main` when it was reset to
`f367515` plus `ff25694`; that reset also reused ID #116 for another record. No other
skill does this job.

## Proposed Improvement

Restore the skill folders and the three README lines from `7d27b26` unchanged. Leave out
the rest of that commit: the `R&D/pstack-research/` study and the search-gate changes.

## Scope

Two skill folders, three README lines, this record and its list entry. No INDEX route,
constraint or hook change.

## Progress

2026-12-05: retest on YGZ run; files restored with `git checkout 7d27b26 --` and
`git apply`; both skill copies compared equal.

## Validation

- Quick and full harness check; inspect the diff.
- Fresh replay: a subagent follows the skill on a real diff in a scratch clone.

## Risks

- Skill description adds a little always-loaded text in each session. Accepted: it is
  one line, as in `7d27b26`.

## Decision and Result

Replay (2026-12-05, before the restore): a fresh Claude Sonnet 5.5 subagent (about 79k
tokens, 71 s) followed the skill on the uncommitted coupon fix `discountValue < 1` to
`<= 1` (7 lines in 4 Basket handlers) in a scratch clone of
`lxbachit03/YGZ-Microservices-Multitenancy` at `b144931`.
- Load-bearing fact found: a stored PERCENTAGE value of 1 means 100% in decimal form and
  1% in percent form, so the fix turns "100% read as 1%" into "1% read as 100%".
- Proof reached rung Ran: a scratch script calls the shipped
  `CalculatePrice.CalculateEfficientCart`; stored 1 gives 10 off 1000 before and 1000 off
  1000 after; 0.05, 0.1, 0.5, 10 and 100 are unchanged. The main session reran it with the
  same output. The storage convention stayed at rung Pointed (decimal coupon seeds,
  percent event-item seeds, no validation in `CreateCoupon`).
- The clone's tree, index and stash stayed unchanged; step 6 was correctly not offered.

Decision: keep; STATUS completed. Limits: one scenario, one model; the replay ran on the
`7d27b26` text, which is the text restored.
