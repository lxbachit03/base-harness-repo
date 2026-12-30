# Browser tools in Base Harness

Read 2026-12-31 (UTC+07). All undated measurements and documentation checks below use that date. Sources include [Base 8e613c9][base], [Claude Desktop][pane], [Claude Code 2.1.358][cc], [Claude in Chrome][chrome], [Playwright CLI 0.1.27][cli-pkg] and [Playwright MCP 0.0.88][mcp-pkg].

## 1. What does this checkout already provide?

### Takeaway

The Harness already assigns browser work by host. The text-first workflow and Antigravity's CLI route are implemented. Recommending either as new work would duplicate existing guidance.

### Cited Findings

- **Repository size.** On a clean index at [8e613c9][base], `git ls-files -z` returned **4,490** paths. Reproduce the inventory after a revision change with `git ls-tree -r --name-only -z 8e613c9`. The table groups each path by `pathlib.PurePosixPath(path).suffix.lower()`. Single-dot names such as `.gitignore` have no suffix.

| Tracked file types at [8e613c9][base] | Count per type |
|---|---:|
| md | 1,946 |
| json | 559 |
| mjs | 467 |
| html | 390 |
| py | 147 |
| png | 143 |
| woff2 | 119 |
| yaml | 106 |
| jsonl | 73 |
| No suffix | 65 |
| diff | 61 |
| tsx | 60 |
| txt | 51 |
| cjs, mp3 | 38 each |
| sh | 33 |
| ts | 30 |
| css | 24 |
| js | 22 |
| cs | 19 |
| ps1 | 12 |
| patch | 11 |
| log | 10 |
| csv, tla | 9 each |
| cfg, smt2, svg, v | 6 each |
| csproj | 5 |
| lean, mp4, webp | 3 each |
| dockerfile, jpg, ml | 2 each |
| pdf, pptx, proj, wav | 1 each |

