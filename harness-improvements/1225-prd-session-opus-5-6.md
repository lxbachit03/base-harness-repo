# Harness Improvement Resource

ID: #242_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Run prd-research sub-sessions on Opus 5.6 at high effort
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/prd-research-sub-session.md
- docs-harness/claude-instructions/README.md
- R&D/opus-5-6-playbook-research/reports/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines.md

## Objective

`prd-research-sub-session.md` starts the PRD research session on `claude-opus-5-6` at high effort.

## Purposes

- [x] PRD research finds more of the gaps between a PRD and the code, at no higher cost.

## Current State

Baseline: `main` at `b0987b7`, with the uncommitted comparison files. The guide named Opus 5.5 high (#077). The
[comparison](<../R&D/opus-5-6-playbook-research/reports/Opus 5.6 beat Opus 5.5 on one PRD at lower cost - switch rule met.md>)
on one PRD, two runs per model, found:

| Average, high effort | Score of 17 | Material false statements | Estimated cost |
|---|---|---|---|
| Opus 5.5 | 15.5 | 2 | 7.71 USD |
| Opus 5.6 | 16.75 | 1 | 6.75 USD |

All five conditions of the switch rule, fixed before the runs, were met.

## Proposed Improvement

Name Opus 5.6 in the step 1 question, the `model` value and the fallback of step 4. Keep high effort.

## Scope

The two guides in REFERENCES, this record, its README line and the study's follow-up note. The User chose the
switch on 2026-12-25. Skill, brief and session settings stay as they are.

## Progress

2026-12-25: record written, guides edited, checks and replay run.

## Validation

- The desktop app started two sessions with this model and effort for the comparison, and reported both values.
- Fresh replay, 2026-12-25: one read-only Haiku Explore subagent, told to skip session retrieval, got a PRD request
  and no hint of the edit. Passed: it found the guide through the README, asked first with Opus 5.6 high, passed
  `claude-opus-5-6`, `high`, `fresh`, `use_worktree: false`, `wake_when_done: true`, applied step 4 for a main
  session on Opus 5.5, and found no differing model name in the two files. It started no session.
- `harness_check.py` full and `--record`: clean.

## Risks

- Small sample: one PRD, two runs per model, and Opus 5.6 wrote the PRD and the answer key.
- A main session below Opus 5.6, Opus 5.5 included, cannot start this session, since the host ignores a higher
  model. Step 4 of the guide then asks the User whether to run the skill in place.

## Decision and Result

Keep, on the User's decision. Revisit if real PRD sessions miss requirements that Opus 5.5 found, or cost clearly more.
