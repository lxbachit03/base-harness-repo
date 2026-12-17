# Harness Improvement Resource

ID: #202_IMPROVE_HARNESS_1217
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Trace PDF evidence by acceptance criterion
CREATED: 2026-12-17
STATUS: completed
REFERENCES:
- [MarkItDown helps extract FRDs but cannot replace requirements analysis](../R&D/markitdown-research/reports/MarkItDown%20helps%20extract%20FRDs%20but%20cannot%20replace%20requirements%20analysis.md)
- [.agents/skills/prd-research](../.agents/skills/prd-research/SKILL.md)
- [.agents/skills/ticket-solving](../.agents/skills/ticket-solving/SKILL.md)
- [PRD report consistency](../docs-harness/tickets/README.md#prd-report-consistency)

## Objective

Separate complete PDF research from retrieval for an already scoped ticket.
Rerun both paths on the 97-page multi-currency FRD and measure token use and fidelity.

## Purposes

- [x] Keep the BA's exact wording and expose information that text conversion can hide.
- [x] Reduce repeated reading while retaining the source, relevant questions and decision context.

## Current State

`E:/personal/base-harness-repo`, `main` at `1a60d4045807100edb1a19a22aae14929f0448af`,
clean and one commit ahead. The User accepted the MarkItDown experiment and requested
changes to both skills. Local PDF processing only. The approved dependency installation
is temporary. Preserve the original PDF and both reports as controls.

The existing `--prd` check passes one pair, 158 groups, 12 pending questions and
319 links. It skips DoD comparison because this sample has no ticket or DoD.
It checks the pair, leaving page correspondence and visual review to the reader.
The research CSV line numbers apply to one snapshot only.

Navigation 0, checks 1, rules 1, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `R&D/markitdown-research/reports/MarkItDown helps extract FRDs but cannot replace requirements analysis.md:41` — "| Nhóm AC còn khớp cả dấu câu và toán tử¹ | 135/158 | 158/158 |" — Verify each quoted fragment on its declared source page.
- `R&D/markitdown-research/reports/MarkItDown helps extract FRDs but cannot replace requirements analysis.md:54` — "| Trang 16 và 21 gạch phần giới hạn hai dòng và thao tác `+More/Less` | Dòng 255–274 và 406–421 giữ chữ, mất gạch | `AC-04-01` và `AC-06-01` cũng giữ chữ, mất gạch | Xác nhận cách hiển thị với BA trước khi lập trình nút mở rộng. |" — Mark possible deletions for visual confirmation and preserve uncertainty.
- `R&D/markitdown-research/reports/MarkItDown helps extract FRDs but cannot replace requirements analysis.md:28` — "**Khi chỉ làm một ticket, đọc theo phạm vi còn tiết kiệm hơn.** Mỗi nhóm AC trong báo cáo cũ dùng 272–1.033 token, trung vị 460,5 token. Ví dụ `AC-13-02` chỉ cần 898 token cho dòng 2589–2629, gồm cả ví dụ trong hình. Đọc phần đầu và câu hỏi, dòng 1–70 cùng 5410–hết, cần 6.981 token. Thêm đúng nhóm AC cần giải quyết. Những con số này dùng LF và chưa bao gồm chi phí truy xuất." — Retrieve current ACs and their linked questions by ID.

Pre-edit registry snapshot saved locally. `worker-authority.tla`,
`worker-authority.z3`, `worker-authority.lean`, `worker-authority.rocq`,
`worker-authority.replay` and `harness-permissions.z3` all report CURRENT and
record PASS. They cover authority, outside the PDF and retrieval claims here.

## Proposed Improvement

Let `prd-research` own an on-demand page check and evidence reader. Let
`ticket-solving` use it after intake for a known scope. Compare full and scoped
reads separately. Keep a direct source review if identity, coverage or mapping
is uncertain. Remove the shortcut if it hides decisions, selects stale evidence
or does not reduce scoped reads. Retire the helper if the existing checker
provides equivalent source and retrieval checks.

## Scope

Change the two skills, their shared on-demand support, the internal PRD reader
in `harness-check` and matching Claude files, this record and its index.
Preserve checker output, session retrieval, authority, ticket lifecycle,
research outputs and the recorded experiment. No installation in a consumer,
automatic OCR, business decisions, ticket changes or publication.

## Progress

- 2026-12-17 — Committed the R&D baseline separately. Captured the clean pair
  check and Registry before intervention edits.
- 2026-12-17 — Added the [local reader](../.agents/skills/prd-research/scripts/prd_evidence.py)
  and [PDF guide](../.agents/skills/prd-research/references/pdf-evidence.md).
  The reader reuses the ticket check's current pairs and line bounds. No saved
  offset index, package at session start or network service is required.
- 2026-12-17 — Reviewed 36 flagged renders. Several highlights looked like
  tables. Requiring two rows of two or more cells kept all 11 observed grid
  pages and reduced the review list to 26. Moved the scoped command into
  Solve after measuring the cost of opening the whole guide for a small ticket.

## Validation

### Source and retrieval

Used the [original sample](../docs-harness/tickets/active/01-sample-ticket/docs/README.md)
on Windows. Reproduced the MarkItDown 0.1.10 output byte for byte in a
temporary environment using the study's wheel and tokenizer hashes. Blocked
network calls during local processing. Ran the new commands with the existing
Python environment containing pypdf 6.21.4 and pdfplumber 0.11.9.

- `--pages all` covered 97 pages. Thirteen calls in groups of eight returned
  the same page text. PDFium independently agreed on the order of all 16,518
  normalized word and number occurrences on 95 text pages. All 31 user stories
  retained their word sequences. This comparison ignores layout and punctuation.
- `--report` matched 205 fragments across 86 pages for all 158 report ACs,
  including 44 groups spanning pages. It kept case, punctuation and operators,
  ignoring whitespace and three bullet substitutions. AC links covered 87
  pages including the image on page 47. The study's 88 pages count links
  anywhere in the report. Review the ten pages outside AC links during research.
- Ran `--ac` individually for all 158 IDs. Each returned exactly its full
  Markdown AC block at the original study's line range. All 319 links reached
  the expected questions. The 12 distinct pending questions retained status,
  wording, evidence and risks. Pure reverse lists can become line references.
  Four multi-AC calls exercised shared questions and source pages.
- The map found 12 image occurrences on 11 pages, 12 candidate grids on 11
  pages, 10 reading-order differences, 34 strike candidates on four pages,
  one sparse page and two pages without text. These categories overlap.

| Pages | Observation and action |
| --- | --- |
| 16, 21 | Preserve the list instruction. Parts of the two-line limit and `+More/Less` are struck. A remaining line fragment cannot confirm the old behavior. |
| 20, 22, 51 | The 2-Phase screenshot shows 12,500 becoming 13,000. Keep Q-03 open given the read-only wording. The chart shows 88,256.65 EUR and another image shows $30,000. Keep examples separate from policy. |
| 45–47, 97 | Page 47 gives USD 1,358.70 for Profit Share alone. Check the fee term before computing total refund. Page 97 is blank. Both have empty text layers. |
| 55–57 | Review the struck Status and Active entries against the two display toggles and the old and new sections. Check each remaining use of Active in context. |
| 92 | Confirmed five rows and eight columns visually. In row four, 30 EUR / 0.8 = 37.5 USD, then × 26,000 = 975,000 VND. The balance stays in EUR. |

### Token comparison

Counted LF text with tiktoken 0.14.0 `encode_ordinary`. Added separately read
blocks. The table distinguishes initial research from later retrieval.

| Input | o200k_base | cl100k_base |
| --- | ---: | ---: |
| MarkItDown text | 30,675 | 31,331 |
| Page text and flags, one `--pages all` call | 30,651 | 31,300 |
| Same plus `--report` check output | 30,922 | 31,568 |
| Map, 13 page ranges and `--report` | 32,000 | 32,645 |
| Original complete Markdown report | 85,957 | 107,425 |
| Median output of one `--ac` call, including questions and warnings | 988.5 | 1,261.5 |
| Median with shared context and topic | 3,699 | 4,814 |
| Same plus added Solve instructions and command | 3,961 | 5,075 |
| Median manual read with all questions | 7,485.5 | 9,356.5 |
| Median manual read with precisely linked question blocks | 4,119.5 | 5,256.5 |

For each ID, use the study's AC range plus its topic heading and introductory
paragraph. The all-question control adds lines 1–70 and 5410–end. The precise
control adds lines 1–70 and 5582–end plus exactly the linked question blocks.
The new path adds those same shared lines and topic to actual CLI stdout.
For the direct command estimate, also charge the `ticket-solving` increase
(181/183 tokens) and the command with quoted repo-relative paths. Compute
the percentage for each ID before taking the median.

- On `o200k_base`, median savings were 47.0% against all questions and 3.8%
  against precise manual access. Against the latter, 85 reads saved tokens
  and 73 cost more. On `cl100k_base` the medians were 45.7% and 3.1%.
- `AC-13-02` used 1,656 tokens alone with linked questions, 4,364 with context
  and 4,626 with command and added guidance. The controls were 7,925 and
  5,513. The two-AC replay used 5,573 versus 8,676 and 6,605.
- Loading the detailed guide adds 833/831 tokens. If both skills are already
  requested, charging the guide and the 118 extra `prd-research` tokens raises
  the `o200k_base` median to 4,912. This saves 34.3% against all questions
  and costs 19.3% more than precise manual access. These estimates count the
  instruction changes relative to the same skills before the improvement.
- All 158 separate outputs totaled 159,833 `o200k_base` tokens. Batch related
  work and use a complete read when scope is broad.

These are input estimates on one document. They exclude images, common ticket
and DoD reads, tool envelopes, further investigation, reasoning and report
generation. They establish neither provider billing nor end-to-end speed.

### Failure handling and temporary rehearsal

Fourteen invalid cases returned exit 1 without scoped excerpts. These covered
source drift, missing and stale digests, a superseded pair, HTML citation
drift, misplaced and missing page references, out-of-range citations, a
changed operator in both reports, mismatched text, a missing question,
duplicate ACs, an unknown ID alongside a valid one and a question used as an
AC. Four invalid page ranges also failed. Without PDF libraries, the scoped
command returned exit 2 and marked its report-only output unchecked.

A separate temporary pair added visual notes to nine ACs and four simulated
questions. Both reports kept all 205 source fragments. The check accepted 16
pending questions, 326 links and 16 simulated DoD items. Retrieval returned
the page 20 and 51 observations with `AC-06-02` and `AC-15-01`. A wrong DoD
ID and a stale open item both failed. Closing the simulated item preserved the
answer and left 15 pending. This was a data rehearsal, with no User decisions
or new HTML UI claims. The original sample remains unchanged.

### Fresh replay

Read-only task fixed before the first run. Find `AC-04-01` and `AC-13-02`,
return those entries and their linked questions, identify the visual limits
on pages 16 and 47, state what remains undecided and preserve the missing
ticket and DoD. Use local tools and the revised workflow without edits.

Two independent Codex runs on this task, before and after moving the command,
reported using both skills and one batched lookup. Both returned the same four
pending IDs (Q-01, Q-04, Q-05, Q-11), five cited pages and four fragments.
The final run gave lines 445–500, 2589–2629 and the four question ranges,
matching the native output. Both checked the struck interaction and the
Profit Share example, followed surrounding context and kept the DoD gap open.
The second also read the PDF guide. Neither repeated a User question. Only
the first explicitly called out the remaining `to 2 lines.` fragment. Keep
the page-level qualification when interpreting that change.

The local scorer checked both replies for the six IDs, scope, visual
interpretation, pending decisions and unchanged sample. Both passed. The
rubric encoded the original criteria before the second run. These are bounded
observations on the same sample. No controlled vendor or cost comparison.

### Repository checks

The original `--prd --json` result was unchanged. The session, full Harness,
findings, record, whitespace and skill mirror checks passed. All six Registry
checks stayed CURRENT with recorded PASS and no input changes. The reader
is outside those models. Native runs above supply its evidence.

## Risks

Extraction can miss formatting or reorder a table. Keep the PDF authoritative.
Scoped retrieval can hide cross-cutting rules. Read the ticket, shared context
and DoD and widen the review on ambiguity.
Ship the matching `harness-check` reader with the two skills. If Python
libraries are missing or the pair predates the citation format, use the
manual path and report any unverified evidence.

## Decision and Result

Decision: keep. Check the complete source during research. Use verified
excerpts for known ACs. The benefit is strongest when the alternative is
reading many unrelated questions. A small, precisely located manual read
can still be cheaper. No source PDF, ticket, decision or original report changed.
