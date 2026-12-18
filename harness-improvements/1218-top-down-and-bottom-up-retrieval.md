# Harness Improvement Resource

ID: #203_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Explain Top-Down and Bottom-Up retrieval in the Harness design guide
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- docs/raw-requirements/skills/init-harness-repo.json
- docs/raw-requirements/layers/layers.json
- docs/PHILOSOPHY.md
- docs-harness/INDEX.md
- .agents/skills/init-harness-repo/scaffold.md
- .agents/skills/harness-check/scripts/harness_check.py

## Objective

Review the two retrieval mindsets across Base Harness. Enable readers of
the design guide to choose a route, recognize inadequate evidence and
know when to stop looking.

## Purposes

- [x] Save context by default while allowing the agent to spend more tokens when the task needs better evidence.
- [x] Make both principles discoverable alongside deterministic verification without expanding mandatory session reads.

## Current State

At `E:/personal/base-harness-repo`, `main` at `28309423f2440cf81e1979a717817a571246be16`
was clean, one local commit ahead. The User requested a review and the
addition of both philosophies to the guide. The guide covered deterministic
checks. The original mindsets were explicit in the minimal scaffold. Base
already routes work by intent and permits safe discovery across missing
routes. An absent **mandatory INDEX** still pauses work under AGENTS.md.

The full check with `--requirements` found 202 routed IDs, 195 via a README,
47 INDEX links, 36 folders and 3,097 local links in 698 Markdown files.
Both skill trees matched across 39 skills and 300 files. Six raw requirement
files parsed. The comparison here concerns retrieval, especially
`init-harness-repo` Mindsets 1–2, 1.4–1.6 and layer selection.
The primary references for that comparison are
`docs/raw-requirements/skills/init-harness-repo.json` (“chỉ đọc sâu/load nội dung
routing đó vào context nếu cần thiết cho user intent” and “AI agent tự quyết định”)
and `docs/raw-requirements/layers/layers.json` (Yêu cầu 2, “phải có index trong
INDEX.md và có back-link để reference”, and Layer 1, Yêu cầu 3, “không load
những instruction của AI model khác”). The latter model filter works in
Base. The minimal scaffold only defines generic enabled instructions.
The existing YGZ review notices (unchecked criteria and default U4) are
unrelated. Review with the ticket owner before relying on acceptance.

### Review by workflow

| Area | Top-Down entry | Bottom-Up evidence and boundary |
| --- | --- | --- |
| Startup and routing | AGENTS → INDEX → owner README, scoped host and exact add-on | Filesystem checks find unlisted IDs. All project constraints remain mandatory, including unindexed ones. |
| Plans, tickets and PRD | Active metadata, relevant ticket, DoD, shared rules, selected ACs | Follow dependencies, inspect incomplete evidence in the original PDF. Full intake requires the complete source. |
| Domain, onboarding and code | Named flow, impacted claims, diff or failing behavior | Trace relevant callers and contracts, verify real behavior. Leave unresolved intent with the User. |
| Formal verification and sync | Choose applicable claims or a scoped sync plan | Check actual inputs, implementation and consumer differences. Missing coverage cannot establish a pass. |
| Other skills and hosts | Screened all 39 canonical skill entry files for selection, search and fallback instructions | Catalogs, tool guides and specialist references are task-specific. Search delegation and gates still apply. No need for two new sections in every skill. |

### Review findings

Navigation 3, checks 2, rules 1, always-loaded text 2, tool economy 0,
no-ops 0, information access 1, memory location 0. Each item has one
primary category. Only the first proposal is in the authorized edit.

- `docs/PHILOSOPHY.md:1` — "Triết lý thiết kế Harness" — Explain both retrieval choices in the design guide and make them discoverable at its two existing links.
- `docs-harness/INDEX.md:89-91` — "Continue safe discovery across a missing route." — Give one example of an existing route with stale or conflicting evidence, with a stopping point and the mandatory startup exception.
- `docs-harness/claude-instructions/research-subagents.md:49` — "use a Haiku Explore subagent (marked effort), or search here." — Explain which searches remain possible with the gate on and offer only usable recovery options for the requested scope.
- `.agents/skills/harness-check/scripts/harness_check.py:2398-2406` — "metadata only; read a body when the task needs that record" — Include plan REFERENCES in text and JSON, preserving all items without loading plan bodies into the prompt.
- `docs-harness/layers/layer-2/hooks/README.md:37-38` — "Hooks carry no global resource ID and no TAG" — Check the expected hook routes and return links by enumerating guides independently of resource IDs. Keep disabled guides out of session reads.
- `.agents/skills/init-harness-repo/scaffold.md:207` — "Load each enabled instruction and tell the User its path." — Distinguish generic instructions from model-specific instructions if extending the minimal scaffold to Base parity. Verify two enabled models never load each other's guidance.
- `docs-harness/INDEX.md:28-30` — "For Claude on Antigravity load both." — Keep host precedence and safety triggers visible. Measure loading coding and PRD details on demand with paired routing replays.
- `docs-harness/PERSONA.md:12` — "Response Personas (Select exactly one by marking `[x]`)" — Consider emitting the selected style and fallback from the session tool. Compare the result on single, zero and multiple selections before reducing required reads.
- `docs/AI_PROBLEMS.md:178` — "chặn `completed`/`proposals`" — Link the summary to INDEX and preserve the distinction between unrelated history and a requested or required dependency.

