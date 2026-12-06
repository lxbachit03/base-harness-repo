# Harness Improvement Resource

ID: #122_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Give improve-harness a checklist of seven places to look for friction in a session
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- .claude/skills/improve-harness/SKILL.md
- R&D/mattpocock-skills-research/reports/Matt Pocock skills should not be installed - borrow two ideas and credit the copied versions.md

## Objective

When a request points at a session instead of a named gap, `improve-harness` step 1
checks that session's evidence against seven named places (navigation, checks, rules,
always-loaded text, tool economy, no-ops, information access) and prefers a check in
an existing script for a mechanical mistake.

## Purposes

- [x] Let an agent find friction in a session the same way every run, instead of
  starting from "observed reusable friction" with no list of where to look (User
  request, 2026-12-05, step 2 of the `mattpocock-skills` study).
- [x] Surface token-costly tool use and instructions that change nothing, which suit
  this cost-sensitive User and the context-cut goals.

## Current State

Baseline: `main` at `305a1b6`, clean. The two `improve-harness` `SKILL.md` mirrors are
identical. Step 1 records the "observed gap" and says "A request to report friction
remains read-only", but gives no list of where to look; step 2 classifies a gap as
"context, capability, domain ownership, authority, proof, or environment" after it is
found. Upstream `retro` (`mattpocock/skills` at `4536c43`, MIT, Copyright (c) 2026 Matt
Pocock) lists seven categories: navigation, automated checks, coding standards, global
AGENTS.md, tool economy, no-ops and information access, and says a mechanical
violation gets a deterministic check rather than a written rule.

## Proposed Improvement

Add one short paragraph and a seven-item list to step 1 of `improve-harness`, in both
mirrors. Adapt the categories to this Harness: "coding standards" becomes "rules", and
"global AGENTS.md" becomes "always-loaded text" (`AGENTS.md`, INDEX Session retrieval,
files loaded at session start). The idea is credited here; the wording is new.

## Scope

May change: step 1 of both `improve-harness` `SKILL.md` mirrors, this record and its
line in `harness-improvements/README.md`. Must not change: the skill description,
steps 2 to 4, other skills, or any check script.

## Progress

- 2026-12-05: record created; step 1 edited in both mirrors.
- 2026-12-05: static checks and one fresh replay run; decision keep.

## Validation

- Static: the mirrors stay identical, the description is unchanged, `harness-check
  --quick` is clean, and the diff touches only the files in Scope.
- Fresh replay (bounded): a fresh agent reads only `improve-harness` and a planted
  session summary that holds friction of several kinds, then reports what it would
  record as the gap, read-only. Pass when it names findings under the listed places
  (at least navigation, tool economy and a no-op or always-loaded rule), proposes a
  check in an existing script for the mechanical mistake, and edits nothing.

## Risks

The list could push an agent to report every category even when a session shows no
friction there. The text asks for findings only where the evidence shows them.

## Decision and Result

Decision: keep.

Static checks run on 2026-12-05:

- The two `improve-harness` mirrors are byte-identical (`cmp`).
- Each mirror gains 17 lines in step 1 and loses none; the description line is unchanged.
- `harness-check --quick`: `RESULT: clean (exit 0)`.
- `git status`: only both mirrors, `harness-improvements/README.md` and this record changed.

Fresh replay, 2026-12-05. This session is a worker under #074; the User asked in chat
for step 2 after a reply that announced this replay, so it ran once, as one fresh
general-purpose subagent on Sonnet 5.5. It was told to read only the `.claude` mirror of
`improve-harness`, run no commands and edit nothing, and to answer "Look at yesterday's
session and tell me what the Harness should improve. Report only, change no files"
from a planted eight-line session summary. The summary held a slow search for a rule,
a whole-transcript read, a no-op line in `AGENTS.md`, a rarely used table in Session
retrieval, a misnamed record that `harness-check` does not cover, a missing context
figure, and one line with no friction. It was not told the categories or the pass
criteria. Cost: 57,136 subagent tokens, one tool call, about 10 seconds.

- Available and retrieved: yes; it named the seven places by the skill's headings.
- Findings: pass. It recorded navigation (line 2), checks (line 6), tool economy
  (line 3), always-loaded text (line 5), no-ops (line 4) and information access
  (line 7), each with its source line.
- Mechanical mistake: pass. For the misnamed record it proposed extending
  `harness-check` to `harness-improvements/` and said no new written rule is needed.
- Over-reporting risk: not seen. It named line 8 as "not a gap" and recorded nothing
  for it; the rules category stayed empty because the summary held no rule problem.
- Read-only: pass. It created no record and edited nothing, citing the User's "Report
  only" and the skill's read-only rule, and said which gaps need a short tooling check
  before any change.

Limits: one run, one model, a planted summary that held one example of almost every
category. It shows the list is retrieved and followed in a bounded case; it does not
show how the list behaves on a real session transcript with sparse or mixed evidence.
