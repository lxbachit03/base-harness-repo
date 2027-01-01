# Harness Improvement Resource

ID: #250_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Record only other models' studies in research-history
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- research-history/README.md
- .agents/skills/rnd/SKILL.md

## Objective

`research-history/` holds studies done by models other than Opus 5.6. A study by Opus 5.6 leaves
its report and notes in `R&D/` only.

## Purposes

- [x] Keep the folder as a trace of other models' R&D (User, 2026-12-26: "mục đích của folder này
  để để lưu vết rnd của model khác thôi").
- [x] Stop writing Opus 5.6 entries that the User then has to delete (User, 2026-12-26: "Không ghi nữa").

## Current State

- Baseline: `main` at `7c97536`. `research-history/README.md` told the coordinator to record every
  Deep Research and R&D run there. Six Opus 5.6 entries were deleted on the User's request the same day.
- INDEX, `RESEARCHER.md` and the root README point to that README and state no rule of their own. The
  `rnd` skill sends every BaleSBH study into `research-history/`.
- No registered formal input is affected.

## Proposed Improvement

State the condition in `research-history/README.md`, its owner, with where an Opus 5.6 study goes and
the attribution line its report carries. Match the `rnd` skill's Output section.

## Scope

Those two files, the skill in both mirrors. The remaining Opus 5.6 entries stay until the User asks.

## Progress

2026-12-26: rule changed.

## Validation

- Fresh Haiku Explore agent, four cases, read-only: an Opus 5.6 study goes only to `R&D/`, Sonnet
  subagents included; an Astra study gets an entry; an old entry goes only on the User's request, links
  first. It was unsure about the BaleSBH route and the report folder of an Astra study, and what
  "delete" covers. The wording was then corrected; those points had no second replay.
- Full `harness-check` clean; both skill mirrors match.

## Risks

- The rule names one model. When the User moves to a newer model, update the name.

## Decision and Result

Keep. The README of `research-history/` is the single owner of the rule.