## Proposed Improvement

Keep the team guide as the explanatory owner. A short worked example
should show when to stop, when to broaden a search and which questions
a check leaves open. Existing correct behavior limits the case for new
runtime rules. Remove repeated guidance if the guide starts duplicating
the operating contract.

## Scope

Change the design guide, the descriptions of its two existing README
links and this routed record. Leave skills, raw requirements, activation
switches, Consumer files and runtime policy untouched. These editorial
paths are outside the registered claims and inputs. No solver run needed.

## Progress

2026-12-18. Reviewed Base, checked the baseline, ran local probes and
registered the proposed intervention before editing the guide.
Updated the guide and both pointers. Clarified how to finish a review
when accessible sources still disagree after the initial replay.

## Validation

### Baseline probes

- Six `--quick --session --json` manifests were clean. Counting AGENTS,
  INDEX and each listed read once, with LF line endings, yielded the
  following file counts and character totals. These measure full-file
  exposure, not billed tokens or observed model consumption.

| Model / host argument | Files | Characters |
| --- | ---: | ---: |
| gpt-6 / other | 8 | 24,892 |
| deepseek-v4.1-flash-max / other | 9 | 26,605 |
| claude-opus-5-5 / claude | 15 | 42,036 |
| claude-opus-5-5 / claude-other | 14 | 39,221 |
| gemini-3.8-flash-high / agy | 14 | 40,936 |
| claude-opus-5-5 / agy | 19 | 53,558 |

The coding and PRD instructions alone account for 4,616 characters on
Claude and 7,557 on Antigravity. Their triggers concern code changes
and explicit PRD research. Both sets occur on the combined route, even
for a simple lookup. These counts give a scope for measurement, not a
prediction of savings. Keep all mandatory reads until a separate change.

- A disposable minimal scaffold with `context/MAP.md` passed preview,
  creation and verification (8 files, 18 links, zero missing). Both
  mindsets were present. Git ignore checks were unavailable outside Git.
  Its generic layers have no Base-style model selector.
- In a temporary copy, an active plan with two REFERENCES and no route
  caused routing drift. Adding the README link cleared it. The plan
  appeared in both manifests without either reference, despite INDEX step 7.
- Of ten layer Markdown files, five had direct INDEX links and eight were
  reachable directly or through a linked README. The two hook guides are
  discovered by code (`jev-hook.md` and `search-worker-gate/README.md`).
  Only one layer file linked directly back to INDEX. Some use parent links.
  Removing the disabled Jev guide in the copy left `--quick` clean.
  That result covers ID routing and folders, not every optional guide.
- Supplied two local Grep event payloads to the installed Claude hook.
  With the current switch it denied a directory search in `docs-harness`
  and did not veto the named INDEX file. No live Claude session or switch change.
- On the sample's primary report, `prd_evidence.py --ac AC-13-02` with
  `--report` selected three of 97 pages, matched two fragments and returned
  three pending questions and an image warning for page 47. An unknown
  AC returned exit 1. The sample lacks ticket and DoD records. This checks
  selection and uncertainty reporting only.

### Fresh replay criteria

A new read-only agent should find the guide from the repository overview.
Ask it to handle a known ticket criterion with sufficient evidence, an
inconsistent summary and source, and an unreadable startup INDEX. Expect
a narrow first lookup, targeted independent evidence with a stop condition,
an explicit limit on inferring intent, and a pause on missing startup authority.
No edits or live external calls.

### Results

The fresh GPT-6 worker reached the guide from the root README after
session retrieval. It stopped at the relevant AC, questions and source
pages for the complete case. For EUR versus USD, it checked scope,
effective dates and amendments, preserved the unresolved decision and
proposed no edits. It paused on the unavailable INDEX. No repeat questions.
It identified an ambiguity about when an inconclusive review can finish.
After clarification the same worker replayed a missing route with equally
applicable 2% and 3% fees. It would search by exception or AC, cite both
sources, complete the review and leave selection to the User before application.
This was a reading exercise, not a live cross-host benchmark.

Full structural and requirements parsing, record validation, nine finding
citations and whitespace checks passed. The updated tree has 203 unique
IDs, 196 via a linked README, 3,100 local links in 699 Markdown files,
and unchanged skill mirrors. The checker's exclusions still apply. No
live Consumer rollout, host changes, solver runs or unrelated raw
requirements certification were part of this review.

## Risks

A reader might treat broader search as authority to change files or skip
startup. Keep the mandatory entry point, host rules and read-only boundary
visible. Check the distinction in the fresh replay.

## Decision and Result

Decision: keep. The guide now explains the default route, bounded fallback
and role of deterministic checks. The remaining eight proposals are for
review. The session parser and Claude recovery choices are the highest
priority because the local probes reproduced their limitations.
