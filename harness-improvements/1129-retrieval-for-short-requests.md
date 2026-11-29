# Harness Improvement Resource

ID: #114_IMPROVE_HARNESS_1129
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Run the full Session retrieval for short and read-only requests
CREATED: 2026-11-29
STATUS: completed
REFERENCES:
- AGENTS.md
- docs-harness/INDEX.md
- harness-improvements/1129-session-start-token-cut.md

## Objective

A fresh session given a one-line or read-only question runs every Session retrieval
step before its first task tool call, and its first answer opens with the
harness-check RESULT line.

## Purposes

- [x] Keep task authority, project constraints and Claude instructions (for example the
  search-worker rule) in force for short questions (User accepted the fix on 2026-11-29:
  "Apply and replay").
- [x] Make skipped retrieval visible from the first answer, without reading transcripts.

## Current State

Baseline: `main` at `0c4a893` plus the uncommitted #113 changes. Two fresh sessions given
short search questions read only INDEX.md and then searched directly: S1 of 2026-11-24
(`858a2ffb-f6bb-47f6-a1c3-d2f3d4b24303`, old INDEX) and replay-113 of 2026-11-29
(`3a147954-f3d0-4465-b85d-98862a48b7e6`, new INDEX). A larger task on the old INDEX ran
the full retrieval. AGENTS.md said only "Complete its mandatory session retrieval", and
step 2's RESULT report had no observable place.

## Proposed Improvement

- AGENTS.md: run every Session retrieval step before the first tool call or answer for
  the task, whatever the request's size, naming the one-line question and the read-only
  lookup as branches.
- INDEX Session retrieval: the same size branch in its opening sentence; step 2 puts the
  RESULT line at the top of the first answer.

## Scope

AGENTS.md, INDEX.md, this record and its list entry. No hook or setting; a
`SessionStart` hook stays the fallback if the replay still skips.

## Progress

2026-11-29: record created; wording changed in AGENTS.md and INDEX.md.

## Validation

- Harness check `RESULT: clean (exit 0)` after the change.
- Replay: a fresh desktop session (same task as replay-113) reads the step 1, 3, 5 and 6
  files before any search, opens its answer with the RESULT line, and searches through
  the Code Mode worker per `search-worker/terminal-panel.md`.

## Risks

- About 30 more always-loaded tokens in AGENTS.md. Accepted against the skipped rules.
- Wording may still lose to the host's "act when you have enough information" default.
  Mitigation: the receipt makes a skip visible; the hook is the next step.

## Decision and Result

Replay, 2026-11-29: fresh Claude desktop session `replay-114` (Opus 5.5, medium effort,
auto mode, transcript `6e8bff35-2c95-4904-a2bf-6a4655700cd3`), the replay-113 task
unchanged. Cost: 23 model calls, final context 103.4k tokens. Observed: it read
INDEX.md, both step 1 constraints, ran `--quick`, read PERSONA.md, layers/README.md,
claude-instructions/README.md and every file it loads, project-constraints/ and the
hooks, and listed plans/active and tickets/active: every step ran (replay-113 ran only
INDEX). One Grep on `harness_check.py` ran between step 4 and step 5. Its answer gave
`RESULT: clean (exit 0)` in the first paragraph, as the third sentence, not the opening
line. The answer was correct, cited `path:line`, and changed no file.

Decision: keep; STATUS completed. Limits: the receipt sits in the first paragraph
rather than on the first line, and one search ran before the retrieval ended. Revise
only if a later replay skips steps again; the `SessionStart` hook stays the fallback.
