# Harness Improvement Resource

ID: #206_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Define when INDEX routing needs Bottom-Up evidence
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/INDEX.md
- AGENTS.md
- docs/PHILOSOPHY.md
- docs/raw-requirements/skills/init-harness-repo.json

## Objective

Give the installed INDEX both retrieval modes, the conditions for broadening
a lookup, and a stopping rule for sufficient or unresolved evidence.

## Purposes

- [x] Keep routine context narrow and let an agent spend more tokens on relevant evidence when a route falls short.

## Current State

The User accepted this part of #203 for phase 1. Base E:/personal/base-harness-repo,
main at 7b8fbe1, only #204 and #205 edits pending.
The routing paragraph covered safe discovery across a missing route.
A working link alone need not supply a reliable answer. The #203 design
guide and minimal scaffold already describe the two retrieval choices,
but the team guide is not a mandatory or shared Consumer dependency.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs-harness/INDEX.md:89` — "Choose by intent." — Explain when direct source evidence is needed even with a working route.

## Proposed Improvement

Put both choices at the existing shared routing decision. Include the
five evidence gaps from #203 and a concrete case. Keep the mandatory
startup route distinct. Revisit if another owner replaces INDEX routing.

## Scope

Only the Routing section and the improvement record with its entry.
Preserve session selection, read-only limits and host rules. No changes
to Consumer checkouts or to raw requirements.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Updated only INDEX Routing to select evidence, bound the search and
report uncertainty. Kept the original startup and classification routes.

## Validation

Fresh read-only scenario and acceptance criteria. Explain the
choice for a complete route, a missing route, stale or conflicting data,
partial coverage and an unverified assertion. Stop a read-only review
with unresolved facts identified. Distinguish a missing startup INDEX.

- Compared the CLI read steps against a pre-change copy for GPT-6 and
  DeepSeek on other, Claude on Claude Code, claude-other and Antigravity,
  and Gemini on Antigravity. All six were identical, including add-on
  and gate decisions. These are manifest comparisons, not live host runs.
- The fresh read-only worker stopped on sufficient evidence and chose
  targeted searches for missing, stale, incomplete and unverified inputs.
  For contradictory fees it checked original units and revisions, left
  the policy open and could report the unresolved evidence without editing.
  It distinguished an unreadable startup INDEX and would stop the task.
  No User questions or edits were needed for the scenarios.
- The Registry comparison showed no impacted checks. All six stayed
  CURRENT with recorded PASS. No solver rerun or evidence update.
  Full Harness Check, record validation and finding citations passed.

## Risks

Broad discovery could become a blanket scan or an authority bypass.
Keep evidence targeted and compare host read lists before and after.

## Decision and Result

Decision: keep. Judgment about relevant evidence
remains with the agent under task authority and host restrictions.
