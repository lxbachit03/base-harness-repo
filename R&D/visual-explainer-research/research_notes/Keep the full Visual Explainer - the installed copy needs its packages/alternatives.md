# Visual Explainer (nicobailon/visual-explainer): alternatives and evidence

Read 2026-12-26. "Last commit" is the newest entry of each repo's `commits.atom` feed. The GitHub API was rate-limited, so repo facts come from web pages, feeds and raw READMEs on the default branch; star counts were not read. Target: [916b212](https://github.com/nicobailon/visual-explainer/tree/916b212).

## 1. What are the closest alternatives?

### Takeaway
No single alternative found covers HTML explainers, decks, MP4, code-walked state machines and reply-able plans together. Each output type has a stronger specialist: artifacts for sharing, Archify or diagram-design for diagrams, HyperFrames for video, ppt-master or Anthropic's pptx skill for editable PowerPoint, Plannotator for review replies.

### Cited Findings

| Option | Output | Self-check | Offline | Needs | Hosts | License | Last commit |
| :- | :- | :- | :- | :- | :- | :- | :- |
| [Visual Explainer](https://github.com/nicobailon/visual-explainer) | HTML page/plan/deck, static PPTX, MP4 | browser look check, contact sheet | files local; Google Fonts online | Node; Chrome, ffmpeg optional | Claude Code, Codex, OpenCode, Antigravity, more | MIT | 2026-11-25 |
| [Claude Code artifacts](https://code.claude.com/docs/en/artifacts) | hosted private/shareable HTML, comments | none documented | no | claude.ai login, paid plan | Claude only | proprietary | n/a |
| [Archify](https://github.com/tt-a1i/archify) | interactive HTML diagrams and explainers, .excalidraw, .pptx | validation claimed | viewer offline (self-contained) | Node (npx) | Claude Code, Codex, Cursor, OpenCode | [Apache-2.0](https://github.com/tt-a1i/archify/blob/main/LICENSE) | 2026-12-26 |
| [diagram-design](https://github.com/cathrynlavery/diagram-design) | HTML+SVG diagrams, PNG | CI overlap checks, doctor | open in browser, no build | Python + Playwright for PNG | Claude Code, Codex, Cursor, OpenCode, more | MIT | 2026-12-22 |
| [excalidraw-diagram-skill](https://github.com/coleam00/excalidraw-diagram-skill) | .excalidraw | render-to-PNG visual check | renderer local | Python, Playwright | Claude Code, OpenCode | no LICENSE file found | 2026-03-01 |
| [Mermaid](https://github.com/mermaid-js/mermaid) / [mermaid-cli](https://github.com/mermaid-js/mermaid-cli) | SVG/PNG/PDF diagrams | parse errors only | yes | Node, headless browser for CLI | any | MIT | 2026-12-25 |
| [D2](https://github.com/terrastruct/d2) | SVG, PNG and other exports | parse errors only | yes | one binary (Windows MSI) | any | MPL-2.0 | 2026-12-26 |
| [frontend-slides](https://github.com/zarazhangrui/frontend-slides) | single-file HTML decks, PDF, PPTX import | not confirmed | single HTML | none to view | Claude Code, Codex, OpenCode | MIT | 2026-06-23 |
| [Slidev](https://github.com/slidevjs/slidev) | Markdown to web deck, PDF/PNG/PPTX | none built in | yes after install | Node >= 22.22 | any | MIT | 2026-12-21 |
| [Marp CLI](https://github.com/marp-team/marp-cli) | HTML, PDF, PPTX (slides as images; editable is experimental) | none | yes | Node 18+ or binary; Chrome/Edge/Firefox for export | any | MIT | 2026-09-08 |
| [reveal.js](https://github.com/hakimel/reveal.js) | HTML deck | none | yes | browser | any | MIT | 2026-09-30 |
| [HyperFrames](https://github.com/heygen-com/hyperframes) (used by the Harness `motion-studio` skill) | MP4 from HTML, Studio editor | lint, preview, frame checks | local render; cloud optional; anonymous telemetry (per the Harness `motion-studio` README) | Node >= 22.19, FFmpeg | Claude Code, Codex, Cursor, Gemini CLI, more | Apache-2.0 | 2026-12-26 |
| [Remotion](https://github.com/remotion-dev/remotion) | MP4 from React | none built in | local | Node | any | [company license](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md) for larger for-profits | 2026-12-25 |
| [Anthropic pptx skill](https://github.com/anthropics/skills/tree/main/skills/pptx) | native editable .pptx | thumbnail/LibreOffice QA | yes | pptxgenjs, Python, LibreOffice | built for Claude | [Apache-2.0 text](https://github.com/anthropics/skills/blob/main/skills/pptx/LICENSE.txt) | 2026-12-22 (repo) |
| [ppt-master](https://github.com/hugohe3/ppt-master) | native editable .pptx | preview verification | local Python engine | Python 3.10-3.14 | any agent tool | MIT | 2026-12-25 |
| [BuilderIO visual-plan / visual-recap](https://github.com/BuilderIO/skills) | MDX plan and diff recap pages | not documented | local-files mode; default is hosted | Agent-Native plan app/MCP | Claude Code, Codex, more | MIT | 2026-12-18 |
| [Plannotator](https://github.com/backnotprop/plannotator) | browser review of plans, diffs, HTML, with replies | human review | local | plannotator install | Claude Code, Codex, OpenCode, Gemini CLI, Pi, more | MIT | 2026-12-26 |

- **Artifacts requirements**: Pro, Max, Ultra, Team or Enterprise; `/login`; Anthropic API only; not with API key, Bedrock, Google Cloud or Foundry; off by default in the Agent SDK and `-p`. CSP allows Google Fonts and six CDN hosts and blocks other requests. Rendered limit 23 MiB. — [docs](https://code.claude.com/docs/en/artifacts)
- **Self-reported**: the self-check and offline cells for Archify, diagram-design and HyperFrames repeat their READMEs' claims. — [Archify](https://github.com/tt-a1i/archify), [diagram-design](https://github.com/cathrynlavery/diagram-design), [HyperFrames](https://github.com/heygen-com/hyperframes)

### Inferences
- Inference: for a Harness that must run on four hosts, artifacts can be only a Claude-side publish step, not the base.
- Inference: for video, HyperFrames (already in the Harness through `motion-studio`) overlaps `/generate-video` and had a commit on 2026-12-26.
- Inference: Visual Explainer's PPTX export is the weakest part against native PPTX tools.

### Gaps
- No tool was run. No side-by-side quality or token comparison exists.
- Antigravity support of the alternatives was mostly not documented in the lines read.
- Star counts and open-issue counts of the alternatives were not read.

## 2. Is there independent evidence that visual pages beat Markdown for review?

### Takeaway
No controlled study was found that compares agent-made visual HTML pages with Markdown for reviewing diffs or plans. The nearest work is indirect and mixed. HTML costs more output tokens.

### Cited Findings
- **Null result for a visual diff tool**: a controlled experiment with practitioners found no significant difference from a textual diff tool in analysis time, precision or intent inference; users reported better experience and lower mental load. Not an LLM page; sample size not read. — [Universidad de Chile thesis](https://repositorio.uchile.cl/handle/2250/174586)
- **Design study, not an experiment** (2026-06-01): N=17 practitioners, follow-up survey N=43. 63% expected less review effort with a three-level workflow with overview diagrams. Expectation, not measurement. — [arXiv 2606.01969](https://arxiv.org/abs/2606.01969)
- **Code comprehension, not review**: CodeVoyager (ACM, 2026; 16 participants) reports gains from visual aids over text-only LLM help. Read through a search summary only; the page answered 403. — [ACM DL](https://dl.acm.org/doi/10.1145/3742413.3789057)
- **Token cost** (practitioner, 2026-05-14, updated 2026-09-16): HTML used about 1.9x (plan) and 2.2x (review) the output tokens of Markdown, three runs each. Read through a search summary. — [Tim Schipper](https://tim-schipper.nl/en/blog/stop-letting-your-agents-write-markdown)
- **Vendor statement**: a styled page is more token-intensive than terminal text. — [Claude Code docs](https://code.claude.com/docs/en/artifacts)

### Inferences
- Inference: adopt for readability on request, not on a claim of better review accuracy.

### Gaps
- No measurement of defects found, decision time or error rate for HTML versus Markdown plan or diff review. Two web searches only.
