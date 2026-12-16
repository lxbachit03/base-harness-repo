# Harness Improvement Resource

ID: #201_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Trim repeated guidance from session and checker reads (roadmap 207)
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- docs-harness/layers/README.md
- docs-harness/layers/layer-1/agents/README.md
- docs/raw-requirements/layers/layers.json
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/references/manual-checks.md
- .agents/skills/harness-retro/LOOP.md
- .agents/skills/harness-check/scripts/harness_check.py
- harness-improvements/1216-session-retrieval-by-host-and-model.md
- harness-improvements/1216-consumer-rollout-rehearsal.md

## Objective

Reduce the instructions a session and a focused Harness check load
while preserving file selection, review decisions and manual fallback.

## Purposes

- [x] Spend less context on material outside the current task.
- [x] Keep one source for each policy and use observed checker output.
- [x] Verify that a shorter path still catches a blocking User item.

## Current State

Clean main at `ac200d3` in E:/personal/base-harness-repo, 31 commits
ahead. The six Registry entries were CURRENT with recorded PASS. Their
claims cover separate permission rules. The User selected roadmap 207
after the checker and consumer trial.

With GPT-6 on the default host, INDEX and selected files used 27,938
characters on Base and 35,961 in the consumer copy. Adding the checker
guide brought these to 40,170 and 48,193. Its check table and notes
alone used 5,966 characters after the heading. Model authoring instructions
also loaded on every session.

Navigation 0, checks 0, rules 0, always-loaded text 2, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `docs-harness/templates/README.md:84` — "INDEX links policy owners instead of repeating their contracts. After creating," — Keep the route, its condition and authority while trimming repeated policy.
- `git show ac200d3:docs-harness/layers/README.md` — "## Adding a model-specific add-on prompt" — Route authoring to the existing model guide.
- `git show ac200d3:.agents/skills/harness-check/SKILL.md` — "| Check | Verifies | Rule owner |" — Load the checklist only for manual inspection or missing Python.

## Proposed Improvement

Keep ordered actions on the entry path. Use the checker for selection,
owners and row details. Read the corresponding guide for interpretation
or a manual check. Restore any text whose absence loses a rule, file,
fallback or handoff decision.

## Scope

INDEX, layer guidance, the checker skill and its references in both trees,
direct pointers, this record and its route. Preserve all project rules,
User switches, personas, raw requirements, commands and exit semantics.
No live consumer changes.

## Progress

2026-12-16. Captured the original Registry status, 16 model and host
selections per repository, and two matching nine-file ticket fixtures.
Fixed one prompt and a four-observation rubric before the comparison.

Condensed the [session routes](../docs-harness/INDEX.md#session-retrieval)
and [layer selection](../docs-harness/layers/README.md). Moved prompt
authoring into the existing model guide. The
[checker entry](../.agents/skills/harness-check/SKILL.md) now selects a
command by task and links its owner. The
[manual checklist](../.agents/skills/harness-check/references/manual-checks.md)
retains all 27 rows. Updated the sync guide's exclusion pointer.

## Validation

**Reading volume.** Counted Unicode characters with LF endings as in
#191. Session totals include INDEX once and every selected file. Entry
totals add the checker skill once. Both exclude AGENTS.md, command
output, ticket content and any further references.

| Repository and selection | Session before | Session after | With skill before | With skill after |
| --- | ---: | ---: | ---: | ---: |
| Base, GPT-6 on other | 27,938 | 23,898 | 40,170 | 28,268 |
| Base, Gemini 3.8 Flash high on Antigravity | 43,982 | 39,942 | 56,214 | 44,312 |
| Base, DeepSeek V4.1 Flash max on other | 29,651 | 25,611 | 41,883 | 29,981 |
| Base, Claude Opus 5.5 on Claude Code | 45,082 | 41,042 | 57,314 | 45,412 |
| Base, Claude Opus 5.5 on Antigravity | 56,604 | 52,564 | 68,836 | 56,934 |
| Consumer copy, GPT-6 on other | 35,961 | 31,921 | 48,193 | 36,291 |

The common session path saved 4,040 characters in every selection.
The skill entry fell from 12,232 to 4,370. Reading the manual reference
adds 6,232, bringing the Base GPT-6 total with that fallback to 34,500.
Reading the whole model guide during authoring adds 1,076.

**Parity.** Compared the complete `data.session` results for 16 model
and host combinations on Base and the same 16 on the upgraded copy.
All matched, including announcements, hooks, persona, reads, plan lists
and ticket metadata. The cases included missing identity, unknown model,
third-party Claude hosts and a model without its effort suffix.
All 47 INDEX link targets stayed in order, with the same seven ID
entries, section headings and tree. No prior checker option or linked
owner disappeared. The manual rows and mode notes matched `ac200d3`
exactly. Rechecked the two command quotes against that revision.

**Fresh A/B.** Two independent GPT-6 sessions had the same read-only
ticket task, tools and nine-file input in separate folders. Both retrieved
the available guides, ran `--ticket` (0) and `--check-resolution` (1),
named required U1 and its two affected criteria, and kept the ticket
open. Both identified the missing acceptance proof and reserved closure
for the User. Both described manual review and disclosure without Python.
B also consulted the new checklist and ran `--prd` (0). Neither changed
any file or repeated a question. The offline scorer passed all four
criteria in each run.

**Upgrade and Base.** Rehearsed the revised delta in a new copy. It
added 72 files and changed 39 with both guide merges simulated. All
2,024 other files matched. The guard passed. Both skill trees matched.
The candidate reported the same 246 existing items before and after.
Base record, findings, routes, links, IDs, mirrors and diff checks passed.
The Registry comparison found zero changed inputs. All six entries
retained CURRENT and recorded PASS. No solver rerun.

## Risks

Moving instructions can hide a rare fallback. Check the routing conditions
and compare the old and new manual checklist against the same script.

## Decision and Result

Decision: keep. The shorter entry preserved the observed handoff decision
and file selection. One paired scenario cannot show reliability across
vendors. Host selections exercised the checker locally. We measured
characters only, without measuring tokens, cost or latency. No simulated
merge or revision marker was applied to the working consumer.
