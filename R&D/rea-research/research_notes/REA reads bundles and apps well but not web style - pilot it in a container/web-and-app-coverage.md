# REA (morluto/rea): coverage of each web and app analysis need

Read 2026-12-24 at commit [`2dc96f4`](https://github.com/morluto/rea/commit/2dc96f471e95f03821e564792bc8c75a94d83618). Sources: guides and source files at that commit, the [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/) test of 6.7.0 (2026-10-18), and one local measurement of the built-in browser pane. REA itself was not run.

## 1. Logic of a website

### Takeaway
This is REA's best web use. It saves the scripts a page loads, builds a module graph, and lists routes and endpoint candidates. It sees client code and traffic only. Server rules stay hidden.

### Cited Findings
- **Script export**: `export_web_scripts` saves captured scripts with a manifest. — [script export](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/website-script-export.md)
- **Bundle analysis**: `analyze_web_bundle` parses scripts without running them and derives chunk edges, route and endpoint candidates, vendor fingerprints, and optional source-map evidence. — [browser observation](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/browser-observation.md)
- **Static limit**: the route inventory "never requests a route, executes scripts, expands a sitemap, or establishes reachability". — [route inventory](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/javascript-route-inventory.md)
- **Un-minify limits**: "Original variable names and arbitrary runtime equivalence remain unknown." In the project's fixtures webpack 5 gave two modules, and a scope-hoisted esbuild file stayed one script. — [JavaScript recovery](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/javascript/javascript-recovery.md)
- **Module trace**: real verification covers Linux x64 only. — [module trace](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/website-module-trace.md)

### Inferences
- Inference: server-side pricing, permission and validation rules can only be guessed from requests and responses.
- Inference: a site that ships source maps gives far better results than one that does not.

### Gaps
- No independent test of the website tools was found. The jacar.es test covers an Electron app and a native binary.

## 2. Business rules and user flow

### Takeaway
REA can record a declared click path with page state and network traffic. It gives an evidence trail. The agent must still work out the business rules.

### Cited Findings
- **Scenario capture**: `capture_browser_scenario` runs declared steps such as `fill`, `click`, `press`, `wait_for` and `request`, and can keep DOM, accessibility tree, screenshots, events and network data. — [scenario contract](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/guides/web/browser-scenario-contract.md)
- **Passive capture cannot sign in**: "`inspect_web_page` cannot sign in." A signed-in flow needs a scenario with a test account. — [environments reference](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.agents/skills/reverse-engineer-anything/references/environments.md)
- **Secrets**: body capture can retain credentials that the application returns at sign-in. — [environments reference](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/.agents/skills/reverse-engineer-anything/references/environments.md)
- **Saved captures**: REA also reads HAR files. — [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)

### Inferences
- Inference: the gain over a normal browser tool is repeatability and saved evidence, not a better understanding of the flow.

### Gaps
- No example of a business-rule map made with REA was found.

## 3. Technology used by a website

### Takeaway
Weak. REA has eight vendor detectors based on fixed strings in scripts.

### Cited Findings
- **Detectors**: webpack, Vite, React, Vue, Next.js, Angular, Svelte and Supabase. Vite is matched by `__vite__` or `import.meta.hot`. — [webBundleAnalyzerInspection.ts, lines 655-695](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/domain/webBundleAnalyzerInspection.ts#L655-L695)
- **Routing**: it can also infer a React Router-compatible route API from call names. — [same file, lines 626-641](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/domain/webBundleAnalyzerInspection.ts#L626-L641)
- **Not found**: detection of CSS frameworks, CMS, analytics, CDN or server software. Read of the same file, 2026-12-24.

### Inferences
- Inference: the Vite markers are development features, so production Vite sites will often be missed.

### Gaps
- Detector accuracy was not tested.

## 4. Visual style of a website

### Takeaway
Not covered. REA takes screenshots and compares them. It does not read computed styles, design tokens, spacing or type scales.

### Cited Findings
- **Computed styles are switched off**: the page snapshot requests `computedStyles: []`. — [CdpPageCapture.ts, line 388](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/browser/CdpPageCapture.ts#L388), [CdpElectronInspection.ts, line 771](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/src/browser/CdpElectronInspection.ts#L771)
- **No style extraction in the source**: a search of `src` for computed style, stylesheet, design token and font family found only those two lines. Local search, 2026-12-24.
- **Built-in browser pane, same day**: one read-only script on [react.dev](https://react.dev/) covered 1,715 elements and returned main colours, font families with sizes and weights, corner radii, 547 CSS custom-property declarations, and Next.js markers. Local measurement, 2026-12-24.

### Inferences
- Inference: for style and for basic technology checks, the browser pane on Claude Code already does more than REA.

### Gaps
- The pane script is an ad-hoc check on one site, not a finished token extractor.

## 5. Analysis of an application

### Takeaway
This is REA's strongest area. Electron and Android need no commercial tool. Native code needs Ghidra, IDA or Hopper.

### Cited Findings
- **Electron test** (6.7.0, Linux arm64 Docker): Hyper 3.4.1, a 14 MB `app.asar`, gave 2,236 files, 18 IPC channels and a 253 MB JSON file in 4 minutes; the summary view was 22,843 bytes. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Honest gaps in output**: 1,994 files in that test carried a `resource_constraint` mark because their relationships did not fit the memory limit. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Native test**: with Ghidra, REA returned the exact constants of a 17-line C program whose symbols were stripped. — [jacar.es](https://jacar.es/en/rea-reverse-engineering-mcp-coding-agents/), 2026-10-18
- **Android**: needs headless JADX and a full JDK; Windows x64 is supported. — [supported targets](https://github.com/morluto/rea/blob/2dc96f471e95f03821e564792bc8c75a94d83618/docs/reference/supported-targets.md)

### Inferences
- Inference: this is the main thing REA adds that the Harness does not have.

### Gaps
- The User has not named an app target, so the value of this area for the Harness is not determined.
