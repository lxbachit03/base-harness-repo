# Windows browser trial, 2026-12-31 (UTC+07)

## Environment and boundaries

Base 8e613c9 was clean. A cross-drive hardlink clone failed. Retrying with `git clone --no-hardlinks <base> trial` worked. All paths below are relative to Windows scratch `%TEMP%/bt31`. The workspace used local npm binaries, a separate browser cache (`PLAYWRIGHT_BROWSERS_PATH`), test home and app data for the benchmark, `NO_UPDATE_NOTIFIER=1`, ephemeral browser contexts and loopback pages. No shared host settings were edited. The copy and binaries remain in scratch. No global installation was made.

- `npm install --ignore-scripts --no-audit --no-fund @playwright/cli@0.1.27 @playwright/mcp@0.0.88` installed four packages. Both wrappers used Playwright 1.67.0-alpha-2026-12-17. `playwright install` installed Chromium 160.0.8195.19, headless shell, Firefox 162.0, WebKit 27.2, FFmpeg and Windows support utilities. Setup duration was not measured.
- In the copy, `playwright-cli install --skills` chose Claude. Explicit `--skills=claude` and `--skills=agents` produced matching skill directories. Git showed two new directories and an ignore rule for `.playwright-cli/`. The temporary workspace also contains `.playwright/`. No production host was configured.
- A fresh worker explicitly selected the new skill on a simulated request. Both trees matched across 11 files. Desktop-control disables automatic invocation. Session `-s=probe` ran list, open http://127.0.0.1:55066/ --browser=chromium, --raw eval document.title and close in 645.5, 2945.6, 1159.1 and 1293.7 ms respectively. Open and evaluation agreed on "Harness sample". Automatic routing and residency across real Claude, Codex, agy and OpenCode sessions remain unknown. Only the Codex worker and standalone processes ran. The other hosts require separate configured sessions and account consent.
- A preliminary CLI command with `-s:btbench` failed because the colon entered the Windows filename. `-s=btbench` worked. One four-run smoke pass preceded the recorded runs. All setup, smoke and capability probes are outside the CSVs.

## Reproduce the matched task

1. Serve a synthetic HTML page on 127.0.0.1 port 18763 (18765 for find). Use `<title>Harness</title><output>Choose skill</output>` followed by adjacent buttons. For /all use sorted immediate directory names containing SKILL.md under .agents/skills at the original commit, excluding the trial skill. For /small use the first four and rnd. Each button sets the output text to "Selected " plus its label. No remote content. This tests selection from a real Harness inventory, not visual layout or a logged-in site.
2. For each pair run small then all. Alternate CLI first on odd pairs and MCP first on even pairs. Start a fresh headless Chromium for each route. CLI via Node and @playwright/cli/playwright-cli.js with `-s=btbench open <url> --browser=chromium`, then `click <ref>`, then close. MCP via Node and @playwright/mcp/cli.js --isolated --headless --browser chromium over stdio, initialize protocol 2025-06-18, tools/list, browser_navigate with url, browser_click with element rnd and target ref, then EOF.
3. In [six pairs per size](rows.csv), read the linked initial YAML. In [three more pairs per size](find.csv), use session btfocus and insert `find rnd` or browser_find with text rnd instead. Require exactly one matching button line and use its current ref. Require "Selected rnd" in the fresh click diff. All 36 passed. No second file read was needed.
4. Count each string separately with tiktoken 0.14.0, o200k_base, UTF-8 decoded text with LF. `request` counts CLI command lines with executable name or compact JSON name and arguments. `response` counts stdout or joined MCP text parts. `file` counts additional YAML. `observed = response + file`. `filtered` substitutes only the unique matching line for the YAML in a local post-processing calculation. It assumes access to the file and local validation. On find rows it equals response. No file-read tool wrapper, system prompt, history, image, generated reasoning, cache, startup handshake or cleanup is charged here. These are text measurements, not model usage or invoices.
5. Take medians by method, size and route. Times in ms run from navigation request through verified change, excluding close and MCP initialization. CLI starts a Node client for each operation. Other probes ran concurrently. No speed conclusion follows.

| Buttons | Route | Full observed | Filtered | Find observed | Full ms | Find ms |
|---|---|---:|---:|---:|---:|---:|
| 5 | CLI | 367 | 286 | 354 | 2875 | 3017 |
| 5 | MCP | 355 | 274 | 342 | 1592 | 1661 |
| 65 | CLI | 1190 | 283 | 387 | 3156.5 | 3167 |
| 65 | MCP | 1178 | 271 | 375 | 1630 | 1652 |

## Additional MCP probes

Compact JSON of the default tools/list tools array measured 25 tools and 4722 tokens. With `--caps vision,pdf,devtools` it measured 45 tools and 7391 tokens. These are possible schema sizes. Host deferral changes what reaches a model. A separate probe on /all at port 18764 returned no tool errors.

| browser_ suffix in order | ms in order | Result |
|---|---|---|
| navigate, snapshot, resize | 1008, 21, 32 | page title, inline YAML, 800×600 |
| take_screenshot, pdf_save | 346, 105 | PNG header confirmed 800×600, PDF link returned |
| console_messages, network_requests, tabs | 7, 4, 7 | zero messages, one static request hidden, one tab |
| evaluate, press_key, close | 515, 5, 160 | 65 buttons, Tab, no open tabs |

MCP commands outside these rows and the matched task are unverified. No dedicated MCP fixtures for upload, dialog, drag, recording, storage, emulation or annotations were run. CLI feature probes do not establish MCP parity. No external HTTP service, unrestricted server-side code tool, Docker deployment, remote browser, extension attachment or persistent user profile was tested. The approved local isolated trial had no shared endpoint, real login, or authorized native messaging setup. Claude Desktop's pane is absent from this Codex session. Claude in Chrome requires an extension connection and account. See [host checks](claude_in_chrome.md). No authenticated Claude run or billable model telemetry is claimed.
