# Playwright CLI and MCP (microsoft/playwright-cli and microsoft/playwright-mcp) for browser agents

Read on 2026-12-31 in Vietnam. All measurements and source observations use that date. Release dates use UTC. Sources include [CLI 0.1.27][cli], [MCP 0.0.88][mcp] and the [shared engine][engine]. This is a source review. No packages were installed or run for this note.

## 1. What does each interface expose?

### Takeaway

Both clients keep a browser session alive across actions. The CLI uses shell commands and an optional skill. MCP exposes a filtered set of structured tools to a client. Neither interface needs the other package installed.

### Cited Findings

- Both Microsoft packages require Node.js 20 or newer. The executables are `playwright-cli` and `playwright-mcp`. Each depends directly on `playwright` and `playwright-core` at `1.67.0-alpha-2026-12-17`. Both engine packages report Git commit `d4b2d941`. [CLI manifest][cli] · [MCP manifest][mcp] · [Playwright registry][pw] · [Core registry][engine]
- The [CLI wrapper][wrapper] starts the core client. The [daemon][daemon] maps commands to tools and keeps a named session behind a local socket. The [MCP wrapper][mwrap] starts a [server][mserver] that uses the same `BrowserBackend`. MCP supports [stdio and HTTP][transport]. The browser starts on the first tool call. The server can list schemas before starting it.
- Both support navigation, forms, tabs, network inspection, browser console output and screenshots. The CLI also exposes storage, request mocking, tracing, video, PDF and a session dashboard. In MCP some features need capability flags. The [MCP tool catalogue][catalog] contains **72** static `browser_` headings. Counting its core and tab groups gives **25**, matching the [default list asserted by upstream tests][caps]. The [filter][filter] removes skill-only tools. Page-provided WebMCP tools can change the list during a session. [CLI commands][commands] · [Server tool discovery][transport]
- The [CLI guide][intro] describes a shell workflow for coding agents, including Claude Code and Copilot. It also documents using `--help` without a skill. The [MCP client guide][hosts] has separate examples for Antigravity, Claude Code, Codex and OpenCode. Registering that server changes client configuration. The [CLI skill][skill] declares Bash command patterns.
- CLI defaults to a headless browser with an in-memory profile. A named session keeps its cookies across commands. A persistent profile is optional. MCP uses a persistent profile by default. On Windows it normally runs headed. Linux without `DISPLAY` defaults to headless. Browser options include Chrome, Edge, Chromium, Firefox and WebKit. Both clients can attach to an existing browser. The CLI extension route covers selected and newly opened tabs. Remote debugging can cover a whole browser. [CLI sessions][sessions] · [Attach modes][attach] · [Runtime defaults][defaults] · [MCP profile][profile] · [Browser options][opts]

### Inferences

- **Inference.** A fair comparison can use the same engine and browser. Match the profile, page, headless setting and session lifetime. A session that reuses a login changes the task.
- **Inference.** A shell command may work across the four hosts even where skill discovery differs. Check each host separately before promising automatic skill loading.

### Gaps

- This review did not run the clients, test host discovery, or measure Windows startup time. The [documented local alternative][local] uses an existing Playwright installation from version 1.59 onward. It may resolve to a different engine build. The schema count describes the upstream default set before a page adds tools.

## 2. What actually enters model context?

### Takeaway

Both interfaces can return a short file link after an action. Both can also put a full accessibility tree inline on request. The question for token cost is which schemas, outputs and file contents the agent actually reads.

### Cited Findings

