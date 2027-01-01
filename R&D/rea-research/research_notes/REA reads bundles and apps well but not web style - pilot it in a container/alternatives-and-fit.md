# REA (morluto/rea): alternatives and fit with this Harness

Read 2026-12-24. Sources: GitHub API, READMEs of the alternatives, REA at commit [`2dc96f4`](https://github.com/morluto/rea/commit/2dc96f471e95f03821e564792bc8c75a94d83618), and local commands in this repository at `1086b28`. No alternative was installed or run.

## 1. Which tools are closest for each need?

### Takeaway
No single tool covers all five needs. REA covers code and apps. Style extractors cover look. Browser tools cover flow.

### Cited Findings
- **chrome-devtools-mcp**: 64,516 stars, BSD-3-Clause; live Chrome control, network, screenshots and traces; usage statistics are on by default. — [repository](https://github.com/ChromeDevTools/chrome-devtools-mcp), [API](https://api.github.com/repos/ChromeDevTools/chrome-devtools-mcp)
- **playwright-mcp**: 41,416 stars, Apache-2.0; browser automation. — [API](https://api.github.com/repos/microsoft/playwright-mcp)
- **dembrandt**: 4,350 stars, MIT; reads computed styles and outputs W3C design tokens; Node 20+; downloads Chromium on first run. — [repository](https://github.com/dembrandt/dembrandt), [API](https://api.github.com/repos/dembrandt/dembrandt)
- **designlang**: 5,400 stars, MIT; design-token extraction. — [repository](https://github.com/Manavarya09/design-extract), [API](https://api.github.com/repos/Manavarya09/design-extract)
- **ai-website-cloner-template**: 41,475 stars, MIT; a `/clone-website` skill that rebuilds a page in Next.js. — [repository](https://github.com/JCodesMore/ai-website-cloner-template), [API](https://api.github.com/repos/JCodesMore/ai-website-cloner-template)
- **wakaru**: 1,139 stars, Apache-2.0; the un-minify engine REA calls. — [repository](https://github.com/pionxzh/wakaru), [API](https://api.github.com/repos/pionxzh/wakaru)
- **wappalyzer-next**: 431 stars, GPL-3.0; technology detection. — [API](https://api.github.com/repos/s0md3v/wappalyzer-next)
- **Single-engine bridges**: GhidraMCP, IDA Pro MCP and radare2-mcp cover native binaries only. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18

### Inferences
- Inference: wakaru alone, plus Read and Grep, is the lightest rival for bundle logic. A pilot should compare against it if REA wins only a little.

### Gaps
- Feature lists of the alternatives are self-reported. None was tested here.

## 2. What does the Harness already have?

### Takeaway
On Claude Code, the built-in browser already covers flow, basic technology checks and style. The gaps are bundle logic at scale and desktop or mobile apps.

### Cited Findings
- **Repository**: 2,149 tracked files: 1,130 Markdown, 431 JSON, 127 Python, 8 JavaScript, 0 TypeScript. `git ls-files`, 2026-12-24.
- **Skills**: 84 `SKILL.md` files, 42 for each of the two skill folders. `git ls-files`, 2026-12-24.
- **Browser routes by host**: Claude uses the built-in browser, Codex uses the agent-desktop CLI, Antigravity uses `playwright-cli`. — [DESKTOP-CONTROL.md](../../../../docs-harness/DESKTOP-CONTROL.md)
- **Browser pane check**: on react.dev it returned styles, 547 custom-property declarations, Next.js markers and the request list. Local measurement, 2026-12-24.
- **Near skills**: `onboarding` maps a business flow from source code; `asset-design-systems` applies named styles; `xia` researches before coding. — [onboarding](../../../../.claude/skills/onboarding/SKILL.md), [asset-design-systems](../../../../.claude/skills/asset-design-systems/SKILL.md), [xia](../../../../.claude/skills/xia/SKILL.md)

### Inferences
- Inference from the skill list: no Harness skill covers the full path from a live third-party site to a behaviour description.

### Gaps
- The browser routes of Codex, OpenCode and Antigravity were not measured for this task.

## 3. How does REA score on each fit check?

### Takeaway
REA fits as an on-demand tool for one narrow job. It does not fit as an always-on server for all five needs.

### Cited Findings
- **Overlap**: flow, technology and style overlap with the browser pane; bundle graphs and app analysis do not. See section 2 and the coverage note.
- **Write surface**: `rea setup` writes user-level MCP settings and a skill; the CLI does not. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Session retrieval**: no blocking hook found in the documents read. — [installation](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/installation.md)
- **Host coverage**: all four hosts have setup IDs. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Context load**: none for the CLI; up to about 120k tokens for the full MCP catalog without tool search, self-reported. — [client configuration](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/getting-started/client-configuration.md)
- **Data and supply chain**: about 210 MB unpacked, provenance present, no sandbox. — [npm registry](https://registry.npmjs.org/rea-agents), [SECURITY.md](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/SECURITY.md)
- **Licence and governance**: MIT, two dominant committers. — [LICENSE](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/LICENSE), [contributors API](https://api.github.com/repos/morluto/rea/contributors?per_page=100)

### Inferences
- Inference: the right form is a Pilot, limited to bundle and app logic, in a disposable Linux x64 container, with the CLI only.

### Gaps
- REA's accuracy on a real production web bundle is unknown. The pilot must answer this.
