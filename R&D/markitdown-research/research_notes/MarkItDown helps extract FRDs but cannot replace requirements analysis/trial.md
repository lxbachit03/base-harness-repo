# Round two trial on Windows, 2026-12-31 UTC+7

## Takeaway

Keep the current page reader. Native conversion has no page labels. Searching an extra document provided small gains on two of five scripted lookups relative to searching helper output, and no gains over going straight to the known page. These are measurements of evidence retrieval, not agent accuracy or billed tokens.

## Setup and reproduction

Base cae65fe, clean checkout. A local hardlink clone failed on commit-graph metadata. Retried with git clone --no-hardlinks . repo in a private temporary folder. Cloned microsoft/markitdown at v0.1.10 into up. Inspected the four Hatchling manifests. Python 3.14.7 venv, pip install "markitdown[all]==0.1.10" markitdown-mcp==0.0.1a9 "markitdown-ocr[llm]==0.1.3" ./up/packages/markitdown-sample-plugin pypdf tiktoken imageio-ffmpeg. MCP 2.4.1, pypdf 7.4.2, pdfplumber 0.11.11, tiktoken 0.14.0. pip check passed after installation. An early setup probe before pip finished failed all ten processes with missing modules. A premature read of the incomplete second batch stopped at the page-count assertion. Both were discarded before scoring. No model task was retried for these setup issues.

Use [extract.py](evidence/extract.py) from scratch with the repo layout above. Run the following there, substituting the copied FRD and original research Markdown. Use Python from the venv. Capture stdout as UTF-8. Keep all conversions and renders private.

~~~text
python -I -B -X utf8 -m markitdown PDF -o original.md
python -I -B repo/.agents/skills/prd-research/scripts/prd_evidence.py PDF --report REPORT --ac AC-04-01 > ac.txt
pdftoppm -scale-to 930 -f N -l N -singlefile -png PDF pN
python tasks.py
~~~

Render N = 6, 16, 47, 92. [Scoring script](evidence/tasks.py) uses rg on PATH. Review the four images against the answers before replay. The images are not included. [Run 1 hashes](evidence/run.json) match the PDF, original analysis and -o output exactly. CLI stdout adds a final CRLF. The table uses stdout and LF normalization for token comparisons.

| Cold process | Seconds in order | Bytes per run | o200k_base LF | SHA-256 prefix each run |
|---|---|---:|---:|---|
| helper --pages all | 6.57 / 5.13 / 5.00 | 116711 | 30651 | e5eee9daead9 |
| native CLI | 5.99 / 5.90 / 5.10 | 117493 | 30675 | 2b15d2aa88ec |
| --use-plugins, no client | 6.52 / 5.81 / 5.50 | 111824 | 29203 | 49322f49ddff |

All 9 exited 0. No OS cache flush. Plugin headings numbered 97 pages but page 47 was empty. Comparing ordered Unicode word lists against helper text differed on pages 2, 16–18, 21–23, 25, 26 and 92. This is not vision OCR. Default CLI does not register tools or add session text. MCP definition cost was not measured.

## Task protocol and outcomes

Fixed gold checks before scoring from renders. Page 6 requires the Trading capital flag and USD-only Avg Reward. Page 16 strikes the two-line limit and +More. Page 47 divides the sum of 800 and 450 by 0.92, displaying 1358.70 USD. Page 92 row 4 pays 975000 VND with EUR balance. Each arm returns the same checked page text and requires the same render. The coordinator inspected each unique image once. Replay reuses that decision and a fixed answer, with file presence and text assertions. It does not re-interpret images. Each run uses a fresh extraction. Median per task equals each repeated row.

[Known pages](evidence/tasks.csv) include the request, optional global fixed-string search with two lines of context, verification request, selected page text, fixed response and check receipt. Isolated text fields are tokenized separately. Search keys are fixed probes, including known amounts, not a blind discovery test. Direct skips global search. The no-match receipt counts. All arms replayed 15/15 verified packets each. Search alone missed the image amount 3/15 each and a hit does not prove layout or status. Median across the five tasks was 334 direct, 509 helper search, 505 native search and 505 plugins. Never add full setup text unless sent to the model.

[Unknown pages](evidence/locate.csv) require exact page sets for four literal searches in the text layer. The local locator splits on numbered headings, using helper results as reference. It returns only page numbers or a missing-marker receipt. Native needed helper fallback 12/12, initial success 0/12. Helper and plugins matched 12/12. After retry all scored 12/12. Median 35 helper, 46.5 native, 35 plugins. This measures a heading-based lookup, not all possible alignment methods. Both scripts count text only. No host usage, image-token estimate, cached input, hidden reasoning or monetary cost is available. Each known-page packet also requires one 719 by 930 image. No image is needed for literal page sets.

## Integration proof and limits

The full --report check took 5.38 s, returned 271 LF tokens, read 97/97 pages and matched 205 fragments across 158 ACs, 12 pending questions and 87 AC-linked pages. Counting every #page= link gives 88 including p3 outside the AC set. AC-04-01 alone produced 1434 LF tokens, 2 fragments, 3 questions and pages 16–17. The ticket has no ticket.md or DoD. No DoD comparison or fresh PRD authorship. The current helper flags image pages, two empty pages and possible strikes on 16, 21, 55 and 56. Only four rendered pages were manually reviewed in this trial.

[Feature matrix and timing](round2-features.md) covers other formats and MCP. Four isolated host homes used the same scratch directory with HOME, USERPROFILE, APPDATA, LOCALAPPDATA, XDG paths, CODEX_HOME and CLAUDE_CONFIG_DIR redirected. Command was the absolute venv Python with -m markitdown_mcp. Codex CLI 0.180.0 mcp add/get showed enabled in temporary config.toml, with a temp alias warning. Claude Code 2.1.358 mcp add --scope local and mcp get showed Connected. OpenCode 2.0.26 mcp list initially ignored OPENCODE_CONFIG_CONTENT. OPENCODE_CONFIG pointing at the temporary JSON file showed connected. Antigravity 1.6.4 mcp add/list showed enabled. Verified all four config files under isolated. No host call timing recorded. No real host registration, account or paid session. No proof of automatic agent invocation. No FRD was sent to external conversion services. Scratch retained for reproducibility. No global install.