- **Skills.** Filtering `git ls-files -s` by exact basename `SKILL.md` gave **130** entries. The [agents tree](../../../../.agents/skills/) and [Claude tree](../../../../.claude/skills/) each contain **65**. All corresponding skill entry files have matching Git blob IDs. Neither tree has a `playwright-cli` entry. The tracked [MCP configuration](../../../../.mcp.json) lists Blender alone.
- **Existing behavior.** [#096](../../../../harness-improvements/1123-browser-screenshot-scale.md) and [#097](../../../../harness-improvements/1123-browser-observe-text-first.md) record the 2026-11-23 changes. The [Claude skill][claude] starts with text or search, filters the tree, acts by reference and takes one observation per batch. If a visual check needs a screenshot, it takes that at `scale: 0.5` before the first tree read. The historical fresh-tab failure was an empty tree at a zero-size viewport.
- **Verification.** [Desktop control](../../../../.agents/skills/desktop-control/SKILL.md) delegates tool selection to the [host table][routes]. It requires a fresh observation of the outcome and closes only temporary resources created for the task.

### Inferences

- **Inference.** Compare new tools to the current workflow. In the [2026-11-23 replay][replay], the final wording eliminated empty reads in both attempts on one page. That small sample supports a check for regressions.

### Gaps

- A tracked skill count cannot tell us which skills a running host exposes. User-level MCP entries and live connections lie outside the Git inventory.

## 2. Where does each tool fit?

### Takeaway

Choose the browser identity and evidence the task needs. A separate Desktop profile can sign in independently. Claude in Chrome adds access to an existing signed-in browser.

### Cited Findings

| Host | Accepted route and available alternative |
|---|---|
| Claude Code | The [host table][routes] and [Claude skill][claude] prefer the built-in browser where exposed. Chrome requires a user request. The [Desktop guide][pane] documents separate cookies, popup sign-in and site permissions. SSH sessions lack pane automation. [Claude in Chrome][chrome] shares login state and requires compatible authentication. |
| Codex on Windows | Follow the requested browser route. For local or in-app work, the [Codex skill](../../../../.agents/skills/utilizing-tools-codex/SKILL.md) points to browser control. An explicit `agent-desktop` request selects the direct Windows CLI under the [host table][routes]. |
| OpenCode | The [OpenCode skill](../../../../.agents/skills/utilizing-tools-opencode/SKILL.md) distinguishes web retrieval, authorized shell commands and exposed MCP tools. The [host table][routes] has no OpenCode browser row. |
| Antigravity | [#098](../../../../harness-improvements/1124-agy-browser-playwright-cli.md) tested CLI **0.1.25** with Edge on 2026-11-24. The [agy skill](../../../../.agents/skills/utilizing-tools-agy/SKILL.md) reads the package guide on demand, keeps output outside the repository and runs a complete named session in one shell. [#130](../../../../harness-improvements/1207-desktop-control-routing.md) records that choice. |

- **Alternatives.** [CLI][cli] offers named sessions, snapshots, network mocking and traces through a shell. [MCP][mcp] exposes structured browser tools and gives configuration examples for all four hosts. Both can explicitly attach to a browser by extension. In fresh sessions the CLI defaults to an in-memory profile. MCP defaults to a persistent one and supports `--isolated`.
- **Version scope.** [2.1.358][cc] identifies Claude Code. The [integration guide][chrome] separately requires extension **1.0.36** or newer and lists Edge and Brave. The [Desktop guide][pane] describes the pane separately.

### Inferences

- **Inference.** Keep host routing intact. Consider a CLI run for repeatable traces or network fixtures. Consider MCP for an iterative task only if the client exposes it and its structured observations improve correctness or total task cost.

### Gaps

- Documentation cannot prove local browser connectivity, installation, or support for every client version. The older Antigravity replay does not validate the new release. This note contains no live UI runs.

## 3. What would integration change?

### Takeaway

The current routes need no new startup instructions. A CLI guide read has a measurable cost. Enabling browser tools permanently adds a different cost that depends on the client.

### Cited Findings

- **Authority and writes.** [#009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) governs installs, settings, credentials and Harness changes. [#094](../../../../harness-improvements/1123-code-graph-skill.md) records a Graphify decision. The [CLI installer][install] creates `.playwright/`, tries to append an output exclusion to `.gitignore` at a Git root and checks for a browser. The [skill copier][copy] can write under `.claude/skills` or `.agents/skills` in the project or home directory. [MCP setup][mcp] requires host configuration. [Chrome][chrome] uses native messaging registration on Windows. [Desktop][pane] can use `.claude/launch.json` for preview servers.
- **Retrieval.** The [startup sequence](../../../../docs-harness/INDEX.md) precedes UI work. No reviewed setup step in the [CLI][cli], [MCP][mcp], [pane][pane] or [Chrome][chrome] guides requires replacing `Read`, `Grep`, `AGENTS.md`, `CLAUDE.md` or a startup hook.
- **Context.** A full read of the [bundled CLI skill][skill] measured **17,726 UTF-8 bytes**, **17,720 characters** and **4,277 text tokens**. The installed trial copy matched Microsoft's source byte for byte. Reproduce with `len(tiktoken.get_encoding("o200k_base").encode(raw.decode("utf-8")))` using [tiktoken 0.14.0](https://pypi.org/project/tiktoken/0.14.0/). This measures one optional read. [Anthropic][chrome] warns that enabling Chrome by default keeps browser tools and instructions loaded. [Microsoft's CLI savings claim][cli] is self-reported.
- **Data and governance.** The [CLI][cli] and [MCP][mcp] can retain artifacts and reach external origins. [Chrome][chrome] can act through an existing account. Microsoft declares Apache-2.0, Node **≥20** and the same `playwright` and `playwright-core` dependencies at **1.67.0-alpha-2026-12-17** in the [CLI manifest][cli-pkg] and [MCP manifest][mcp-pkg]. [Claude Code][cc] refers to Anthropic's license.

### Inferences

- **Inference.** Preserve on-demand access. Read the packaged skill outside the checkout where the host guide requires it. This forgoes automatic project discovery. Pin reviewed packages, use disposable profiles for test data and keep logs and saved state outside Git. Enable a personal profile only for the authorized task.
- **Inference.** Compare identical tasks with fresh profiles, then repeat with a warm session. Record verified outcomes, retries, whole-session usage, tool definitions actually loaded, guide reads and elapsed time separately.

### Gaps

- The tokenizer gives a proxy for text length. Claude billing remains unknown. Installed extensions, server configuration and raw schema sizes cannot establish per-session charges. A matched client trial would resolve those differences.

[base]: ../../../../
[routes]: ../../../../docs-harness/DESKTOP-CONTROL.md
[claude]: ../../../../.agents/skills/utilizing-tools-claude/SKILL.md
[replay]: ../../../../harness-improvements/1123-browser-observe-text-first.md
[pane]: https://code.claude.com/docs/en/desktop
[chrome]: https://code.claude.com/docs/en/chrome
[cc]: https://registry.npmjs.org/@anthropic-ai/claude-code/2.1.358
[cli-pkg]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/package.json
[mcp-pkg]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/package.json
[cli]: https://github.com/microsoft/playwright-cli/blob/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/README.md
[mcp]: https://github.com/microsoft/playwright-mcp/blob/8725bb0ab6791d126c60561ba9c78b2782fe7779/README.md
[install]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/cli-daemon/program.ts#L90-L143
[copy]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/utils/installSkills.ts#L30-L44
[skill]: https://github.com/microsoft/playwright/blob/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/skills/playwright-cli/SKILL.md
