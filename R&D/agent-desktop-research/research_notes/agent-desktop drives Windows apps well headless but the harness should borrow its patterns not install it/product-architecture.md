# agent-desktop (vercel-labs/agent-desktop): product and architecture on Windows

Read on 2026-12-30 (Bangkok) with Codex `gpt-6.3-astra` at host-recorded `max` effort. This update compares the [BASE pin](../../../../.agents/skills/desktop-control/setup/README.md) [1.3.1](https://registry.npmjs.org/agent-desktop/1.3.1) with [npm 1.4.1](https://registry.npmjs.org/agent-desktop/1.4.1). The latter matches the [GitHub release](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1) and the scratch clone of [commit `e00ed7a`](https://github.com/vercel-labs/agent-desktop/commit/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29). All source counts below use that read date. See the [trial](trial.md) for runtime observations and the [token study](token-cost-vs-claude-tools.md) for measured sizes.

## 1. What reaches the model when an agent operates a window?

### Takeaway

The caller decides what to pass to a model. A command produces a local result. The host can parse it, print a few fields, or send the full result. A CLI snapshot, an MCP message, and the model's input therefore need separate measurements.

### Cited Findings

- The Rust core uses an OS adapter for Windows UI Automation, macOS AX or Linux AT-SPI. No model runs inside the CLI. [Architecture](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/README.md)
- The JSON contract is `2.7`. A snapshot saves a map of refs qualified by snapshot ID. An action can return `ok: true` and `delivered_unverified`. A successful outer `batch` can contain failed steps. The guide cautions that `get` and `is` can return stored observations. [Envelope](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/json-output.mdx) · [Verification and batch](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop/SKILL.md)
- `-i` may drop the very label needed to verify a result. `--compact` removes only certain wrapper nodes. `find` returns matches, and `--skeleton` plus `--root` limits a large tree. After a drill, `ref_count` covers the whole snapshot. It cannot predict the size of the subtree returned. [Filtering and refs](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/snapshots-and-refs.mdx) · [Drilling down](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/skeleton-and-drill-down.mdx)
- A post-action `--wait-for` can return a new snapshot. The CLI may send fewer replies without reducing their total size. [Wait result](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/configuration.mdx)

### Inferences

- Retain the target ID, qualified refs, completeness, delivery, retry status and requested postcondition when filtering locally. Check a fresh observation after an action. Drop `-i` where static text supplies the proof. A small acknowledgement alone cannot establish success.
- Treat `POLICY_DENIED` as a stop. A `safe` retry reports delivery risk and gives no authority to change input policy. [Headed-mode policy](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/headed-mode.mdx)

### Gaps

- Command output alone cannot determine billed input, generated commands, cached context or how a particular host encodes an image. The trial's counts apply to the stated payloads and tasks.

## 2. What loads with the CLI, MCP and C library?

### Takeaway

The CLI bundles guides and can serve MCP over stdio. The C library ships separately. Neither guide size nor catalog size establishes a fixed context charge for every session.

### Cited Findings

- The [CLI enum](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli/mod.rs) contains 61 variants. Five groups have 19 leaf commands in total, split across [skills](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli_args/skills.rs) (3), [sessions](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli_args/session.rs) (4), [cursor overlay](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli_args/cursor_overlay_action.rs) (2), [trace](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli_args/trace.rs) (2) and [sandbox](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/cli_args/sandbox.rs) (8). The [catalog](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/mcp/catalog.rs) therefore yields 61 − 5 + 19 = **75 tools**. The [README](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/README.md) describes four held-input commands that always refuse. A listed tool can be unavailable in practice.
- A [tool call](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/mcp/call.rs) launches the same executable as a child. Normal replies hold the JSON as both text and `structuredContent`. Inline images get a separate image block. `sandbox exec` passes through guest text. Global flags such as `--headed` apply to the server, with guest execution as the exception. An unpinned server [adopts its own session](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/src/mcp/bound_session.rs) and attempts to end it on shutdown. CLI callers pass the [session ID](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/sessions.mdx) to later processes themselves.
- [Antigravity's MCP guide](https://antigravity.google/docs/mcp.md) describes lazy loading by default. It lists names and stores schemas on disk. An eager override or a failed schema cache write can change that. A server returning two representations does not establish that a host puts both in the model input.
- The [embedded skills](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/skills.rs) are desktop, Windows, macOS, Linux and FFI. `platform` selects the local OS. [Codex in BASE](../../../../docs-harness/DESKTOP-CONTROL.md) reads desktop and platform once per relevant session. The terminal Claude Code route reads desktop. [Upstream](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/skills.mdx) also supports separate static copies.
- For the source-size check on 2026-12-30, I decoded the two tagged UTF-8 files without newline conversion and counted Unicode code points including final LF. The counts exclude JSON wrappers.

| Tag | Core guide, characters | Windows guide, characters | Combined |
| --- | ---: | ---: | ---: |
| 1.3.1 | [9,847](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop/SKILL.md) | [8,510](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop-windows/SKILL.md) | 18,357 |
| 1.4.0 | [16,091](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop/SKILL.md) | [8,299](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop-windows/SKILL.md) | 24,390 |
| 1.4.1 | [20,154](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop/SKILL.md) | [12,529](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop-windows/SKILL.md) | 32,683 |

- The separate [FFI release](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/ffi/index.mdx) exposes `agent_desktop_ffi.dll` on Windows, with [ABI major 7](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/ffi/include/agent_desktop.h). JSON functions use the same core and state store as the CLI. `ad_snapshot` lacks CLI window-ID targeting, skeleton mode and root drilling.

### Inferences

- The two source guides grew by 78.0% in characters between the endpoint tags. This warrants measuring a first task and a later task separately. A host that has already read the guides can reuse the session context as its rules allow.
- Compare one MCP text payload with the same CLI result before examining the complete transport. Use the actual host count to assess what the model received.

### Gaps

- A registry version, file count, or `tools/list` response cannot establish the effective loading mode of each installed host. No inference about OpenCode desktop support follows just from the existence of an MCP endpoint.

## 3. Which Windows behaviors affect an upgrade?

### Takeaway

The existing focus check is the main compatibility issue. A headless invocation of `focus-window` in the candidate fails its policy check before it can inspect the window. A passive read can establish whether the target already has focus.

### Cited Findings

- The [Windows guide](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/platforms/windows.mdx) requires a signed-in interactive desktop on Windows 10 1809+ or Server 2019+, x64 or ARM64. Integrity levels can prevent input. The [enumeration retry](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/window/desktop_attach.rs) runs only after a failed enumeration and can itself fail. A sandbox failure on one host is insufficient to predict every shell.
- The [BASE Codex route](../../../../docs-harness/DESKTOP-CONTROL.md#codex-on-windows) calls `focus-window` to verify the foreground. Compare [1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/crates/core/src/commands/focus_window.rs) with [1.4.1](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/focus_window.rs). The latter requires `FocusSteal` before the already-focused check. [Window enumeration](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/window/window_ops.rs) records the foreground state. [WindowInfo](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/system/window_info.rs) flattens it into `data[].is_focused` in [list-windows](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/commands/list_windows.rs).
- The [release](https://github.com/vercel-labs/agent-desktop/releases/tag/v1.4.1) ships headless `type` for native edit controls or an empty, readable and writable value, plus window-relative `mouse-click`. [Windows](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/platforms/windows.mdx) still requires headed input for screen coordinates, clipboard writes and restoring a minimized window. The [input guide](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/headed-mode.mdx) says that allowing headed input does not force it or remove all other guards.

### Inferences

- An upgrade proposal should separate checking foreground from changing it. Match the target ID in `list-windows --app <name>` and read `is_focused`. If the task requires actual activation, report an unmet requirement when policy blocks it. Preserve an already verified result and avoid repeating a successful side effect.

### Gaps

- The source identifies a compatibility issue. It does not prove a specific application's activation behavior, the active user's desktop access on another host, or reliability across Windows versions. The upstream Windows page itself reports a source-based review.

## 4. What gets installed, written or transmitted?

### Takeaway

Ordinary Windows CLI use needs no remote model account. Local installation is supported. A separate state root limits snapshot and trace writes, but Windows mutations also share a lock outside it.

### Cited Findings

- [npm metadata](https://registry.npmjs.org/agent-desktop/1.4.1) reports 26 files and 38,576,841 bytes unpacked, Node 18+ and no declared runtime dependencies. The [install guide](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/installation.mdx) documents a local `node_modules/.bin` route, prebuilt platform binaries and no Windows helper. The [release API](https://api.github.com/repos/vercel-labs/agent-desktop/releases/tags/v1.4.1) lists the Windows x64 FFI ZIP at 1,887,436 bytes and the standalone Windows x64 CLI archive at 2,068,172 bytes.
- [Postinstall](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/scripts/postinstall.js) checks the bundled executable against a local sidecar. The fallback fetches the versioned archive and checksum list from GitHub. The [Windows shim helper](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/npm/lib/windows-bin.js) walks ancestor paths and rewrites matching npm launchers for cmd, PowerShell and sh. It does not install skills or edit project rules. The [README](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/README.md) describes separate, opt-in static skills, instruction edits and MCP configuration.
- [State](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/configuration.mdx) defaults to `~/.agent-desktop` and can use an absolute, private `AGENT_DESKTOP_HOME`. Ref maps, sessions and traces can hold UI content. On Windows the [lock root](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/interaction_lease/directory.rs) and [lock path](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/windows/src/system/interaction_lease/mod.rs) resolve to `<Windows drive>\ProgramData\agent-desktop\<SID>\interaction.lock` independently of that variable. CLI and FFI mutations share the lock.
- [PR #864](https://github.com/vercel-labs/agent-desktop/pull/864) removed `jev-desktop`. The replacement [decision-model example](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/decision-models.mdx) optionally sends the goal, candidate labels and history from a separate caller to its chosen endpoint. The bundled command set does not require that integration. Optional [CDP code](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/crates/core/src/system/cdp_endpoint.rs) probes a loopback HTTP endpoint. The source therefore contradicts a literal reading of the [skill's claim](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/skills/agent-desktop/SKILL.md) that it never talks to the port.
- The [local sandbox provider](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/sandboxes/index.mdx) targets macOS. [Docker](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/guides/docker-container.mdx) needs its own Linux desktop image and runtime. [Vercel Sandbox](https://github.com/vercel-labs/agent-desktop/blob/e00ed7ab4b53e5dbbe2a01600783b33ca97fbd29/apps/docs/content/docs/sandboxes/vercel-sandbox.mdx) uses a separate SDK, project, token and image. These environments control their guest desktops.

### Inferences

- Use an isolated prefix and private state directory for trials. Preserve shared locks, keep UI data out of reports and inspect a launcher before replacing an existing global command. Avoid opening a debugging port or sending UI data to an external service unless authorized.
- A standalone CLI adds no mandatory hook or session-start interception. Any change to BASE instructions, host settings or skill installation is a separate [authorized operation](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).

### Gaps

- This source review does not include packet capture or filesystem tracing. It cannot establish the behavior of every host, launched app, installer or optional service. The [trial log](trial.md) identifies the exercised subset and residual writes.

---

<details>
<summary>Historical source review, 2026-12-06 · v1.4.0 and then-current HEAD</summary>

Read 2026-12-06. Version read: npm `agent-desktop@1.4.0` = tag `v1.4.0` = commit `43d839c` (2026-11-30). HEAD `0cb38a8` (2026-12-04) is 47 commits later and is cited only where it changes a finding. Sources: a `git clone` in the session scratch folder, the npm registry, unpkg, and the docs source in `apps/docs/` (served at agent-browser.dev/desktop). No code from the target was installed or run.

## What it is and how the loop works

### Takeaway

agent-desktop is a Rust CLI that reads native desktop apps through the OS accessibility API and acts on elements by ref. On Windows it uses UI Automation (UIA). The agent runs an observe → act → verify loop: `snapshot` gives refs bound to one snapshot id, an action acts on a ref, and a second read (`snapshot`, `get`, `wait`) checks the result. Every command prints one JSON envelope.

### Cited Findings

- **Tagline and scope**: README calls it "Computer use for AI agents" over the accessibility tree, headless by default, for macOS, Windows and Linux. — [README v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/README.md)
- **Platform split**: a core crate holds commands and a `PlatformAdapter` trait; per-OS crates implement it (Windows UIA, macOS AX, Linux AT-SPI). — [repo tree v1.4.0](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/crates)
- **Windows page**: "agent-desktop reads Windows apps through UI Automation (UIA)". The page also says its Windows behavior "was not run for these docs"; it was checked against the adapter, its tests and the Windows skill. — [windows.mdx v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Refs**: a ref has the form `@<snapshot_id>:eN`; a bare `@eN` is refused (error example in the JSON docs). A `--root` drill adds refs to the same snapshot id. `STALE_REF` means the element is gone ("Observe again"); `AMBIGUOUS_TARGET` means several matches or an unproven identity, and re-snapshotting identical twins gives the same refusal. — [json-output.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/json-output.mdx); [skills/agent-desktop/SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop/SKILL.md); [v1.3.1 SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/skills/agent-desktop/SKILL.md)
- **Envelope**: contract version 2.7 with fields `version`, `ok`, `command`, `data` or `error`. A ref action adds `data.disposition` with `delivery` and `retry`. On success `delivery` is `delivered_verified`, `delivered_unverified` or `not_delivered`; errors can carry `delivery_uncertain`, and the v1.4.0 skill also names `unknown`. `retry` is `safe` or `unsafe`. — [json-output.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/json-output.mdx)

### Inferences

- The disposition field is the most reusable idea here: it tells the agent whether a retry can double an action. Claude's own browser and computer-use tools return no such field.

### Gaps

- The loop was not run on this machine for this study (read-only brief).

## Integration layers: CLI, MCP, C FFI, skills

### Takeaway

One binary serves three layers. The CLI is the base. `agent-desktop mcp` serves every leaf command as one MCP tool over stdio, 75 tools in all. A C FFI library ships as separate release tarballs. Version-matched skills are compiled into the binary and printed by `skills get`.

### Cited Findings

- **Command count**: `enum Commands` has 61 top-level commands. Five of them are groups (skills 3, session 4, cursor-overlay 2, trace 2, sandbox 8 = 19 leaves). 56 plain + 19 leaves = **75 MCP tools**, counted from source at v1.3.1, v1.4.0 and HEAD (same count). README says "61 command names, 57 operational": `key-down`, `key-up`, `mouse-down`, `mouse-up` refuse to run. — [src/cli/mod.rs v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/cli/mod.rs); [README](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/README.md)
- **MCP catalog**: tools come from the clap tree, leaves only; name `desktop_` + path joined by `_`; description `agent-desktop {path}: {about}`; each schema sets `additionalProperties: false`. Global flags, hidden args and the `stdin` id are not exposed. — [src/mcp/catalog.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/catalog.rs)
- **Global flags are per process**: `--session`, `--agent-id`, `--headed`, `--wait-for` and `--trace` are copied from the `mcp` command line to every call (`forwarded_globals`). A tool call cannot set them. The MCP guide says the same: a tool cannot set `--headed`. — [src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs); [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- **MCP limits**: 8 concurrent calls, 4 MiB message cap, server `instructions` string of 1,108 chars, `tools/list` with a TTL of 86,400,000 ms. — [src/mcp/mod.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/mod.rs)
- **Result shape**: each tool result carries the envelope twice, as a text block and as `structuredContent`; an inline screenshot becomes an image block. — [src/mcp/call.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/src/mcp/call.rs)
- **MCP security advice**: the guide says to treat the server "like a shell for the signed-in user"; `desktop_launch` starts any program on PATH. — [guides/mcp.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/guides/mcp.mdx)
- **Skills**: `skills get` accepts `desktop`, `platform` (current OS), `windows` or `agent-desktop-windows`, `macos`, `linux`, `ffi`, `jev`. Sizes at v1.4.0: agent-desktop 16,091 chars, agent-desktop-windows 8,299, ffi 12,021 (+ about 32.7k of refs), jev-desktop 16,279; the skills folder totals 102,481 chars. — [crates/core/src/commands/skills.rs](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/crates/core/src/commands/skills.rs); [skills/](https://github.com/vercel-labs/agent-desktop/tree/v1.4.0/skills)
- **Skill rule on headed mode**: the main skill says never to add `--headed` unless the user asks; the Windows skill says "Never retry a refusal headed". — [skills/agent-desktop/SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop/SKILL.md); [skills/agent-desktop-windows/SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop-windows/SKILL.md)

### Inferences

- MCP and CLI differ on one point that matters for safety: the CLI can add `--headed` to one command, while an MCP server is either headless for every call or headed for every call. Open PR [#746](https://github.com/vercel-labs/agent-desktop/pull/746) (MCP compact mode and per-call headed opt-in) would change this; it is not merged.

### Gaps

- The C FFI was not read beyond its skill and release assets.

## Windows behavior: headless, headed, sessions, UIPI, surfaces, hotkeys

### Takeaway

Headless is the default and never moves the user's foreground. Routes that need real input or focus return `POLICY_DENIED` unless `--headed` is set. v1.4.0 moved several routes from headless to headed. The binary must run in the signed-in user's interactive desktop, and UIPI blocks input to elevated apps.

### Cited Findings

- **Requirements**: Windows 10 1809+ or Server 2019+, x64 or ARM64, the signed-in user's interactive desktop. Session 0, Server Core, the secure desktop, a locked desktop and another user's session are not supported. — [windows.mdx v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Interactive desktop check (HEAD only)**: PR [#786](https://github.com/vercel-labs/agent-desktop/pull/786) (2026-12-02, after v1.4.0) adds `desktop_attach.rs`. It retries window enumeration after attaching to the `Default` desktop and reports `window_station`, `desktop`, `session_id` and Win32 codes, with the advice to run in `WinSta0\Default`. It follows issue [#562](https://github.com/vercel-labs/agent-desktop/issues/562) ("EnumWindows fails in Codex sandbox but works in PowerShell", closed 2026-12-03). — [desktop_attach.rs at HEAD](https://github.com/vercel-labs/agent-desktop/blob/0cb38a8aa9f52837420cd891da51698d7fea81e4/crates/windows/src/system/window/desktop_attach.rs)
- **UIPI**: an app at the terminal's integrity level needs no grant; `permissions` reports `accessibility: granted` and `automation: not_required`. Input to a higher-integrity app fails with `PERM_DENIED` and `E_ACCESSDENIED`. Elevated runs need a separate `AGENT_DESKTOP_HOME`. — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Headed table, v1.4.0**: needs `--headed`: `right-click`, `type`, `focus`; `double-click`, `triple-click`, `hover`, `drag`, `mouse-click`, `mouse-move`, `mouse-wheel`; unscoped `press`, and a scoped `press --app` to an app that is not frontmost; `focus-window`; `clipboard-set`, `clipboard-clear`; listing notifications while the Action Center is closed, and every dismiss or action; `open-system-surface`. Headless `expand` on a combo box or menu and headless `restore` of a minimized window return `POLICY_DENIED`. Held input (`key-down`, `key-up`, `mouse-down`, `mouse-up`) fails closed in any mode. — [windows.mdx v1.4.0](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **What changed from v1.3.1**: in v1.3.1, `focus-window`, `clipboard-set`, `clipboard-clear`, unscoped `press` and `restore` were headless, and a minimized window was fixed by "Run `restore --app IMAGE`". — [windows.mdx v1.3.1](https://github.com/vercel-labs/agent-desktop/blob/v1.3.1/apps/docs/content/docs/platforms/windows.mdx)
- **Headless `type` (HEAD only)**: PR [#804](https://github.com/vercel-labs/agent-desktop/pull/804) (2026-12-03) lets headless `type` write into native Edit/RichEdit controls and empty writable fields; a non-empty field without a native edit still needs `--headed`. Not in a release on 2026-12-06. — [PR #804](https://github.com/vercel-labs/agent-desktop/pull/804)
- **Surfaces**: `window`, `focused`, `sheet`, `menu`, `start-menu`, `taskbar`, `system-tray`, `system-tray-overflow`, `action-center`; no `menubar`; `quick-settings` returns `INVALID_ARGS` naming `action-center`. The menu detector does not cover WinUI 3 / MSIX menus. — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Hotkeys**: `alt+f4`, `win+l`, `win+d`, `alt+tab`, `win+r`, `win+x`, `win+e`, `ctrl+shift+esc` and their supersets are refused without `--force`; `ctrl+alt+delete` cannot be synthesized; `cmd` and `meta` map to the Windows key. — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Chromium**: Chromium 138+ gives a thin first tree for 10–25 s; use `--timeout-ms 30000`. — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Unsigned binary**: "The binary is unsigned." SmartScreen can warn on a browser download, antivirus can quarantine it, and Smart App Control on a clean Windows 11 install blocks it. Issue [#691](https://github.com/vercel-labs/agent-desktop/issues/691) (open, 2026-11-15) reports Smart App Control blocking the v1.3.1 exe. — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)
- **Sandbox**: the Windows skill says sandboxes are not available on Windows yet. — [agent-desktop-windows SKILL.md](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/skills/agent-desktop-windows/SKILL.md)

### Inferences

- Release churn changes the headed/headless line between minor versions (v1.3.1 → v1.4.0 → HEAD). A Harness rule that names exact commands would go stale within weeks; a rule that says "headless only, never retry a refusal headed" would not.

### Gaps

- None of the Windows behavior was run here; the docs page itself says it was not run either.

## What the npm package installs and writes

### Takeaway

The npm package bundles prebuilt binaries for every OS. Its postinstall script checks the bundled binary's hash, rewrites npm shims on Windows, and only downloads from GitHub releases when the hash does not match.

### Cited Findings

- **Package**: `agent-desktop@1.4.0`, published 2026-12-01T01:33:07Z, Apache-2.0, 26 files, 32,805,038 bytes unpacked, `postinstall: node scripts/postinstall.js`, npm attestations present. It bundles `bin/agent-desktop-win32-x64.exe` (4,177,920 B) and `bin/agent-desktop-win32-arm64.exe` (3,632,128 B), each with a `.sha256` file. — [npm registry](https://registry.npmjs.org/agent-desktop); [unpkg file list](https://unpkg.com/agent-desktop@1.4.0/?meta)
- **Postinstall**: skips when `AGENT_DESKTOP_SKIP_DOWNLOAD=1`. If the bundled binary matches its `.sha256`, it links the bin entry and prints `npx skills add https://github.com/vercel-labs/agent-desktop --skill ...`. Otherwise it downloads the release tarball and `checksums.txt` from GitHub releases with curl (checksum from the same origin) and validates tar entries. — [npm/scripts/postinstall.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/scripts/postinstall.js)
- **Write outside the package**: on Windows, `linkBinEntry` calls `lib/windows-bin.js`, which walks ancestor folders and rewrites `agent-desktop.cmd` and `agent-desktop.ps1` shims so they call the native exe directly. — [npm/lib/windows-bin.js](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/npm/lib/windows-bin.js)
- **Local state**: state lives under a state root that `AGENT_DESKTOP_HOME` overrides (sessions, traces). — [windows.mdx](https://github.com/vercel-labs/agent-desktop/blob/v1.4.0/apps/docs/content/docs/platforms/windows.mdx)

### Inferences

- The skill install prompt points at `npx skills add`, which writes skill files into an agent's skill folder. In this Harness that write would bypass `improve-harness`.

### Gaps

- The exact skill folder that `npx skills add` writes for each host was not traced.

</details>
