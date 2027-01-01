# Harness Improvement Resource

ID: #261_IMPROVE_HARNESS_1231
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Compact PRD reports with verified PDF evidence
CREATED: 2026-12-31
STATUS: completed
REFERENCES:
- .agents/skills/prd-research/SKILL.md
- docs-harness/tickets/README.md
- harness-improvements/1217-trace-pdf-evidence-by-ac.md

## Objective

Use local MarkItDown search and deliver a compact, source-checked pair on the same multi-currency PDF.

## Purposes

- [x] Reduce Markdown reading cost while keeping the evidence, ownership rationale and linked questions usable.

## Current State

Base D:/repos/harness-repos/base-harness-repo main cae65fe. Existing uncommitted MarkItDown R&D and history preserved. Historical measurement links now point to the saved baseline. User requested a skill update and retest. The original Markdown costs 85,957 LF o200k_base tokens. A later comparison costs 56,436 and retains 205 checked fragments. The skill allows search but lacks a compact writing pattern. No registered formal claim changes.

## Proposed Improvement

Use the existing page checks and compact shared explanations. Search only targeted passages. Keep exceptions and links local to each AC. Revert if a reader loses required evidence or local context.

## Scope

Both prd-research copies and their PDF guide, the sample pair, baseline and manifest. Existing isolated Python environment, local PDF and browser only. No host configuration or product changes.

## Progress

2026-12-31. Baseline recorded before edits. Preserve the comparison as a second control.

## Validation

Fresh replay on the sample. Require targeted local search, visual check of a struck condition, compact AC with exact quote and pending link, and fallback without MarkItDown. Check full outputs for stable IDs, quotations, pages, questions, filters, source hash and normalized file tokens. No claim about model billing.

### Same-document rerun on 2026-12-31

The [manifest](../docs-harness/tickets/active/01-sample-ticket/docs/README.md) lists all three pairs. The baseline matches HEAD after newline normalization. The rerun starts from the previous comparison and reuses its editorial work. This measures delivered files, not generation costs or blind recovery of ACs. No installation, account or remote conversion was needed.

| Markdown | LF tokens | Median AC block | Groups | Quotes | AC-linked pages | Q links | Pending |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 85957 | 460.5 | 158 | 205 | 87 | 319 | 12 |
| Earlier MarkItDown comparison | 56436 | 239 | 158 | 205 | 93 | 336 | 16 |
| Current | 56468 | 240 | 158 | 205 | 93 | 336 | 16 |

- For each file read UTF-8 with universal newlines and count tiktoken 0.14.0 o200k_base encode_ordinary. For each AC count from the start of the level-four heading through the closing quote fence. The full-file delta is 29,489 fewer than baseline and 32 more than the earlier comparison. Prompts now explain question IDs in place.
- MarkItDown 0.1.10 -o produced the same c5976484 digest prefix as before. Ran the existing compare_frd.py against the baseline, local conversion and same 6830f91d PDF. All 31 stories matched, but only 135/158 groups matched conversion directly. Used PDF order. Checked all 97 page texts programmatically. Inspected renders of all flagged pages, including the four pages with strikes, the p47 graphic and the five cases on p92. No independent business review of all 97 pages or linked external documents.
- prd_evidence.py --pages all and --report passed. All 205 fragments matched. The current pair preserves each original AC ID, normalized quotation, proposed layer set, previous page and question links. Short question prompts on all 158 ACs agree between formats. Local anchors and paths resolved. The sample lacks ticket.md and DoD. Per ticket guidance the DoD comparison was skipped. No product source or owner approval.
- Chromium via Playwright showed 158 ACs initially. FE 130, Backend 152 and Internal Service 59 matched the expected ID sets. AC-04-01 isolated one result. Reset restored all 158. Inspected its rendered card and visual revision note.
- Fresh session initially mistyped the interpreter path and exercised manual fallback. It detected the strike but inserted annotations inside the quotation. Clarified the boundary between commentary and source text and requested a corrected replay.

- On retry the worker used MarkItDown for section 7.4.4, the page reader and a 200 DPI render. The full page 16 fence matched the page reader. The worker separated the struck span and linked Q-13. Its isolated example included extra words inside the link label. Clarified ID-only labels and verified the actual pair with the checker. This replay targeted a single passage, not full independent authorship.
- Mirror and local link checks, browser checks, --prd, --record and full --no-save passed. The actual Markdown and HTML preserve 336 ID-only question links.

## Risks

A short report can hide revisions. Check visually and keep wording even when struck.

## Decision and Result

Decision: keep. The compact rerun preserves traceability with 34.3% fewer text tokens than the original. It costs 0.06% more than the previous comparison. No additional reduction relative to that comparison is claimed.
