# Vibe Check MCP host discovery and installer trial

**Takeaway.** On Windows, Codex, Claude Code and OpenCode connected to the local build. Codex also completed a tool call. Antigravity registered the command. Its list output alone cannot confirm a connection. The upstream Claude Code installer wrote a file the installed CLI did not discover. Use host-native configuration with a pinned local build for an isolated pilot.

All measurements below are local observations on **2026-12-31** (UTC+7). Timings use Python `perf_counter` wall seconds and include process startup unless marked RPC. These are individual observations, not averages. Target [PV-Bhat/vibe-check-mcp-server at ed8452f](https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1) reported version 2.9.0. The trial workspace was the Harness copy at `27d9e6ec26fa899ad9417faa7c1c668680f5b6c1`. Node was v24.18.0.

## 1. Which hosts can discover and invoke the server alongside Harness skills?

### Cited findings

The evidence below comes from each installed CLI and the local [stdio entry point](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts). In commands, `CLI` stands for the absolute path to the built `up/build/cli/index.js` under the temporary trial root. Use the trial Harness copy as working directory. The copy contained 65 direct `.agents/skills/*/SKILL.md` entries and 65 under `.claude/skills`. Its project `.mcp.json` already named Blender. No Vibe Check skill directory or matching MCP name occupied the trial name.

- **Codex CLI 0.180.0.** `codex mcp add vibe-check-mcp -- node CLI start --stdio` took 0.164 s. `codex mcp list --json` took 0.073 s and showed enabled stdio. In the temporary `CODEX_HOME/config.toml`, mark only the trial project trusted, disable analytics and feedback, and select a custom `offline_test` provider with `wire_api = "responses"` and a non-serving loopback base URL. Inspect the protocol using `codex app-server generate-json-schema --out <temporary-schema> --experimental`. Start `codex app-server --listen stdio://`. Send `initialize` with experimental API enabled, then `initialized`, `skills/list` with the trial directory and forceReload, and `mcpServerStatus/list` with serverName `vibe-check-mcp`. First run took 0.934 s. It returned 71 skills in total, 65 from this project, no skill errors and five tools. On repeat, `thread/start` created an ephemeral read-only thread with the same local provider, no provider fallback and no search MCP. The scoped status RPC took 0.431 s. It returned `vibe_check`, `vibe_learn`, `update_constitution`, `reset_constitution` and `check_constitution`. The `mcpServer/tool/call` RPC for `check_constitution` with `sessionId=vc-host-isolation` took 0.007 s and returned `{"rules":[]}`. Total repeat 1.246 s. No model turn was sent.
- **Claude Code 2.1.358.** Copy the adapter's generated `claude_code_config.json` into the temporary `%APPDATA%/Claude`. `claude mcp list` took 0.388 s and listed only Blender, pending approval. `claude mcp add --scope local vibe-check-mcp -- node CLI start --stdio` took 0.172 s and wrote the trial project's entry to `%CLAUDE_CONFIG_DIR%/.claude.json`. `claude mcp get vibe-check-mcp` took 1.139 s and reported Connected. Its local log recorded 878 ms for stdio connection, server version 2.9.0, tool support, protocol 2025-11-25 and a clean close. Blender remained unapproved.
- **OpenCode 2.0.26.** `opencode debug paths` confirmed temporary paths. Use `%XDG_CONFIG_HOME%/opencode/opencode.json` with `{"update":"disable","mcp":{"servers":{"vibe-check-mcp":{"type":"local","command":["node","CLI","start","--stdio"],"disabled":false}}},"skills":["<trial-harness>/.agents/skills"]}`. Substitute absolute paths. `opencode api --standalone GET /api/config` confirmed the entry. One-shot `GET /api/mcp` returned an empty list in 1.305 s. To distinguish startup delay from failure, use `opencode serve --hostname 127.0.0.1 --port <free-port>` with a fresh random local-only server password. Authenticate to this new loopback server using its temporary Basic credentials and poll `GET /api/mcp` and `GET /api/skill` with the URL-encoded trial path in `location[directory]`. The same process returned empty at 1.046 s, pending at 1.489 s and connected at 2.525 s. The log confirmed `mcp connected` with `tools=5`. The 80 skill names included all 65 Harness directory names. The process was stopped at 2.562 s. Initial retries included an unsupported `--standalone` flag for `mcp list`, a managed-service diagnostic timeout due to an occupied local port, and HTTP 401 before temporary local authentication. No existing service was reconfigured.
- **Antigravity CLI 1.6.4.** Seed a disabled marker in the temporary `~/.gemini/config/mcp_config.json`. Verify that `agy mcp list` shows the marker (0.266 s). `agy mcp add vibe-check-mcp -- node CLI start --stdio` took 0.433 s. `agy mcp list` took 0.403 s and showed both the disabled marker and enabled Vibe Check command. The server home was absent. This verifies registration only.

