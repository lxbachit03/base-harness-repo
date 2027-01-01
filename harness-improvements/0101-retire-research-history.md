# Harness Improvement Resource

ID: #262_IMPROVE_HARNESS_0101
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Keep RnD results with each study
CREATED: 2027-01-01
STATUS: completed
REFERENCES:
- .agents/skills/rnd/SKILL.md
- docs-harness/INDEX.md

## Objective

Route saved studies to R&D across hosts and models after the User removed the history folder.

## Purposes

- [x] Let the next study run without reading or recreating the deleted folder.

## Current State

Base Harness root D:/repos/harness-repos/base-harness-repo, main 8d564b5.
Only nine User-requested history deletions pending. Quick routing passed despite the
missing plain-text target. The User authorized guidance edits and a local commit.
Navigation 1, rules 1. Checks, always-loaded text, tool economy, no-ops and memory location 0.
Two source lines verified with --findings before edits.

- `docs-harness/INDEX.md:42` — "follow `research-history/README.md` in the Base Harness checkout for results and attribution." — Route to the study.
- `.agents/skills/rnd/SKILL.md:27` — "The coordinator follows `research-history/README.md` in the Base Harness checkout: it says" — Use one output directory.

## Proposed Improvement

Use the existing study layout and put attribution in the report. Check live references
with git grep. The previous model split depended on the deleted guide.

## Scope

Both rnd copies, their evals, INDEX, RESEARCHER and the root README.
Remove five broken links in CHANGELOG and three reports. Preserve all measurements and verdicts.

## Progress

2027-01-01. Confirmed broken routes and identical skill sources.

## Validation

The acceptance case required the same report and notes for direct and
BaleSBH runs, handle an existing report and chat-only output, and retain attribution
and automatic token measurement. No installs or external research.

The fresh worker read the updated instructions and identified Graphify project
evaluation.md and its matching notes for both routes. It retained the update/new
choice, inline-only response, per-run model details and repeated token benchmark.
No wrong path or repeated prompt observed. This simulated routing only, without
live Claude or BaleSBH execution. Both skill trees matched. The first full check
found five dead links. After removal all 6,304 local links checked resolved.

## Risks

Check both hosts for stale write permissions. Revisit the rnd output rule if storage changes.

## Decision and Result

Decision: keep. One study directory now holds the report, attribution and notes.
