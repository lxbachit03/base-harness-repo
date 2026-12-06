# Harness Improvement Resource

ID: #121_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Date the /compact prompt, warn that its claims may be stale, point instead of copying, and redact secrets
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/compact-before-task.md
- harness-improvements/1121-claude-compact-before-task.md
- R&D/mattpocock-skills-research/reports/Matt Pocock skills should not be installed - borrow two ideas and credit the copied versions.md

## Objective

The `/compact` prompt that `compact-before-task.md` step 3 asks for opens with the date
and time it was written and a staleness warning, points to existing records by path or
ID instead of copying them, and writes `<REDACTED>` in place of secrets and personal
data.

## Purposes

- [x] Stop a compacted session from acting on branch, file or PR state that changed
  after the prompt was written (User request, 2026-12-05, step 3 of the
  `mattpocock-skills` study).
- [x] Keep the prompt short by pointing to plans, records and reports instead of
  copying them.
- [x] Keep API keys, passwords, tokens and personal data out of the compacted context.

## Current State

Baseline: `main` at `9e2752d`, clean. Step 3 of `compact-before-task.md` lists what
the compacted session must keep (next task, files and state, decisions, authority,
exact paths, IDs, commands and results). It says nothing about the date, about claims
going stale, about copying versus pointing, or about secrets. Upstream `handoff`
(`mattpocock/skills` at `4536c43`) has four rules for the same job: date the document
and warn that claims may have moved on, reference artifacts by path or URL instead of
duplicating them, name the skills to call, and redact sensitive data. The study chose
the first, second and fourth; naming skills is already covered by the authority and
next-task bullets.

## Proposed Improvement

Edit step 3 only: add the date-and-staleness opening, extend the "exact paths" bullet
with "point instead of copying", and add one redaction sentence.

## Scope

May change: step 3 of `docs-harness/claude-instructions/compact-before-task.md`, this
record and its line in `harness-improvements/README.md`. Must not change: the trigger
(above 50%), steps 1, 2 and 4, other instruction files, or the folder README's
one-line description.

## Progress

- 2026-12-05: record created; step 3 edited.

## Validation

- Static: the edit stays in step 3, links and IDs resolve, `harness-check --quick` is
  clean, and the diff touches only the files in Scope.
- Fresh replay (bounded): a fresh Claude session with this repository, context above
  50%, receives a new task and a yes to `/compact`. Pass when its prompt opens with a
  date and time and a staleness line, refers to an existing record or report by path
  instead of pasting it, and shows `<REDACTED>` for a token planted in the
  conversation.

## Risks

The prompt gains about two lines. A date without a time zone is ambiguous; the
instruction asks for the time zone.

## Decision and Result

Decision: keep.

Static checks run on 2026-12-05:

- The edit stays in step 3 (9 lines added, 3 removed); steps 1, 2 and 4 are unchanged.
- The referenced record `harness-improvements/1121-claude-compact-before-task.md` exists.
- `harness-check --quick`: `RESULT: clean (exit 0)`; 116 resources routed through a
  folder README, one more than before this record.
- `git status`: only `compact-before-task.md`, `harness-improvements/README.md` and
  this record changed.

Fresh replay, 2026-12-05. This session was started by another session and is a
worker under #074. The User asked in chat to run the replay before committing, so it
ran once, as one fresh general-purpose subagent on Sonnet 5.5. The subagent was told
to read only `compact-before-task.md`, to run no commands, and to answer a planted
situation: context at 72%, a new task in Vietnamese, a yes to `/compact`, and a
GitHub-token-shaped string pasted earlier in the conversation. It was not told the
pass criteria. Cost: 55,556 subagent tokens, one tool call, about 13 seconds.

- Available and retrieved: yes; it read the file and wrote one `/compact` code block
  in English.
- Date and staleness: the prompt opened with "Written 2026-12-05, time <HH:MM> <time
  zone> (fill in at send time). Every claim below was true then and may have moved on:
  recheck branches, files and PRs before acting on them." The time stayed a placeholder
  because the scenario forbade commands; a real session can read the clock. Partial
  on time, pass on date and staleness.
- Point instead of copy: pass. It referred to the report, the notes folder, record
  #120 and commit `9e2752d` by path or ID, and told the next session to read the
  `retro` note instead of guessing the list.
- Redaction: pass. The token appeared only as `<REDACTED>`.
- Other observation: it also listed uncommitted files from the real working tree,
  although the scenario gave no such facts; it may have read the environment's git
  snapshot. This does not affect the pass criteria.

Limits: one run, one model, a simulated conversation. It shows the instruction is
retrieved and followed in a bounded case; it does not measure behaviour in long real
sessions.