### Inferences

The tools coexist with the observed Codex and OpenCode skill inventories. No server hook changed the mandatory Harness startup sequence. There is no evidence here that a model autonomously invokes Vibe Check or follows its advice. A future pilot should measure voluntary invocation and corrected decisions separately.

### Gaps

No real user settings, credentials, provider prompts, hosted models, external accounts or global installs were needed. The trial used separate child environments with a system-variable allowlist, new HOME, USERPROFILE, APPDATA, LOCALAPPDATA, temporary paths, XDG directories, CODEX_HOME, CLAUDE_CONFIG_DIR and OPENCODE_TEST_HOME. It disabled updates and telemetry where supported and set proxy variables to a non-serving loopback address, except localhost. This was process-level isolation, not a packet capture. No provider credentials were inherited. No Claude Code or Antigravity model session ran. Skill inventory in those two hosts and Antigravity's in-host handshake remain unverified. The OpenCode run explicitly supplied the skill path. A future Antigravity check needs a session that exposes callable tools.

## 2. What does the installer actually write?

### Cited findings

Inspect the [installer](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts), [environment handling](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts), [Claude Code path](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/claude-code.ts) and [merge logic](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/shared.ts). Run the following inside a separate, empty disposable home, also used as working directory. No installer-generated npx command was executed.

1. `node CLI --list-clients` listed five clients in 0.525 s. `node CLI doctor` confirmed the Node version and no home or project .env in 0.348 s. `node CLI doctor --http` found local port 2091 free in 0.307 s. `node CLI start --stdio --dry-run` resolved stdio in 0.272 s.
2. Run `node CLI install --client NAME --non-interactive --stdio`. The five supported clients exited 0 and wrote no files with no keys. The two Claude clients requested ANTHROPIC_API_KEY. The others required a recognized provider key. The names `codex`, `opencode`, `agy` and `antigravity` each returned unsupported client and exit 1.
3. In this installer-only working directory, create a disposable .env containing a nonfunctional string with the required Anthropic prefix. No external call is required for its prefix check. Missing default files led to manual snippets and no configuration write. For each client, seed its path with a JSON object containing an unrelated top-level field and an existing server. Repeat the install with `--dry-run`, apply, and repeat. Compare hashes and parse the results.

| Client | Seeded path under the temporary profile | No key (s) | Missing (s) | Dry (s) | Apply (s) | Repeat (s) |
|---|---|---:|---:|---:|---:|---:|
| claude | AppData/Roaming/Claude/claude_desktop_config.json | 0.190 | 0.207 | 0.212 | 0.217 | 0.194 |
| claude-code | AppData/Roaming/Claude/claude_code_config.json | 0.178 | 0.186 | 0.198 | 0.200 | 0.209 |
| cursor | .cursor/mcp.json | 0.184 | 0.170 | 0.189 | 0.186 | 0.177 |
| windsurf | .codeium/windsurf/mcp_config.json | 0.198 | 0.179 | 0.179 | 0.193 | 0.181 |
| vscode | .vscode/mcp.json in working directory | 0.187 | 0.181 | 0.189 | 0.201 | 0.216 |

All five dry runs left the seeded files intact. Each apply preserved siblings and made a byte-identical timestamped backup. Each repeat left both configuration and backup hashes unchanged. The server name was `vibe-check-mcp`. The generated command was the unversioned `npx -y @pv-bhat/vibe-check-mcp start --stdio` with an empty environment map and `managedBy: vibe-check-mcp-cli`. VS Code used `servers`. Other clients used `mcpServers`.

- An unmanaged entry with the same name in an explicit Claude Code `--config` file triggered a warning, exit 0 and no change or backup (0.247 s). Cursor rejected an array instead of a JSON object with exit 1 and no modification (0.228 s). Cursor created an explicitly specified missing path (0.212 s).
- Repeat with `--http --port 2191` instead of `--stdio`. Windsurf wrote `serverUrl` (0.189 s). VS Code wrote `url` and honored `--dev-watch --dev-debug node` (0.323 s). Both emitted `http://127.0.0.1:2191` without the server's documented [POST /mcp route](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts).

### Inferences

A zero exit code alone cannot establish installation. Verify the exact host entry and an actual handshake. Prefer a pinned local command for reproducibility. For HTTP clients, verify the final request path before using a generated entry.

### Gaps

These fixture checks cover files and merge behavior. Claude Desktop, Cursor, VS Code and Windsurf were not launched. Their URL handling and the unversioned package resolution are unverified. The artificial provider string established only the local installer branch. It supplied no provider authentication.
