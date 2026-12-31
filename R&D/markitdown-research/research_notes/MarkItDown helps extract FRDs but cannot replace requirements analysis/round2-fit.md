# MarkItDown (microsoft/markitdown) — second review of Harness fit

Read 2026-12-31 on Windows. All current findings use [MarkItDown v0.1.10][up] at `06dd724d5ea980f03a25de87a02f5d25c68addd3` and [Base Harness][base] at `cae65fe4c0d3dc96190aa5c1c9731123fdc63b09`. Earlier measurements carry their own dates.

## 1. What changed since the first review?

### Takeaway

The Harness already supports optional MarkItDown search. The current comparison is against page text with warnings. A completed requirements report contains much more work than either extraction.

### Cited Findings

- On 2026-12-31, `git -c core.quotePath=false ls-files` at the [Base root][base] counted 4,508 tracked files. These include 1,958 Markdown files, 147 Python files, [one PDF][sample], one [benchmark PPTX][slides] and no DOCX or XLSX files. Counting paths ending in `/SKILL.md` gave 130 files, 65 under [.agents][agents] and 65 under [.claude][claude]. `git ls-files -s` showed matching blob IDs for each file in both copies of `prd-research`.
- On 2026-12-17, [improvement #202][prior] added a page reader and scoped retrieval. The [current PDF guide][guide] explicitly permits MarkItDown search when available. It says to read all page text once and avoid loading both conversions. The [reader][reader] extracts text with pypdf and checks page counts, order, grids, images and possible strikes using pdfplumber and annotations.
- The [requirements workflow][prd] preserves exact acceptance criteria (ACs), including struck words. It relates them to project code and ownership, checks paired Markdown and HTML reports and tracks pending questions in the ticket. The [PDF guide][guide] adds source digest, page links, visual checks and quoted fragment checks. [Ticket solving][solve] can retrieve selected ACs and their questions later.
- The [2026-12-17 comparison][comparison] reported 135 of 158 groups matching MarkItDown after limited normalization. The [page check][prior] matched 205 source fragments across all 158 groups on the same 97-page PDF. Page 47 contained a material example and page 97 was blank. Both lacked text. The [manifest][manifest] identifies the comparison pair separately from the primary reports.
- The [2026-12-17 token table][prior] counted 30,675 `o200k_base` tokens for MarkItDown and 30,651 for `--pages all` with warnings. The same sources counted 31,331 and 31,300 with `cl100k_base`. These were LF text counts. They exclude images, tool envelopes, reasoning and report generation.

### Inferences

- **Inference.** Keep the existing optional search path. On this document the page reader already returned cited text and warnings at slightly lower text cost. Loading a second full copy would duplicate work.
- **Inference.** To judge a future change, compare equivalent tasks through verification. Require correct page references, retained qualifications, separate visual examples and unresolved questions. Count retries and visual review in both arms.

### Gaps

- The historical comparison reused the primary AC inventory. It cannot establish independent discovery of every AC. The tracked sample also cannot establish how often other projects receive Office files. Test new, independently reviewed documents before generalizing.

## 2. Which reader best answers each question?

### Takeaway

Use the page reader to locate evidence. MarkItDown adds a common search format for mixed document types. Resolve ambiguous rows and visual changes against the rendered original.

### Cited Findings

- The [PDF converter][pdf] collects nonempty text when it detects forms and [joins chunks with blank lines][parts]. Otherwise it can use whole-document pdfminer extraction. It returns Markdown without a structured page map. The [core cleanup][clean] strips trailing spaces and compresses blank lines.
- [pypdf][pypdf] supports page text and fixed-width layout. It cannot read pixels. [pdfplumber][plumber] exposes character positions, lines, table cells and bounding boxes. It shares pdfminer.six with [MarkItDown's PDF extra][packages].
- Poppler's [pdftotext][text] provides page ranges, layout and word boxes. [pdftoppm][render] renders selected pages. On 2026-12-31, PowerShell `Get-Command pdftotext,pdftoppm` found only the renderer on this shell's PATH.
- [Docling][docling] documents table structure, reading order and optical character recognition (OCR). Its [offline guide][offline] separates first-use model downloads from permission to send data to remote services. The [MarkItDown OCR plugin][ocr] uses a configured vision client and can skip OCR when none is present.

### Inferences

- **Inference.** Use pdfplumber to locate a disputed cell and pypdf or Poppler for a different reading order. An agreement between parsers with shared dependencies provides limited independent evidence. Render images, page breaks and suspected deletions even when the text agrees.
- **Inference.** If scanned documents recur, compare an approved offline OCR setup against manually verified examples. Check labels, decimal separators and signs visually. Keep unreadable fields open.

### Gaps

- These are documented capabilities and a PATH check. No alternative was installed or benchmarked in this review. PATH visibility does not establish availability inside each host.

## 3. How would conversion run across hosts?

### Takeaway

An on-demand command fits the existing source review without startup changes. The separate Model Context Protocol (MCP) package changes the data boundary and returns the whole conversion.

### Cited Findings

- On 2026-12-31, `Get-Command codex,claude,opencode,agy` found each launcher. The following routes come from the checked-in host guides.

| Host | Documented route and constraint |
| --- | --- |
| [Codex][codex] | Use the exposed shell within task authority. |
| [Claude Code][cc] | Bash or PowerShell. For requested PRD research, retain the [Claude session procedure][ccprd]. |
| [OpenCode][oc] | The host gates `bash` by tool and command permissions. |
| [Antigravity][agy] | Respect workspace and network limits on `run_command` and the [PRD subagent procedure][agyprd]. |

- The [setup guide][setup] lists Python 3.9 or later. [MarkItDown v0.1.10][packages] requires Python 3.10 through 3.14. Its PDF extra sets minimum dependency versions. The [MIT license][license] requires retaining notices in copies or substantial portions.
- The [CLI][cli] writes stdout by default. Unsupported characters may be replaced. Its output option opens the named path in UTF-8 write mode. No host registration, edits to rules, settings, hooks, `AGENTS.md` or `CLAUDE.md` appear in that path. [Session retrieval][startup] has no MarkItDown dependency or redirect of Read or Grep.
- The [dispatcher][dispatcher] distinguishes local files from URIs. Plugins are opt-in. [Upstream][up] documents remote processing options. The [MCP dependency][mcpdep] requests `markitdown[all]`. Its [tool][mcp] accepts a URI and returns the full Markdown. The [server guide][server] warns that its HTTP transports lack authentication and use process privileges.

### Inferences

- **Inference.** An unregistered local CLI adds no tool schema or instructions at startup. Use a compatible isolated environment with reviewed pins when [authorized][authority]. For Windows output, use a new private scratch path with `-o` if stdout cannot represent the text. Keep conversions out of Git and treat their contents as data.
- **Inference.** For local PDFs, restrict input to the approved file and block network access. Do not assume permission to send extracted text or images to a service. No change to the upstream package or Harness configuration is needed for optional search.
- **Inference.** MCP would add direct agent access, service-backed options would add remote analysis, and extra converters would add new input types. None resolves source verification. Review these capabilities separately if a task needs them. A PDF-only setup would forgo those integrations.

### Gaps

- This note covers source inspection and launcher discovery. It makes no claim that any host ran a conversion, loaded an MCP schema or completed OCR. Measure actual client context and permissions in the trial.

[base]: ../../../../
[agents]: ../../../../.agents/skills/
[claude]: ../../../../.claude/skills/
[sample]: ../../../../docs-harness/tickets/active/01-sample-ticket/FRD_Package%20with%20multi%20currency.pdf
[slides]: ../../../../benchmarks/visual-explainer/runs/2026-12-26-merged-skill/slides/rnd-deck.pptx
[prior]: ../../../../harness-improvements/1217-trace-pdf-evidence-by-ac.md
[guide]: ../../../../.agents/skills/prd-research/references/pdf-evidence.md
[reader]: ../../../../.agents/skills/prd-research/scripts/prd_evidence.py
[prd]: ../../../../.agents/skills/prd-research/SKILL.md
[solve]: ../../../../.agents/skills/ticket-solving/SKILL.md
[comparison]: ../../../../docs-harness/tickets/active/01-sample-ticket/docs/prd-research/frd-package-with-multi-currency-research-markitdown.md
[manifest]: ../../../../docs-harness/tickets/active/01-sample-ticket/docs/README.md
[pypdf]: https://github.com/py-pdf/pypdf/blob/6.21.4/docs/user/extract-text.md
[plumber]: https://github.com/jsvine/pdfplumber/blob/v0.11.11/README.md
[text]: https://manpages.debian.org/bookworm/poppler-utils/pdftotext.1.en.html
[render]: https://manpages.debian.org/bookworm/poppler-utils/pdftoppm.1.en.html
[docling]: https://github.com/docling-project/docling/blob/v2.80.0/README.md
[offline]: https://github.com/docling-project/docling/blob/v2.80.0/docs/usage/advanced_options.md
[codex]: ../../../../.agents/skills/utilizing-tools-codex/SKILL.md
[cc]: ../../../../.agents/skills/utilizing-tools-claude/SKILL.md
[oc]: ../../../../.agents/skills/utilizing-tools-opencode/SKILL.md
[agy]: ../../../../.agents/skills/utilizing-tools-agy/SKILL.md
[ccprd]: ../../../../docs-harness/claude-instructions/prd-research-sub-session.md
[agyprd]: ../../../../docs-harness/agy-instructions/prd-research-subagent.md
[setup]: ../../../../.agents/skills/prd-research/setup/README.md
[startup]: ../../../../docs-harness/INDEX.md
[authority]: ../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md
[up]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/README.md
[pdf]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/converters/_pdf_converter.py#L573-L616
[parts]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_pdf_limits.py#L195-L216
[clean]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L748-L753
[packages]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/pyproject.toml#L5-L76
[ocr]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-ocr/README.md#L37-L55
[license]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/LICENSE
[cli]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/__main__.py#L246-L333
[dispatcher]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown/src/markitdown/_markitdown.py#L331-L432
[mcpdep]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/pyproject.toml#L26-L32
[mcp]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/src/markitdown_mcp/__main__.py#L15-L25
[server]: https://github.com/microsoft/markitdown/blob/06dd724d5ea980f03a25de87a02f5d25c68addd3/packages/markitdown-mcp/README.md#L132-L134
