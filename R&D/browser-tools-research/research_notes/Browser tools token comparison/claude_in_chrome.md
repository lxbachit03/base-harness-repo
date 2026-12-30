# Claude Browser and Claude in Chrome on Windows

Read on 2026-12-31 (UTC+7). Scope covers the [standalone Claude Code 2.1.358 release](https://github.com/anthropics/claude-code/releases/tag/v2.1.358), the separate [Desktop Code tab](https://code.claude.com/docs/en/desktop) and [Anthropic’s extension](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn). Product documentation is current at the read date. It can change independently of the installed builds.

## 1. Which browser can use an existing login?

### Takeaway

The Desktop Browser pane has a separate profile. It can sign in to sites itself, including through OAuth popups. Claude in Chrome can reuse a login that already exists in the connected browser. That difference matters more than the presence of a login screen.

### Cited Findings

- **Desktop.** The local Code tab includes the Browser pane. It can open a development server, inspect the DOM, take screenshots, click and fill forms. Users can retain cookies after exit or clear browsing data. Desktop can generate a project preview configuration in `.claude/launch.json`. An SSH session lacks the pane’s automation tools. [Desktop reference](https://code.claude.com/docs/en/desktop#preview-your-app)
- **Profile and policy.** The pane can browse external sites. Organization settings can restrict navigation or leave manual browsing available while disabling Claude’s external page tools. Desktop names distinct MCP servers `mcp__Claude_Browser` and `mcp__claude-in-chrome`. Its own servers use permission deny rules. [Desktop reference](https://code.claude.com/docs/en/desktop#browse-external-sites)
- **Extension.** Claude opens visible tabs in the connected browser. A login or CAPTCHA may require the user. The CLI and VS Code integration supports console inspection, web forms, file uploads, screenshots and GIFs. Claude Code can send local file contents to a web page. [Chrome integration](https://code.claude.com/docs/en/chrome)
- **Data.** Anthropic warns that visible tab contents can enter the conversation as screenshots. Page content can carry malicious instructions. The extension requests debugger, scripting, tab and native messaging permissions. [Safety guide](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely) and [installation permissions](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome)
- **Terms.** Anthropic directs individual subscribers to its consumer terms and Team, Enterprise and API users to its commercial terms. The extension listing also points to both sets of terms. [Claude Code license](https://code.claude.com/docs/en/legal-and-compliance#license) and [Chrome Web Store](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn)
- **Harness.** The [desktop route](../../../../docs-harness/DESKTOP-CONTROL.md) and [Claude tool guide](../../../../.agents/skills/utilizing-tools-claude/SKILL.md) already reserve Claude in Chrome for an explicit user request. These Claude tools are host-specific. Neither guide establishes a shared browser server for Codex, OpenCode or Antigravity.

### Inferences

- **Inference.** Keep the pane for an isolated app check. Use a disposable test identity for sign-in tests. Reserve the extension for a requested task that needs browser state or capabilities unique to that browser. Limit any future trial to a dedicated profile and synthetic data. A separate pane can still hold sensitive sessions after sign-in.

### Gaps

- Neither route was exercised in this review. The current pane’s cookie setting, organization policy and available tools remain unknown. No evidence here establishes an extension workflow free of automation detection.

## 2. Is the Chrome integration ready on this Windows host?

### Takeaway

Google Chrome is now installed. The previous observation that this machine lacked Chrome is obsolete. The executable alone cannot establish that Claude can connect.

### Cited Findings

- **Local observation.** On 2026-12-31, standalone Claude Code was 2.1.358.0 and the Desktop package was 20.10192.1.0. The browser files and registry checks appear in the [local inventory](#local-inventory). Desktop maintains a separate copy of Claude Code. The Code tab’s `/status` identifies its runtime. [Version check](https://code.claude.com/docs/en/desktop#check-your-version) and [Desktop setup](https://code.claude.com/docs/en/desktop-quickstart)
- **Browser support.** The [Code guide](https://code.claude.com/docs/en/chrome#prerequisites) lists Chrome, Edge and Chromium browsers including Brave. The [extension guide](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome) and [store listing](https://chromewebstore.google.com/detail/claude/fcoeoabgfenejglbffodgkkbkcdhcgfn) exclude other Chromium browsers. The listing showed Anthropic version 1.0.126, 7.47 MiB, updated 2026-12-30. This is a store version only.
- **Account and platform.** The [Code guide](https://code.claude.com/docs/en/chrome#prerequisites) requires extension 1.0.36 or newer, a direct paid Anthropic plan and a `/login` session. API keys, `setup-token`, third-party providers and WSL are unsupported. Zero Data Retention disables the integration in Code. HIPAA organizations start with it disabled. The extension and Code must use the same account and organization.
- **Setup and writes.** `claude --chrome` starts a CLI session with the integration. First enablement installs native messaging configuration under the current Windows user. Chrome may need a restart. `/chrome` manages connection and defaults. A project settings file cannot turn the integration on. A blocked `bridge.claudeusercontent.com`, idle extension worker, modal dialog or Windows named pipe conflict can interrupt it. [Setup and troubleshooting](https://code.claude.com/docs/en/chrome#extension-not-detected)

### Inferences

- **Inference.** For a future authorized trial, select native Windows and Google Chrome, the browser supported by all three sources. Confirm the extension version, policy, account match, connection and tool list before timing. Record a blocked prerequisite separately from a failed page action.
- **Inference.** No new repository hook or server registration is indicated. Neither documented workflow needs a change to session retrieval. Use a disposable project if Desktop creates preview settings.

### Gaps

- Browser profile files, signed-in accounts, site permissions and connection state were outside scope. Missing registry keys cannot establish absence of the extension. The bridge troubleshooting advice does not specify the route or retention of every screenshot. Redistribution rights were outside this local-use study.

## 3. Which cost claims survive verification?

### Takeaway

The earlier replay supports using a smaller screenshot when the result stays legible. It cannot rank the two browsers by total task cost. The current evidence supports connecting on demand and measuring the outputs.

### Cited Findings

- **Earlier local evidence.** On 2026-11-23, [replay #096](../../../../harness-improvements/1123-browser-screenshot-scale.md) recorded pane images of 800×600 and 800×500 at full scale, then 400×300 and 400×250 at half scale. The replay calculated token estimates from dimensions. It did not measure billed usage or run Claude in Chrome. Its `file://` tool refusal and crop-only zoom concern that run.
- **Tool load.** [MCP tool search](https://code.claude.com/docs/en/mcp) normally defers definitions, with model and configuration exceptions. [Chrome startup guidance](https://code.claude.com/docs/en/chrome#enable-chrome-by-default) separately warns that enabling Chrome by default adds context. The documented way to inspect a connected tool list is `/mcp` → `claude-in-chrome` → View tools.
- **History and billing.** A [2026-02-23 issue](https://github.com/anthropics/claude-code/issues/27869) reported high use after resuming a screenshot-heavy session. It was closed as not planned. [Claude Code prompt caching](https://code.claude.com/docs/en/prompt-caching) distinguishes cached input from newly processed input. Transcript file size does not establish charges on a later turn.
- **Current local practice.** The [Claude tool guide](../../../../.agents/skills/utilizing-tools-claude/SKILL.md) recommends scoped text reads, acting by reference, grouping actions and checking once per batch. It documents a possible empty first read on a new pane tab and suggests `find` or a needed screenshot first.

### Inferences

- **Inference.** Match the page, task, model and inspection goal. Record the actual returned image dimensions, retries, completion, elapsed time, fresh and cached input and output. Compare cold and resumed sessions separately. If usage is unavailable, report the observable dimensions and result sizes without converting them into billed usage.

### Gaps

- No current schema dump, screenshot or usage trace supports an exact tool count, schema cost, fixed pane width cap, Chrome scaling behavior or relative task price. The old schema estimates and an API toolset’s pricing cannot fill this gap.

## Local inventory

Read-only PowerShell observations on 2026-12-31, UTC+7. No browser or Claude process was launched for these checks. No browser profile was read.

| Check | Observed value |
| --- | --- |
| `(Get-Command claude -CommandType Application).Version` | 2.1.358.0 |
| `(Get-AppxPackage -Name Claude).Version` | 20.10192.1.0 |
| `Get-Item` → `VersionInfo.ProductVersion` for `%ProgramFiles%\Google\Chrome\Application\chrome.exe` | 159.0.8154.113 |
| Same for `%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe` | 159.0.4402.78 |
| Same for `%ProgramFiles%\BraveSoftware\Brave-Browser\Application\brave.exe` | 159.1.101.63 |
| `Test-Path -LiteralPath` for `HKCU:\Software\<browser>\NativeMessagingHosts\com.anthropic.claude_code_browser_extension` | False for `Google\Chrome`, `Microsoft\Edge` and `BraveSoftware\Brave-Browser` |

The registry scope follows the [vendor’s Windows troubleshooting paths](https://code.claude.com/docs/en/chrome#extension-not-detected). It excludes machine-wide registration and alternate host names.
