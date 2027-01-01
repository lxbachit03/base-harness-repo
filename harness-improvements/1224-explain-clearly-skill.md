# Harness Improvement Resource

ID: #235_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the explain-clearly skill for text the User finds hard to understand
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- .agents/skills/explain-clearly/SKILL.md
- .claude/skills/explain-clearly/SKILL.md
- R&D/humanizer-research/explain-clearly-trial/README.md
- R&D/humanizer-research/reports/Humanizer fixes AI tone, not hard text - borrow its safeguards.md
- docs-harness/PERSONA.md

## Objective

`/explain-clearly` re-explains a file, a pasted passage or the previous answer so the
User understands it, with its facts, conditions and certainty unchanged.

## Purposes

- [x] Give the User one skill to call when a `.md` file, a piece of knowledge or an AI
  answer is hard to understand (User request, 2026-12-24).
- [x] Keep the meaning while the wording gets easier: the User acts on the explanation,
  so a changed condition or an invented prohibition does harm.

## Current State

Baseline: `main` at `a263d6f`; the humanizer study and trial are uncommitted. No skill
does this job. The nearest tool is the unselected Zero-Context Newcomer style in
`PERSONA.md`, requested with a one-line message.

Trial evidence, 2026-12-24, on three texts the User had asked about again in one session
(one AI scorer, shuffled labels, one run per arm): one-line message 41/60, draft 1
39/60, draft 2 56/60. The User found the skill's version of text 3 easier to understand.
Draft 3 on a new text kept the point, reasons, conditions and exit codes, but turned
"separate from `evidence.json`" into a ban on writing there, dropped two setup lines of a
command block while claiming all commands were kept, and used three names for one file.

Formal scope: no registered input or modeled rule changes. Ordinary checks and a fresh
replay apply.

## Proposed Improvement

Add the current trial draft as a skill in both skill trees. It adds a rule for each
draft 3 defect. The description triggers on "hard to understand" and "explain again",
and leaves ordinary "what is X" questions alone.

## Scope

Two identical `SKILL.md` files, the Claude, Codex and Antigravity skill lists, this
record and its list entry, and the trial and research-history status. `PERSONA.md`,
constraints, hooks and INDEX stay unchanged.

## Progress

2026-12-24: User approved with "Thêm skill". Skill added. Replay 1 dropped conditions
without saying so, so the skill now keeps every condition that decides whether a step
works or a result counts. Replay 2 ran on that text.

## Validation

Defined before the replay. A fresh agent receives the request a User would send for the
README section "Compare an improvement", the text on which draft 3 failed. Criteria:

1. No "must" or "must not" that the source does not state.
2. Any command the User may run is a whole block, setup lines included.
3. The baseline file has one name, and any comparison is tied to it.
4. Exit codes 1 and 2, same filter, separate baseline and the comparison fallback stay
   correct.
5. The opening gives the point; the repository stays unchanged.

Native checks: both `SKILL.md` copies are identical; full harness check clean.

Two fresh subagents, 2026-12-24, on the same README section. Both had the skill
available, retrieved it through the Skill tool and followed it; replay 1 got a plain
request ("đọc khó hiểu quá, giải thích lại giúp tôi") that did not name the skill,
replay 2 used `/explain-clearly`. Both changed nothing in the repository.

| Criterion | [Replay 1](../R&D/humanizer-research/explain-clearly-trial/outputs/4-skill-replay-1.md) | [Replay 2](../R&D/humanizer-research/explain-clearly-trial/outputs/4-skill-replay-2.md) |
| --- | --- | --- |
| 1. No invented must or must not | pass | pass |
| 2. Whole command blocks | pass | pass |
| 3. One tied name for the baseline | pass | pass |
| 4. Conditions correct | **partial**: omits, undeclared, a new baseline per checkout and after migration, and a report from this checker version | pass |
| 5. Point first, repository unchanged | pass | pass |

Outside the criteria, replay 2 narrows the scope wrongly: it says a direct code change
happens through `improve-harness` or a ticket, while the source lists three separate
cases. It leaves "claim", "runner" and "catalog" unexplained. The skill already covers
both (claims come from the input; gloss each term), so no rule was added.

Limits: one section, two runs, judged by the session that wrote the skill. Replay 2 ran
on `claude-haiku-5-5`, and replay 1 passed that model ID to the harness check. No replay
ran on the model of the User's session. Whether the User understands more is known only
from their choice on text 3 of the trial.

## Risks

- The description adds a little text to every session. Accepted: one sentence pair.
- An explanation can still change meaning. The two-way check lowers this risk; it is the
  same model checking its own work.

Remove the skill if the User finds its explanations no easier than the one-line message.

## Decision and Result

Decision: keep. The two defects from the trial and the one from replay 1 are gone in
replay 2, and the skill triggers from an ordinary request. Explanations can still contain
an error, so the User's first real uses are the remaining evidence. Reopen this record
when an explanation misstates a condition or reads no easier than the one-line message.
