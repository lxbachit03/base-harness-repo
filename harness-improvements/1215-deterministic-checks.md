# Harness Improvement Resource

ID: #190_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Prefer deterministic checks across AI providers
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- README.md
- docs/PHILOSOPHY.md
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py

## Objective

Publish the User's design philosophy and show how to apply it when
choosing a check for a recurring Harness mistake.

## Purposes

- [x] Get consistent verdicts for the same inputs across agents.
- [x] Save tokens by returning the result and relevant evidence.
- [x] Keep checks usable when the User switches AI providers.

## Current State

Clean main at `20b8b2b` in E:/personal/base-harness-repo, 19 commits
ahead. The root README described verification tools. The improvement
skill already preferred scripts for mechanical errors. Neither explained
how to keep the check portable or its output small.

Saved the pre-edit Registry report. The five worker-authority checks
and harness-permissions.z3 were CURRENT with recorded PASS verdicts.
The proposed documentation is outside their inputs and claims.

Navigation 0, checks 0, rules 1, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/improve-harness/SKILL.md:32` — "- **Checks**: a mistake a script could have caught. Look at existing scripts such as" — Explain how to choose a portable check and report its verdict concisely.

## Proposed Improvement

Use the existing folder comparison as a worked example. Clarify the
choice in improve-harness so a reader can separate a discrepancy from
the decision about how to resolve it. The checker already exists. Keep
the example only while its command reports the stated evidence.

## Scope

Root README, the team guide and its index, both copies of improve-harness,
this record and its index.
Keep session startup, permissions, tools and Registry setup unchanged.

## Progress

2026-12-15. Added the User's wording and the folder example to the root
[README](../README.md). Clarified the existing script preference in
[improve-harness](../.agents/skills/improve-harness/SKILL.md) and its
Claude copy. No new command or session-start text was needed.

2026-12-16. After commit `fc6879a`, the User requested a dedicated
PHILOSOPHY.md. The only local change was the empty `docs/PHILOSOPHY.md`.
Moved the quotation and example into the [guide](../docs/PHILOSOPHY.md)
and linked it from the root and team READMEs. The skill stayed unchanged.

## Validation

**Folder comparison.** In a disposable copy, `harness_check.py --quick`
matched all 36 folders. Renaming `templates/{service-name}/schemas` to
`draft-schemas` produced exit 1 with both the missing and unexpected
paths. A second run returned identical output. Restoring the name
restored the original clean report and exit 0.

**Fresh replay.** A read-only Codex worker retrieved the revised skill
for a different problem. It chose the same `--next-id` command for
Claude and Codex. The command found 190 unique IDs and proposed #191.
The worker explained that the command reserves nothing and left title
quality to the team pending agreed criteria. It created no record.
No repeated questions or errors were observed.

**Guide navigation.** A second fresh reader followed the root README
to the guide, ran the documented command and saw 36 matching folders.
It distinguished the hypothetical mismatch from the observed result
and recommended checking intent before editing. No repeated questions
or errors. The quotation matches the original in `fc6879a` exactly.

**Repository.** Finding, record, routing, ID, link, folder and skill
mirror checks passed. The Registry comparison found zero changed checks.
All six retained CURRENT and recorded PASS. No solver rerun was needed.

## Risks

Readers could infer that a check can decide unspecified intent.
Illustrate which choice still needs human judgment. Treat token savings
and portability as goals until measured.

## Decision and Result

Decision: keep the dedicated guide and the skill guidance.
The example reproduced the discrepancy. The worker
applied the principle to another command and identified its limits.
These replays did not measure token savings or behavior on other providers.
