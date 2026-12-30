# Agent Desktop 1.4.1 on Windows — isolated trial

2026-12-30, Asia/Bangkok. [Pinned source](https://github.com/vercel-labs/agent-desktop/tree/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29), [CLI inventory](https://github.com/vercel-labs/agent-desktop/blob/v1.4.1/README.md), [measurements](measurements.csv), [token protocol](token-cost-vs-claude-tools.md). Local observations below use this date. This is a partial Windows trial.

## 1. What actually ran?

### Takeaway
The CLI operated a new Windows Calculator window without physical input. The native library and MCP server answered smoke tests. Only the Codex CLI route completed a live agent task.

### Cited Findings

Windows 10.0.26300 x64, Calculator in English, 656 × 649 window units. Node 24.18.0, PowerShell, Python 3.14, [npm release](https://registry.npmjs.org/agent-desktop/1.4.1). All times below are local, rounded to the minute. Each row records trial evidence, not upstream promises.

| Time | Surface and command | Actual observation |
| --- | --- | --- |
| 23:36 | `npm install -g --prefix <scratch>/bin agent-desktop@1.4.1` with isolated cache | Ran, npm reported 11 s. Warned about allowScripts. Verified shim pointed at the bundled x64 executable. No Windows helper required. |
| 23:36 | `--version`, `status`, `skills get desktop`, `skills get platform` | Ran, 1.4.1, accessibility granted, private state check OK. Read guides from both releases for size comparison. |
| 23:36–37 | Fresh Codex worker, PowerShell CLI, `launch calc.exe`, `list-windows --app CalculatorApp.exe`, scoped snapshot and clicks | Ran. Initially no Calculator. New window, 7 + 5 verified as 12. Local diagnostic preview truncated once, no action error. |
| 23:37 | `mcp` via stdio, initialize, tools/list, tools/call desktop_version and desktop_status | Ran. Protocol 2025-03-26, 75 tools, two successful calls. Server exited on stdin close. No MCP UI action in the Codex route. |
| 23:37 | `batch` with version and permissions, `session start/list/end`, `trace show` | Ran. Both batch entries completed. Positional trace ID failed (INVALID_ARGS), ended session rejected. Retested with `trace show --session ID` during a new live session after `permissions`. Received events, then sealed session. |
| 23:37–40 | `wait --text 'Display is' --app CalculatorApp.exe`, `find`, `get REF --property text`, `is REF --property enabled`, `list-surfaces`, `list-apps`, `list-displays` | Ran. Wait matched, Seven enabled. Used fresh independent reads for result checks. No inventory retained. |
| 23:38–39 | [Calculator tasks](measurements.csv), two sequential blocks of nine | Ran, 18/18 correct, 44,759 ms snapshot block and 44,930 ms find block summed over timed sections. Clicked Close Calculator by exact name. Filtered list returned no window. |
| 23:39 | [C library](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1), x64 MSVC ZIP checked against release SHA-256 | Ran ctypes ad_init(7) and ad_version, both returned 0, version 1.4.1, freed string. No FFI UI operation. |
| 23:37 | `sandbox list` | Ran, empty. No native Windows VM provider for provisioning. |

### Inferences
- Fresh reads establish the results. A successful click alone does not.
- A warm Calculator with growing history is an intentionally narrow workload. These trials do not compare tool vendors.

### Gaps
- No isolated elapsed time for individual smoke commands. Per-task timing includes process launches and JSON parsing, excludes startup, tokenizer and cleanup.
- Not run: screenshot, debug overlay, trace HTML export and notification actions (private desktop data), clipboard commands (shared user clipboard), focus changes, menu, mouse, keyboard, drag, resize, minimize, maximize, restore, system surfaces and cursor overlay (foreground or desktop changes outside the arithmetic task). No forced close or session garbage collection.
- Text entry, value edits, selection, toggles, expand/collapse, scrolling, double and triple clicks lacked matching safe controls in this Calculator scenario. No private documents opened. No Docker/Linux desktop, macOS VM, remote provider, paid sandbox or model endpoint provisioned.

## 2. Does the package coexist with BASE?

### Takeaway
The isolated copy passed the structural check with the upstream skill files. That does not demonstrate that every host discovers them or routes tasks correctly.

### Cited Findings
- At BASE `37548a1`, `git ls-files` counted 4,485 files including 1,943 Markdown, 559 JSON, 467 MJS and 147 Python files. 130 tracked SKILL.md paths split 65/65 across .agents and .claude. The working tree was clean before research. All four host commands resolved.
- A first clone hit Windows path length limits. Restoring with core.longpaths fixed checkout but one unrelated Jev link failed under the long path. A new shorter scratch clone with all five [upstream skill directories](https://github.com/vercel-labs/agent-desktop/tree/v1.4.1/skills) copied unmodified into both local skill roots passed `harness_check.py --no-save` at 23:39. Mirror output reported 71 directories and 1,444 files per tree. Directory count and tracked SKILL.md count measure different things.
- Existing [setup](../../../../.agents/skills/desktop-control/setup/README.md) stayed at 1.3.1. No global upgrade, real host config edits or adoption. The Windows interaction lock may persist outside the process-specific state root. Scratch contains trial packages, source, state and caches. No snapshots or whole session logs copied into BASE.

### Inferences
- Prefer one explicit [owner](../../../../docs-harness/DESKTOP-CONTROL.md) for routing. Upstream installation alone cannot enforce host-specific policies.

### Gaps
- No live Claude, OpenCode or Antigravity model run. No change to their actual credentials, MCP configuration or skill registries. Static copies exercise file coexistence, not the external skills installer or automatic dispatch. See [fit](alternatives-and-fit.md).
