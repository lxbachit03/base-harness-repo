# Harness Improvement Resource

ID: #204_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Include active plan references in session retrieval
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/INDEX.md
- docs-harness/templates/plan.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/references/json-output.md

## Objective

Return the active plan's header REFERENCES in both text and JSON from
harness-check --session, in document order.

## Purposes

- [x] Identify relevant dependencies at startup without loading plan bodies into context.

## Current State

The User accepted this part of #203 for phase 1. Base E:/personal/base-harness-repo,
main at 7b8fbe1, clean after the #203 commit.
INDEX step 7 calls for references. The pre-edit CLI produced no references
for either populated plan in a disposable checkout, despite a clean
quick check. It showed all three plans, including one empty list.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `.agents/skills/harness-check/scripts/harness_check.py:2407-2415` — "metadata only; read a body when the task needs that record" — Include header references in the two session formats.

## Proposed Improvement

Reuse the checker's handling of header references and make the JSON v1
addition explicit. No active plan in Base can demonstrate this gap by
itself. Retire special handling if the session consumes a shared metadata
representation containing the same list.

## Scope

Harness Check and its JSON reference in both skill trees. Leave ticket
identity, session routing, plans and Domain validation policy unchanged.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Shared header and reference parsing with Domain and exposed the ordered
list in both CLI formats. Updated the JSON v1 guide and both skill trees.

## Validation

Fresh read-only scenario and acceptance criteria. Use the real
CLI on a disposable checkout with active plans. Report a named plan's
references in order from both outputs, distinguish an empty list, and
show that the body stays out. Leave the checkout untouched.

- The real CLI returned four Shipping references in order (path, Unicode
  path with spaces, ID, Markdown link), two Pricing references (inline
  and bullet) and an explicit empty list. The body-only marker was absent.
  Both mirrors matched. Removing the additive references field reproduced
  the prior session JSON. With no active plans the output was unchanged.
- A fresh read-only worker ran both formats without opening the plans and
  reported the same ordered lists and the limit on target verification.
  An additional probe found a blank line after REFERENCES hid the list.
  Normalized blank lines in plan metadata only. The same worker repeated
  both commands on the loose list and recovered all six items. Both
  replays left their fixtures unchanged and needed no User questions.
- All 1,206 bullet values across 199 existing plan and improvement headers
  matched in order. Before/after Domain CLI results were identical for
  a changed source (one impacted domain, exit 0) and TBD (exit 1).
- The Registry comparison showed no impacted checks. All six stayed
  CURRENT with recorded PASS. No solver rerun or evidence update.
  Full Harness Check, record validation and finding citations passed.

## Risks

Body references could leak into startup or change Domain checks. Use
only the metadata header, check text and JSON, and compare Domain results.

## Decision and Result

Decision: keep. The additive JSON v1 field and text list expose
recorded dependencies without claiming that the targets are valid.