- The shared [response formatter][response] writes automatic snapshots to YAML files. Text responses can add a revision and a small change summary. A nonempty diff must be smaller than the snapshot and fit the [4,000-character threshold][threshold]. The check uses JavaScript string length. Token counts require a tokenizer. The MCP [test helper][fixture] reads snapshot links back from disk, so a tree in a test assertion does not establish that the server sent it inline.
- Explicit `snapshot` or `browser_snapshot` returns the tree inline unless given a filename. The [unversioned CLI web guide](https://playwright.dev/agent-cli/snapshots) describes a timestamped file for bare `snapshot`. The [pinned README][snap] and [implementation][snapshot] agree on the inline default. CLI `--raw` keeps the result, errors and snapshot or link. CLI `--json` can return a structured tree. MCP can disable automatic snapshots with `--snapshot-mode=none`. [CLI output modes][snap] · [MCP options][opts]
- Both clients support a subtree, depth limit or text search. `find` and `browser_find` search an accessibility snapshot and return matches, ancestor paths and nearby lines. The match count defaults to unlimited. Use `--max-results` or `maxResults` to bound it. [Search implementation][find] · [CLI mapping][mapping] · [Snapshot schema][snapshot]
- The [CLI guide][intro] describes lower token use as an upstream claim. The [MCP server][transport] answers discovery requests with tool schemas. Neither establishes how much a specific host sends to a model, caches or loads on demand.

### Inferences

- **Inference.** Measure setup separately from repeated actions. Include help or skill text, schemas actually loaded, tool arguments, returned text, subsequent file reads and any image processing. Compare identical end states. Report raw response sizes separately from billed tokens.
- **Inference.** A targeted search can reduce returned text on both interfaces. Reopening every snapshot file can erase the saving. Recheck element references after navigation.

### Gaps

- Source code cannot establish the model's billed input, cache use or task success. No universal savings percentage follows from these defaults.

## 3. What can the tools write, persist or send?

### Takeaway

A memory-only browser profile still leaves artifacts and session metadata on disk. CLI workspace setup can also edit Git ignore rules and copy a skill. A shared login or unreviewed script can give either tool more access than a browser-only task needs.

### Cited Findings

- Neither wrapper manifest defines a package install lifecycle hook. The separate CLI `install` command creates `.playwright/` and can append `.playwright-cli/` to the project `.gitignore` when `.git` exists. Without an existing config it checks Chrome and Edge, may install FFmpeg or Chromium and may write a default config. `install --skills` copies to `.claude/skills/playwright-cli` by default. `--skills=agents` targets `.agents/skills/playwright-cli`. Global skill installation uses the home directory and skips project initialization. [CLI manifest][cli] · [MCP manifest][mcp] · [Workspace installer][install] · [Skill copy][copy]
- The [CLI registry][registry] normally uses `%LOCALAPPDATA%/ms-playwright/daemon` on Windows. It keys sessions by a workspace containing `.playwright`, falling back to the package root. [MCP profile creation][mprofile] uses a directory keyed by browser and workspace under the user cache. This resolves conflicting wording in the [option table][opts] that suggests a temporary directory. `--isolated` requests an in-memory profile.
- The [artifact writer][artifacts] normally creates `.playwright-cli/` or `.playwright-mcp/` with a nested `.gitignore`. It can fall back to the temporary directory. Explicit output paths differ from automatic output locations. MCP checks agent-supplied paths against the workspace and output roots by default. CLI file paths bypass that check. The [MCP release notes][mrelease] describe separate HTTP client artifact directories and shared traces.
- The [CLI wrapper][wrapper] may ask the configured npm registry for a version on `open`, `attach`, `list`, `install` or `install-browser`. It caches the check for a day in `cli-update-check.json`. `NO_UPDATE_NOTIFIER` or `CI` skips the check. Sites receive browser requests. Optional remote browser endpoints and HTTP transports change where data travels. The [origin filters][opts] do not cover redirects.
- The [default MCP list][caps] includes [`browser_run_code_unsafe`][unsafe]. CLI [`run-code`][run] maps to the same tool. It executes JavaScript in the server process. Microsoft [warns against using MCP as a security boundary][security].

### Inferences

- **Inference and proposal.** Shared session names may collide outside initialized workspaces. Use distinct names and disposable workspaces. Prefer a clean test account and an isolated MCP context. Keep output outside tracked work and inspect traces before sharing them.
- **Inference and proposal.** Keep server access local, restrict the process with OS controls and review code execution separately. Treat page-provided tools and text as untrusted input. For an offline comparison disable the CLI update check and use local fixtures.
- **Inference.** The reviewed package and setup paths show no changes to `AGENTS.md`, `CLAUDE.md` or session retrieval hooks. Adding a skill or registering a server would still be a separate Harness decision.

### Gaps

- No filesystem or traffic capture was performed. Host logging, cloud processing, browser downloads and cleanup need a controlled runtime check. These proposals were not applied.

## 4. How mature and reproducible are these releases?

### Takeaway

Microsoft publishes both packages frequently and pins the same prerelease engine. The archives match their release commits. The version pins provide a reproducible starting point, while browser versions, host behavior and dependencies still need separate checks.

### Cited Findings

- The [CLI registry history][chistory] starts on 2026-01-26. The [MCP history][mhistory] starts on 2025-03-13. Both published updates on 2026-11-18, 2026-12-10 and 2026-12-17. On the review date npm tagged CLI 0.1.27 and MCP 0.0.88 as latest. Both records list `pavelfeldman`, `yurys`, `dgozman-ms`, `microsoft-oss-releases` and `microsoft1es` as maintainers. [CLI release][crelease] · [MCP release][mrelease]
- The [CLI archive][ctar] and [MCP archive][mtar] matched their registry SHA-512 integrity values. Every regular file matched the corresponding Git blob from shallow clones at the npm `gitHead` values. CLI `d699ce8a` contained **16** packaged files including the skill and **10** reference guides. MCP `8725bb0a` contained **7**. The registry reports unpacked wrapper sizes of **139,259** and **101,195 bytes** respectively, excluding dependencies and browsers. [CLI metadata][cli] · [MCP metadata][mcp]
- [CLI CI][cci] and [MCP CI][mci] define Ubuntu, macOS and Windows test jobs. [CLI integration tests][ctest] cover browser startup and update checks. [MCP capability tests][caps] check discovery and optional tools. MCP also defines Docker tests. These are configured checks. Their results were not independently verified.
- Both wrappers ship identical Apache-2.0 license text. For redistribution, the license calls for a license copy, notices on modified files, relevant source attribution and applicable NOTICE material. [CLI license][cl] · [MCP license][ml] · [Apache terms](https://www.apache.org/licenses/LICENSE-2.0)
- GitHub rate-limited some anonymous API requests. The public [CLI advisories](https://github.com/microsoft/playwright-cli/security/advisories) and [MCP advisories](https://github.com/microsoft/playwright-mcp/security/advisories) pages showed no published repository advisories on the review date. The separate [Playwright package advisory](https://github.com/advisories/GHSA-7mvr-c777-76hp) covers versions below 1.55.1. The pinned engine is outside that range.

### Inferences

- **Inference and proposal.** Pin the scoped packages and browser build for repeat runs. Check release notes and rerun the same task after an engine change. Verify license notices before redistributing copied skills or binaries.
- **Inference and proposal.** An empty repository advisory page cannot establish dependency safety. Check the resolved dependency set against current advisories before deployment.

### Gaps

- The archive comparison covered the wrapper files. It did not reproduce the engine build, verify publisher attestations, audit bundled dependencies, check browser licenses, or establish a support commitment.

[cli]: https://registry.npmjs.org/@playwright%2fcli/0.1.27
[mcp]: https://registry.npmjs.org/@playwright%2fmcp/0.0.88
[pw]: https://registry.npmjs.org/playwright/1.67.0-alpha-2026-12-17
[engine]: https://registry.npmjs.org/playwright-core/1.67.0-alpha-2026-12-17
[chistory]: https://registry.npmjs.org/@playwright%2fcli
[mhistory]: https://registry.npmjs.org/@playwright%2fmcp
[ctar]: https://registry.npmjs.org/@playwright/cli/-/cli-0.1.27.tgz
[mtar]: https://registry.npmjs.org/@playwright/mcp/-/mcp-0.0.88.tgz
[crelease]: https://github.com/microsoft/playwright-cli/releases/tag/v0.1.27
[mrelease]: https://github.com/microsoft/playwright-mcp/releases/tag/v0.0.88
[wrapper]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/playwright-cli.js#L22-L131
[intro]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L5-L53
[skill]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/skills/playwright-cli/SKILL.md#L1-L7
[sessions]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L74-L141
[commands]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L118-L382
[attach]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L383-L446
[local]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L567-L581
[snap]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md#L447-L529
[cci]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/.github/workflows/ci.yml
[ctest]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/tests/integration.spec.ts
[cl]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/LICENSE#L88-L121
[mwrap]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/cli.js
[hosts]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md#L28-L347
[opts]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md#L401-L470
[profile]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md#L471-L524
[security]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md#L897-L899
[catalog]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md#L959-L1742
[caps]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/tests/capabilities.spec.ts#L19-L68
[fixture]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/tests/fixtures.ts
[mci]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/.github/workflows/ci.yml
[ml]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/LICENSE#L88-L121
[daemon]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-daemon/daemon.ts#L73-L170
[mserver]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/mcp/program.ts#L110-L191
[transport]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/utils/mcp/server.ts#L75-L210
[filter]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/tools.ts#L81-L94
[defaults]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/mcp/config.ts#L140-L222
[response]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/response.ts#L295-L352
[threshold]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/response.ts#L52
[snapshot]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/snapshot.ts#L34-L77
[find]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/find.ts#L20-L116
[mapping]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-daemon/commands.ts#L383-L416
[install]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-daemon/program.ts#L90-L166
[copy]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/utils/installSkills.ts#L30-L41
[registry]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-client/registry.ts#L145-L198
[mprofile]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/mcp/browserFactory.ts#L208-L253
[artifacts]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/context.ts#L623-L689
[unsafe]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/runCode.ts#L37-L70
[run]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-daemon/commands.ts#L588-L599
