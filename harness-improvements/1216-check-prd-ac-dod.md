# Harness Improvement Resource

ID: #195_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check PRD report criteria and questions against ticket DoD
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/prd-research/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/tickets/README.md
- docs-harness/templates/ticket-DoD.md
- harness-improvements/1216-ticket-lifecycle-and-dod.md

## Objective

Report mismatched acceptance criteria, questions and DoD items in a
read-only check of a ticket's PRD or FRD research.

## Purposes

- [x] Locate inconsistent IDs, links and question states before handoff.
- [x] Keep one open User item per pending question, including shared questions.
- [x] Preserve BA wording and leave business decisions to the reviewer.

## Current State

On 2026-12-16, main at `39794fe` in E:/personal/base-harness-repo was
clean and 25 commits ahead. The User selected #195 from the deterministic
checks roadmap. A pre-edit report showed all six registered checks CURRENT
with recorded PASS. None covers PRD correspondence.

The sample FRD has 158 AC groups, 12 pending questions and 319 forward
links. Its folder intentionally lacks a ticket and DoD. On a disposable
ticket, `--ticket` returned 0 both before and after changing AC-02 to
AC-09 in HTML and Q-01 to Q-99 in the DoD. Manifest and link checks
alone did not compare the IDs.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/prd-research/SKILL.md:85` — "question a stable ID and pending/answered status. Related ACs may share a" — Compare both report inventories and their forward links.
- `docs-harness/tickets/README.md:99` — "carries its question and AC IDs and links the report entry; the reports keep" — Match each pending question to its ticket item by report and ID.

## Proposed Improvement

Use the existing Harness checker, ticket paths, manifest and DoD parser.
Compare report pairs by slug and entries by ID. Keep source review and
render checks in prd-research. Retire the comparison if both views and
the DoD projection come from one verified source.

## Scope

The checker, prd-research, both skill trees, root README, ticket guide
and improvement index. Preserve the sample, existing tickets, BA sources,
Registry evidence and session startup.

## Progress

2026-12-16. Retrieved the roadmap and reproduced the missed mismatches.
Added `--prd` to the existing checker. The ticket and full checks reuse
the manifest and parsed DoD for each ticket. Documented the shared
layout and linked it from the research and status skills. Kept the
session check and ticket resolution policy unchanged.

## Validation

**Sample.** Both skill copies returned 0 for
`--prd docs-harness/tickets/active/01-sample-ticket`. The 158 quoted
AC groups, 12 questions and 319 links matched. Q-01 links from all 158
ACs even though its Markdown summary shows only four examples. The
checker reported that it skipped the DoD comparison. No ticket was
created. Quoted IDs and script text in a separate fixture added no ACs.

**Before and after.** The two edits that previously passed now produce
exit 1. AC-02 is absent from HTML and AC-09 from Markdown. U1 names
Q-99 instead of Q-01. Q-01 has no matching open item. Both `--prd` and
`--ticket` gave these four findings. The full scan of the disposable
workspace also reported the PRD drift.

**Additional checks.** Confirmed drift for missing files and manifest
entries, duplicate IDs, changed BA text, wrong anchors, differing links,
question states, inline text and answers, a duplicate open question,
an answered question left open and an incomplete AC list. Corrected
the inline diagnostic so a changed label preserves the link count.
Repeated the Markdown and HTML cases. Two documents sharing Q-01 passed
only when their open items linked the respective reports. Superseded
pairs were excluded. A single superseded view was flagged.

**Lifecycle.** Two ACs sharing one pending question passed handoff with
one required item. Proposed resolution failed until the answer was
recorded in both reports and the item closed. A batch child with an
optional item and default passed proposed resolution. An unrelated
required item still blocked it. The completed pilot without PRD reports
retained its previous informational review notes.

**Fresh replay.** A new read-only worker found the updated instructions,
ran the checker on the sample and two disposable tickets, and identified
the four mismatches by ID. It distinguished a consistent open question
from permission to resolve the ticket. No repeated questions, mistakes
or edits. Both checker copies gave identical results on replay and
fixture hashes stayed unchanged.

**Repository.** Findings, record status, routes, IDs, links, mirrors and
diff checks passed. The full Registry comparison reported zero changes.
All six entries retained CURRENT with recorded PASS. No solver rerun
was needed.

## Risks

The same omission can occur in both reports. Verify the AC inventory
against the original BA material separately.

## Decision and Result

Decision: keep. The checker identifies differences in the documented
report layout without executing HTML, changing answers or resolving
tickets. This rehearsal did not reread the PDF, render HTML, verify
business interpretation or evaluate reports from a live consumer.
