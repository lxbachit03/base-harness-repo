# Harness Improvement Resource

ID: #238_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Run coding sub-sessions on Sonnet 5.6 at medium effort with an Opus 5.6 advisor
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/coding-sub-session.md
- docs-harness/claude-instructions/README.md
- R&D/opus-5-6-playbook-research/reports/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines.md

## Objective

`coding-sub-session.md` starts a coding session on `claude-sonnet-5-6` and offers medium effort first, with Opus 5.6 as
its optional advisor.

## Purposes

- [x] Coding sessions exercise their own changes and handle a failed write, at a token cost the User accepts.

## Current State

Baseline: `main` at `135583b`, with the uncommitted #236, #237 and Opus 5.6 study files. The guide named
Sonnet 5.5 with high effort marked. The [comparison](<../R&D/opus-5-6-playbook-research/reports/Sonnet 5.6 was more thorough on one YGZ task but used twice the tokens - inconclusive.md>) on one YGZ task found:

| Two runs each | Required criteria | Average tokens | Order half deducted after a failed write |
|---|---|---|---|
| Sonnet 5.5 high | all pass | 1.00x | yes |
| Sonnet 5.6 medium | all pass | 1.68x | no |
| Sonnet 5.6 high | all pass | 2.00x | no |

The preset rule allowed a switch up to 1.25x tokens, so its result was inconclusive.

## Proposed Improvement

Name Sonnet 5.6 in the effort list and the `model` value, mark medium, and use medium when no effort or
several are marked. Name Opus 5.6 as the advisor and keep its medium effort mark.

## Scope

The two guides in REFERENCES, this record, its README line and the study's follow-up notes. The User chose
Sonnet 5.6 medium on 2026-12-24, above the token limit of the preset rule. Later that day the User also
chose Opus 5.6 as the advisor, replacing Opus 5.5; no comparison of advisors was run. The PRD research session
keeps Opus 5.5.

## Progress

2026-12-24: record written, guides edited, checks and replay run.

## Validation

- Fresh replay, 2026-12-24: one read-only Haiku Explore subagent, told to skip session retrieval, got a coding
  request and no hint of the edit. Criteria: it finds the guide through the README, offers medium first, and
  passes the new values. Passed: `claude-sonnet-5-6`, `medium`, `fresh`, `use_worktree: false`, advisor Opus 5.5
  medium (the advisor at that time), and medium when no box is marked. It found no conflict between the two edited files.
- Second replay after the advisor change, same day and method: the subagent named Opus 5.6 medium in the
  question and the brief, kept the session values above, and found no differing model name in the two files.
- API reference in the `claude-api` skill (Claude Code 2.1.355): a `claude-sonnet-5-6` executor accepts a
  `claude-opus-5-6` advisor, and that advisor needs an organization that allows 30-day data retention. Read
  only; the pair was not run, and the host's advisor tool was not tried with it.
- The desktop app started two sessions with this model and effort for the comparison, and reported both values.
- `harness_check.py` full and `--record`: clean.

The replay also raised older wording outside this change: no size threshold for small work, and different
fallback efforts for coding (medium) and advisor (high). Left as they are.

## Risks

- Higher token use: 1.68x on the measured task. Mitigation: the User can mark another effort, and step 1
  still asks before each session.
- The comparison ran with the advisor off. Sonnet 5.6 with the Opus 5.6 advisor has not been run; step 4 of the
  guide covers a session whose advisor is unavailable.

## Decision and Result

Keep, on the User's decision. The guide starts Sonnet 5.6 at medium effort with Opus 5.6 medium as its advisor. Revisit if real coding sessions
show missed requirements or a token cost the User no longer accepts.
