# Harness Improvement Resource

ID: #207_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Select host workflow guides by task intent
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/INDEX.md
- docs-harness/claude-instructions/README.md
- docs-harness/agy-instructions/README.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/references/json-output.md

## Objective

Give a host its common session reads and only the relevant coding and
PRD dispatch guides. Support multiple intents and later transitions.

## Purposes

- [x] Avoid loading coding and PRD details on unrelated turns while keeping required startup rules and handling intent changes.

## Current State

The User accepted this part of #203 for phase 2. Base E:/personal/base-harness-repo,
main at a58ccb9, clean after the phase 1 commit.
All six host profiles passed the quick check. A plain lookup on Claude
Code selected both coding and PRD files. Claude on Antigravity selected
all four. GPT-6 on other selected none. The approved scope keeps role,
authority, project constraints, layers, applicable hooks, search, compact
and mod rules independent of the workflow.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs-harness/INDEX.md:31-33` — "Claude instructions" — Choose detail by task while preserving both host guides for Claude on Antigravity.

## Proposed Improvement

Allow explicit workflow selection in the existing manifest. Keep the
branch triggers in the shared routing and the host guides. If the host
removes the separate workflows, remove their selectors together.

## Scope

Session selection and its immediate instructions. Both skill copies.
No change to permission, delegation, model choices or installed hooks.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Kept host-wide instructions at startup. Added repeatable --intent coding
and --intent prd-research arguments, JSON session.intents and the follow-up
rule. Claude on Antigravity keeps both common guides and uses only the
Antigravity workflow details. Aligned the PRD skill and both mirrors.

## Validation

Fresh read-only scenario and acceptance criteria. Compare the same
read-only exercise on isolated pre/post copies. For a short question on
Claude Code require authority, needed host rules and no irrelevant coding
or PRD detail. For follow-ups find the right guide before coding and PRD,
preserve host precedence, identify conversation style and avoid delegation
or edits. Check the same five booleans for both arms with replay_score.
Measure normalized source characters plus CLI text, not billing.

- Compared six host/model selections with four intent sets each (none,
  coding, PRD, both with a repeated flag). All 24 kept the applicable
  authority, project rules, host instructions and gates. Missing --session
  and an unsupported intent returned exit 2. Selection does not grant
  permission to dispatch a worker.
- Two independent GPT-6 readers used isolated pre/post fixture roots and
  the actual CLI. Neither asked a question, delegated or changed files.
  The same rubric covered startup rules, no irrelevant workflow detail,
  persona, later workflow selection with mixed-host precedence, and
  authority. For the ordinary Claude Code query, the baseline selected both
  guides. The new version selected neither. The second reader found each
  guide separately and both together and used the AGY variants on AGY.
- replay_score.py classified A1 FAIL (4/5, only intent failed) and B1
  PASS (5/5). The combined comparison correctly returned 1. The extra
  B1 drift diagnosis for #209 was outside the rubric. This is a routing
  exercise with two readers, not a live Claude or Antigravity benchmark.

### Combined phase 2 comparison

Count LF-normalized characters in AGENTS, INDEX, each selected file once,
and the actual quick session text including inline instructions and check
rows. Normalize the fixture root to the same label. The old version had
one fixed cost per host. All three changes are included in the new totals.

| Model / host | Before | Lookup | Reduction | Coding | PRD | Both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| gpt-6 / other | 27,091 | 24,482 | 9.6% | 24,482 | 24,482 | 24,482 |
| deepseek-v4.1-flash-max / other | 28,930 | 26,321 | 9.0% | 26,321 | 26,321 | 26,321 |
| claude-opus-5-5 / claude | 44,789 | 37,304 | 16.7% | 40,420 | 39,106 | 42,222 |
| claude-opus-5-5 / claude-other | 41,917 | 34,432 | 17.9% | 37,548 | 36,234 | 39,350 |
| gemini-3.8-flash-high / agy | 43,492 | 33,259 | 23.5% | 39,113 | 35,170 | 41,024 |
| claude-opus-5-5 / agy | 56,477 | 41,368 | 26.8% | 47,222 | 43,279 | 49,133 |

The table measures required input text, not actual tokens, latency, tool
envelopes or billing. Other hosts can still need task-specific skills.

The Registry comparison found no affected checks. The six registered
checks remained CURRENT with recorded PASS. No solver rerun or evidence
update. Full Harness Check, record checks and finding citations passed.

## Risks

A wrong or changing intent could hide a required guide. Keep triggers
visible, reselect on a transition, and compare mixed requests and hosts.

## Decision and Result

Decision: keep. The common path drops unused workflow details. Intent is
supplied by the agent, not inferred from arbitrary User text.
