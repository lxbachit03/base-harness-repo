# Harness Improvement Resource

ID: #257_IMPROVE_HARNESS_1227
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Save Wayfinder history for each invocation
CREATED: 2026-12-27
STATUS: completed
REFERENCES:
- .agents/skills/matt-wayfinder/SKILL.md
- .claude/skills/matt-wayfinder/SKILL.md

## Objective

Create a dated, request-specific history folder on every Wayfinder invocation.

## Purposes

- [x] Let the user find a past Wayfinder session by date and request.
- [x] Preserve the exact exchange behind each choice, including every suggestion.

## Current State

Base at D:/repos/harness-repos/base-harness-repo, main 3e1c44e, clean worktree.
The full check passed. Both invocation paths kept map state but lacked a
per-call record, especially when charting ended before a map existed.
No registered Wayfinder claim was found.

## Proposed Improvement

Start a local transcript before branching into either mode. Keep the map
and tickets authoritative for decisions and the transcript for exact wording.

## Scope

Wayfinder instructions and Claude mirror only. Preserve tracker authority.

## Progress

2026-12-27 — User requested one history folder per use.
2026-12-27 — Continued on the same revision with the four pending paths.
The first version requested a summary. The user requires verbatim history.

## Validation

A fresh agent read the revised skill and simulated three same-day requests
for "Chọn cơ sở dữ liệu". It selected 2026-12-27-chon-co-so-du-lieu
and then suffixes -2 and -3, each with history.md. It preserved earlier
entries, recorded an early stop and two resumes without available tickets,
and gave next steps without tracker writes or repeated questions.
The full Harness check, mirror comparison and git diff --check passed.
This tested instructions only. Live writes and concurrency remain untested.

A second fresh agent simulated five turns. The transcript matched the source
order and preserved double spaces, punctuation, Vietnamese, Markdown, the
multiline prompt, recommendation and both options. It recorded submitted B,
its label and free text before the separate correction to A and exact handoff.
No live UI capture was exercised. The mirror hashes matched and the full
check and git diff --check passed.

2026-12-27 — Live follow-up. The agent wrote the request and selection
prompt before waiting, then appended the actual submitted option and handoff.
The UTF-8 file matched all 528 expected bytes and an independent read matched
422 characters. In temporary storage, repeated folder creation selected -2
and -3 and left the original intact. Multiline Markdown, code, spacing and a
changed choice round-tripped after each append using sample data.
This exercised manual skill execution, without testing concurrent writers.

## Risks

Concurrent calls could overwrite notes. Reserve each folder exclusively.
Raw transcripts may contain sensitive text. Keep them local by default.

## Decision and Result

Decision: keep. Both copies require verbatim history on each invocation.
