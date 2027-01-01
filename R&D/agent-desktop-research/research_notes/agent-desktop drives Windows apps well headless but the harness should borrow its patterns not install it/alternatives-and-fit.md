# agent-desktop (vercel-labs/agent-desktop): alternatives and fit

Updated 2026-12-30 (Bangkok). Reviewed [npm 1.4.1](https://registry.npmjs.org/agent-desktop/1.4.1) at [`e00ed7a`](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/package.json) against [BASE](../../../../README.md) at `37548a1`. All observations below use that date unless a prior run is dated separately. The original study follows this update.

## 1. Where does the existing integration fit?

### Takeaway

BASE already routes Windows tasks to agent-desktop on Codex, Claude Code and Antigravity. Its [setup guide](../../../../.agents/skills/desktop-control/setup/README.md) pins 1.3.1. The upgrade question is whether 1.4.1 preserves these routes, especially the Codex focus check.

### Cited Findings

- At [BASE](../../../../README.md) `37548a1`, `git ls-files` returned 4,485 files, including 1,943 Markdown, 559 JSON, 467 MJS, 390 HTML and 147 Python files. Of 130 `SKILL.md` files, 65 sit under each of `.agents` and `.claude`. The two [desktop-control](../../../../.agents/skills/desktop-control/SKILL.md) [copies](../../../../.claude/skills/desktop-control/SKILL.md) have identical Git blobs. The [project MCP file](../../../../.mcp.json) lists Blender alone.
- `Get-Command codex,claude,opencode,agy,agent-desktop` resolved every command. The local package manifests under `node_modules` beside the PowerShell shims report [`agent-desktop@1.3.1`](https://registry.npmjs.org/agent-desktop/1.3.1) and [`@opencode/cli@2.0.26`](https://registry.npmjs.org/@opencode%2fcli/2.0.26). Registry links identify the packages. The version checks were local.

| Host | [BASE route](../../../../docs-harness/DESKTOP-CONTROL.md) | Evidence and limits |
| --- | --- | --- |
| Codex on Windows | For explicit agent-desktop requests, use the PowerShell CLI alone. Stop on policy denial. | The guide calls `focus-window` to verify focus. [The command](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/focus_window.rs#L12-L25) checks permission to take focus before reading the window. Since [1.4.0](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/CHANGELOG.md#L107-L117) this fails headless, even for an already focused window. [Window listing](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/commands/app-window.mdx#L191-L236) returns `data[].is_focused` with each `id`. |
| Claude Code | Use headless Bash in terminal Code Mode only. Stop outside that route for Windows apps. | The [2026-12-07 replay](../../../../harness-improvements/1207-desktop-control-skill.md) verified Calculator and cleanup via `sdk-cli`. Anthropic distinguishes [built-in CLI computer use on macOS from Desktop support on Windows](https://code.claude.com/docs/en/computer-use). |
| Antigravity | The user retained global `mcp --headed` for Windows apps. Announce the target window first. Use Playwright CLI for pages. | The [2026-11-22 test](../../../agent-desktop-windows-research.md) saw 1.3.1 enumeration fail on `exebox-*` and work over MCP. [Google](https://antigravity.google/docs/mcp.md) documents global and workspace scopes. Global entries apply across projects. |
| OpenCode | The desktop guide assigns no route. | The [BASE tool guide](../../../../.agents/skills/utilizing-tools-opencode/SKILL.md) targets 1.18.30. The installed major version uses [`shell` and `permissions`](https://opencode.ai/docs/permissions/) and supports [local stdio under `mcp.servers`](https://opencode.ai/docs/mcp-servers/). These are possible transports. |

- [Issue 562](https://github.com/vercel-labs/agent-desktop/issues/562) describes an older Codex sandbox failure. [Merged PR 786](https://github.com/vercel-labs/agent-desktop/pull/786) added a retry. On a failed Windows enumeration, [the pinned code](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/window/desktop_attach.rs#L60-L173) tries the current station's `Default` desktop if Windows permits. A [successful empty enumeration](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/window/window_enum.rs#L103-L135) ends the search. [OpenAI](https://learn.chatgpt.com/docs/windows/windows-sandbox) describes private desktops in the legacy sandbox modes.

### Inferences

- For an upgrade check, use `list-windows --app <name>` and read `is_focused` for the matching window ID. Verify tab count, title and address independently. If the app stays in the background, report it and preserve the verified tab. Stop on a refusal.
- Keep existing host choices until an authorized trial proves each required task. Test OpenCode's available shell and policy in a fresh session before proposing a route.

### Gaps

- PATH resolution proves discovery only. This comparison ran no live desktop, host or sandbox trials. Neither a source-level retry nor an MCP configuration proves desktop access.

## 2. Which alternatives have relevant evidence?

### Takeaway

The strongest local comparison covers Calculator on 1.3.1. It supports testing a headless CLI for accessible controls. It cannot establish a general speed or token advantage for the new release.

### Cited Findings

- On 2026-12-30 I reran the [summarizer](../../../../benchmarks/agent-desktop-vs-codex-computer-use/summarize.py) on the [2026-12-20 pilot CSV](../../../../benchmarks/agent-desktop-vs-codex-computer-use/calculator-pilot.csv). Grouping `elapsed_ms` by tool across all recorded rows gives 9/9 correct in 2,679.7 ms on average for the CLI and 3/3 in 9,950.3 ms for Computer Use. The [protocol](../../../../benchmarks/agent-desktop-vs-codex-computer-use/README.md) records separate blocks, a temporary CLI state root after a DACL failure and two images per Computer Use run after the tree read failed. Both token columns are empty. The [Codex routing replay](../../../../harness-improvements/1220-codex-desktop-benchmarks.md) simulated a focus failure.
- [OpenAI Computer Use](https://learn.chatgpt.com/docs/computer-use) can inspect visual results in approved Windows apps and uses foreground input. [Playwright CLI](https://github.com/microsoft/playwright-cli) targets page elements by snapshot ref or locator. Upstream [describes the limits](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/choosing-an-approach.mdx) of desktop refs on custom-drawn controls.
- [Windows-MCP](https://github.com/CursorTouch/Windows-MCP) offers window snapshots, screenshots, PowerShell and registry operations. Its documentation lists tool allowlists and anonymous telemetry enabled by default. [Terminator](https://github.com/mediar-ai/terminator) offers a Windows CLI, MCP and workflow recording. [pywinauto](https://github.com/pywinauto/pywinauto) exposes Win32 and UI Automation to Python. [Microsoft UFO](https://github.com/microsoft/UFO) supplies its own orchestration and device agents.

### Inferences

- Choose a visual tool for layout judgments when the requested route allows it. Keep page automation within its host's browser route. A Windows-MCP trial would duplicate shell and registry access unless scoped to UI tools. Review its telemetry first.
- Consider Terminator for recording a repeatable workflow or pywinauto for a Windows-specific Python script. UFO adds a second planner. None of these features addresses the existing focus check.
- For a new comparison, use the [protocol's recommended 10 alternating pairs per task](../../../../benchmarks/agent-desktop-vs-codex-computer-use/README.md) with the same initial state. Record refusals, wrong targets, verified results and timings separately. Leave unmeasured token fields empty.

### Gaps

- The recorded comparison has unequal samples and changing Calculator history. It lacks per-run data from an interrupted block. No alternative was installed or exercised for this note.

## 3. What would an upgrade add to BASE?

### Takeaway

The CLI routes already load version-matched guidance on demand. The main integration costs are install writes, desktop authority and private UI data. MCP startup cost depends on the client.

### Cited Findings

- [Vercel Labs' package](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/package.json) uses [Apache-2.0](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/LICENSE). [Postinstall](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/scripts/postinstall.js) checks local digests, can fetch release assets, and prints optional skill commands. Its [Windows helper](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/lib/windows-bin.js) rewrites matching launchers in ancestor folders and their `.bin` directories. I found no install step that edits BASE instructions, configures MCP, or intercepts [startup reads](../../../../docs-harness/INDEX.md). Upstream's [instructions-file suggestion](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/skills.mdx) is separate.
- The [embedded guides](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/skills.rs) already include the [desktop](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop/SKILL.md) and [Windows](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop-windows/SKILL.md) texts. Their pinned Git blobs contain 20,154 and 12,529 Unicode characters respectively, counted with `git show` and UTF-8 decoding before JSON formatting. The CLI adds no MCP schemas by itself.
- [Windows platform notes](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/platforms/windows.mdx) describe the unsigned executable and suggest a headed retry for some refusals. The [embedded Windows skill](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop-windows/SKILL.md#L73-L79) and [BASE](../../../../docs-harness/DESKTOP-CONTROL.md) both require stopping. Managed-device compatibility needs a separate check under the existing policy.
- The [2026-12-06 Claude pilot](pilot-code-mode-cli.md) measured an extra 488 first-call tokens with Code Mode and 1,940 without it for 1.3.1 MCP. [Google's MCP guide](https://antigravity.google/docs/mcp.md) describes lazy schemas by default, per-tool eager loading and fallback to eager loading if schema files cannot be written. [OpenCode](https://opencode.ai/docs/mcp-servers/) includes server instructions in its prompt.
- [MCP](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/mcp.mdx) exposes program launch even headless. For desktop actions, [headed mode](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/headed-mode.mdx) permits physical input for the server process. [Snapshot maps](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/configuration.mdx) and [debug artifacts](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/traces.mdx) can hold private UI data. [PR 864](https://github.com/vercel-labs/agent-desktop/pull/864) removed the Jev helper. The new [decision-model example](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/decision-models.mdx) sends selected fields to a caller-chosen endpoint if implemented.

### Inferences

- Test the pinned package outside BASE, verify its provenance and compare launcher paths before and after. Report blocked execution without weakening policy. The binary retains version-matched guides. Separate skill copies add name-based discovery and another version to maintain. Leave changes to setup, global MCP and startup guidance for a separate [authorized decision](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
- Scope observations to the named window, filter results locally and retain sanitized measurements. Keep physical input limited to the user's selected route. Do not infer that a headless server gives read-only access.

### Gaps

- I did not measure host tokens, inspect live network traffic or verify a new binary's signature. The prior full-schema estimate cannot establish current startup cost. Measure matched sessions with and without the server before assigning a cost.

---

## Original study from 2026-12-06

Read 2026-12-06. Version read: `v1.4.0` (`43d839c`). Sources: GitHub REST API for the alternatives, their READMEs, Anthropic docs, this repository at commit `d1a2d93` (2026-12-06), and two read-only checks of this machine.

## Harness baseline (2026-12-06, commit `d1a2d93`)

### Cited Findings

- **Tracked files**: 844 (`git ls-files`): 680 `.md`, 46 `.html`, 42 `.yaml`, 35 `.py`, 17 without extension, 10 `.sh`, 9 `.json`, 3 `.ps1`. — local command
- **Skills**: 64 tracked `SKILL.md` files, 32 under `.claude/skills/` and 32 mirrored under `.agents/skills/`. — local command
- **Overlap**: the only tracked skills near this job are the host tool guides `utilizing-tools-claude`, `-codex`, `-opencode`, `-agy` and `-orca-ade`. No tracked skill drives desktop apps. The session-level skills `computer-use` (drives windows through `orca computer`) and `anthropic-skills:computer-use` (Claude desktop computer use) are not tracked in this repo. — local command; this session's skill list
- **MCP config**: no `.mcp.json` or other MCP config is tracked; only `.claude/settings.json`. — local command
- **Prior studies**: [agent-desktop-windows-research.md](../../../agent-desktop-windows-research.md) (agy, 2026-11-22) and [Browser tools token comparison](../../../browser-tools-research/reports/Browser_tools_token_comparison.md) (measured, 2026-11-23).
- **This machine**: `agent-desktop` 1.3.1 is installed globally under `C:\nvm4w\nodejs\node_modules` (version read from its `package.json`), and Antigravity's global `mcp_config.json` still has an `agent-desktop` entry with `args: ["mcp", "--headed"]`. — read-only local checks, 2026-12-06

## Alternatives

### Takeaway

On Windows, the realistic choices are Claude's own computer use (screenshots, Claude hosts only), agent-desktop (UIA tree, any MCP host or CLI), and Windows-MCP (UIA plus screenshots plus shell, file and registry tools). UFO is an agent framework, not a tool. terminator has gone quiet, and no pywinauto MCP is mature.

### Cited Findings

| Option | Approach | Stars / license / last push | Notes for this Harness |
| :-- | :-- | :-- | :-- |
| **Claude computer use** (Claude desktop app, `mcp__computer-use__*`) | Screenshots + clicks + keys | Anthropic product | Works on any app the user grants. Browsers are read-only and terminals click-only by tier. Screenshot 1,000–1,800 tokens; toolset ~4,500 tokens [docs]. Claude hosts only. — [computer use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) |
| **agent-desktop** | UIA tree, refs, JSON envelope; MCP, CLI, C FFI | 28,279 / Apache-2.0 / 2026-12-04 | Headless default; per-process `--headed`; unsigned exe; 75 tools ≈ 10.6k tokens if all loaded [estimate]. — [repo](https://github.com/vercel-labs/agent-desktop) |
| **CursorTouch/Windows-MCP** | UIA tree + screenshots, Python via `uvx` | 12,542 / MIT / 2026-12-05 | About 21 tools, including `PowerShell`, `FileSystem`, `Registry`, `Process`, `Clipboard`. Anonymous PostHog telemetry is on by default (`ANONYMIZED_TELEMETRY=true`). `--tools` filters the set. Its README notes Claude Code's tool-output caps. "2M+ users" is self-reported. — [repo](https://github.com/CursorTouch/Windows-MCP) |
| **microsoft/UFO** | Multi-agent Windows framework (UIA + vision) | 10,268 / MIT / 2026-10-30 | A whole agent with its own LLM loop, not a tool for Claude or Codex. — [repo](https://github.com/microsoft/UFO) |
| **mediar-ai/terminator** | "Playwright for Windows computer use": a11y + DOM + pixels | 1,676 / MIT / 2026-06-02 | No push for six months; MCP via `npx -y terminator-mcp-agent@latest` (unpinned). — [repo](https://github.com/mediar-ai/terminator) |
| **pywinauto MCPs** | pywinauto wrappers | 0 stars each | Single-author repos (e.g. [DaisukeHori/pywinauto-mcp](https://github.com/DaisukeHori/pywinauto-mcp)); not mature. |

Star and push figures from the GitHub REST API, 2026-12-06.

### Inferences

- Windows-MCP has the wider reach (shell, files, registry) and telemetry on by default. For a Harness that gates config and writes, that reach is a cost, not a benefit; the Harness agents already have shell and file tools.
- agent-desktop is the narrowest of the tree-based options: it only reads and drives UI, refuses foreground-stealing routes by default, and sends nothing off the machine (with jev-desktop off).

### Gaps

- None of the alternatives was installed or run. No side-by-side reliability figures exist.

## Fit per host

### Cited Findings

- **Claude Code / Claude desktop**: Claude desktop already ships computer use; Claude Code defers MCP tools from other servers until ToolSearch [observed in this session]. agent-desktop would add a tree-based path that is cheaper per step than screenshots (see the token note).
- **Codex**: [#562](https://github.com/vercel-labs/agent-desktop/issues/562): `EnumWindows` fails inside the Codex sandbox but works in PowerShell. v1.4.0 has no change for it; HEAD only adds diagnostics ([#786](https://github.com/vercel-labs/agent-desktop/pull/786)). The fix is to run outside the sandbox.
- **Antigravity**: the agy study saw the CLI fail inside the `exebox-*` desktop and the MCP server work from the global config. — [agy study §3.2–3.3](../../../agent-desktop-windows-research.md)
- **OpenCode**: not determined. No issue or doc about OpenCode was found; its MCP client and sandbox were not checked.

### Inferences

- On hosts that run commands in an isolated desktop or sandbox (Codex, Antigravity), only an MCP server started by the host process reaches `WinSta0\Default`. That pushes users toward exactly the global MCP entry that carries the risk below.

## Risk of a global `--headed` MCP config

### Cited Findings

- `--headed` is fixed per server process; a tool call cannot turn it off. — [src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs); [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- The vendor says to treat the server "like a shell for the signed-in user"; `desktop_launch` starts any program on PATH. — [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- The vendor's skill says not to add `--headed` unless the user asks and "Never retry a refusal headed". — [agent-desktop-windows SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop-windows/SKILL.md)
- Open PRs [#587](https://github.com/vercel-labs/agent-desktop/pull/587) (read-only server) and [#746](https://github.com/vercel-labs/agent-desktop/pull/746) (per-call headed opt-in) would narrow this; neither is merged.

### Inferences

- A global headed entry gives every Antigravity session, on every project, real mouse and key input on the user's desktop, plus program launch. The policy that makes headless safe (refuse, do not escalate) is switched off for the whole process.
- It also adds the full tool set (~10.6k tokens [estimate]) to every Antigravity session that loads MCP tools up front.
- The entry on this machine runs v1.3.1, which lacks v1.4.0's stricter headed table (for example `focus-window`, `clipboard-set` and minimized `restore` are headless there).

## Fit checks for this Harness

| Check | Finding |
| :-- | :-- |
| Overlap | No tracked skill drives desktop apps. Claude computer use covers Claude hosts. agent-desktop would be the only cross-host option. |
| Write surface | Postinstall rewrites npm shims in ancestor folders; the suggested `npx skills add` writes skill files; an MCP entry is host config. Each needs the User's authority (`0822-user-authority-operation-gate.md`). |
| Session retrieval | No effect: it adds no hooks and does not reroute Read or Grep. |
| Host coverage | Claude Code: works as CLI or deferred MCP. Codex: blocked inside the sandbox (#562). Antigravity: CLI blocked in `exebox`, MCP works. OpenCode: not determined. |
| Context load | ~10.6k tokens for all 75 tools when loaded up front [estimate]; ~1k names when deferred [estimate]; skills 4.0k + 2.1k when read [counted]. |
| Data and supply chain | No HTTP client in the binary; jev-desktop sends UI text to `api.typesafe.ai`. Unsigned exe, Sigstore provenance, npm attestations, 6 releases in 5 weeks. |
| License and governance | Apache-2.0; under `vercel-labs`; one maintainer wrote ~73% of commits. |
