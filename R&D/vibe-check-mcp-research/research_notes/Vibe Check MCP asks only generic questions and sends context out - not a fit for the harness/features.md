# Vibe Check MCP feature trial on Windows

2026-12-31. Windows, Node v24.18.0, Python subprocess client, MCP protocol 2025-06-18. All paired results and timings list [Git 2.9.0](https://github.com/PV-Bhat/vibe-check-mcp-server/tree/ed8452f2d626011526b0c62f7be7d0a6f67794c1) first and [npm 2.7.6](https://www.npmjs.com/package/@pv-bhat/vibe-check-mcp/v/2.7.6) second. Results cover these installed versions and their resolved dependencies only. Measured wall times in milliseconds include local fixture overhead. These observations do not estimate production performance.

## 1. Can a client use the advertised tools?

### Takeaway

Over stdio, Git returned valid results from five tools. The npm build returned valid results from four. Both HTTP builds failed after the first MCP request. A successful health check missed this failure.

### Cited findings

Each launch used a new or intentionally reused trial home. The child received an allowlisted environment, an empty project folder unless specified and synthetic input only. No live credentials, accounts, product code or external provider calls were used. The fixture asked for a discount on a synthetic YGZ invoice before tax. Its proposed plan rounded each line after tax. The local provider returned numbered markers regardless of plan quality.

Each process ran from its isolated project. Commands below abbreviate the absolute entrypoint path relative to each installed package root.

~~~text
node build/cli/index.js --version
node build/cli/index.js --help
node build/cli/index.js --list-clients
node build/cli/index.js doctor
node build/cli/index.js doctor --http --port <local-port>
node build/cli/index.js start --dry-run
node build/cli/index.js start --stdio --dry-run
node build/cli/index.js start --http --dry-run
node build/cli/index.js start --stdio
~~~

- Version, help and client listing exited 0 in 189/173, 265/166 and 181/178 ms. Doctor reported Node compatible and both environment files absent in 186/161 ms. The HTTP doctor reported the selected port free before launch in 189/177 ms and in use during service in 187/262 ms. Both conditions returned exit 0. The dry runs confirmed default stdio, explicit HTTP port 2091, environment selection of port 2092 and explicit stdio overriding that environment. [CLI](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts#L174-L248)
- The client sent newline-delimited JSON-RPC initialize, notifications/initialized, tools/list and then tools/call. The first catalog-only launches took 867/805 ms to initialize. Both listed the same five names. Git advertised tools. npm also advertised sampling. Missing required inputs produced -32602. An unknown tool produced -32601. Discovery mode changed the missing-input message. A tools/call without an ID received a generated compat ID. [Tool registry and handlers](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L71-L332)
- First call timings below come from the same stdio scenario with a loopback Anthropic fixture. Each time covers writing a request through reading a complete reply.

| Tool | Git ms | npm ms | Result |
|---|---:|---:|---|
| update_constitution | 3.19 | 3.23 | Appended two rules to session A |
| check_constitution | 0.60 | 2.25 | Git returned rules in text. npm failed with -32602 |
| vibe_learn | 16.64 | 21.41 | Logged one mistake and its solution |
| vibe_check | 18.61 | 31.47 | Returned the fixture marker as text |
| reset_constitution | 0.80 | 0.84 | Replaced the rule list, then cleared it with an empty array |

- The [README examples](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L158-L165) failed on both builds. Update expects one rule in the singular field. Reset requires a rules array. The corrected schemas worked. [npm build/index.js, line 272](https://unpkg.com/@pv-bhat/vibe-check-mcp@2.7.6/build/index.js) returns a json content block for inspection. Its SDK rejected that result before delivery. Retrying with a fresh session, populated session, restarted server and first HTTP call reproduced the error. Git serializes the rules as text.
- Neither [Git line 485](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L485) nor npm line 356 passes a bind address to listen. A trial-only Node preload in NODE_OPTIONS forced the listening socket to 127.0.0.1 before binding. It checked the actual listener address and restricted outbound Node sockets to the local fixture. The HTTP invocation was node build/cli/index.js start --http --port followed by a free loopback port. Neither package was edited. An initial preload-path error occurred before startup. Using forward slashes in NODE_OPTIONS fixed that fixture error.
- HTTP listener startup took 485/623 ms. GET /healthz returned 200 in 12/10 ms, GET /mcp returned 405 and GET / returned 404. POST /mcp with both JSON and event-stream accepted returned 200 for initialize in 15/22 ms. The following initialized notification, list and call each returned an empty 500. A fresh process with the notification omitted again returned 200 then 500. On a fresh process a JSON-only list returned JSON on Git and SSE on npm. A second request still failed.
- A further run with NODE_V8_COVERAGE recorded three SDK handleRequest calls per build and two executions of the throw for stateless transport reuse. [Server lines 345 and 419](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L339-L420) reuse a single transport. Both installed SDKs reject that pattern. See [1.29.0 lines 137-140](https://unpkg.com/@modelcontextprotocol/sdk@1.29.0/dist/esm/server/webStandardStreamableHttp.js) and [1.32.3 lines 175-178](https://unpkg.com/@modelcontextprotocol/sdk@1.32.3/dist/esm/server/webStandardStreamableHttp.js).
- Malformed and over-limit JSON returned 400 and 413 on each build. Git returned JSON and npm HTML. On a loopback origin Git echoed the allowed origin and npm returned a wildcard. With Git explicitly configured for one allowed host and origin and a 1 KB cap, the allowed origin was echoed, another lacked a CORS header, an excluded Host returned 403 and a 1,500-character field returned 413. [HTTP options](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L215-L225)

### Inferences

Prefer stdio for any further evaluation. Retest HTTP with a fresh stateless transport per request and an explicit bind address. Verify initialize, notification, list and call in sequence.

### Gaps

No unrestricted bind was attempted. The trial did not exercise remote deployment, native host configuration or sustained concurrent HTTP clients. The second request already failed in sequence.

## 2. What does a successful response prove?

### Takeaway

The same success envelope can carry a provider reply, a static fallback or empty text. Session rules enter the provider prompt. History and learning have different scopes.

### Cited findings

- With no keys, the default provider, a changed plan, each alternative provider and an invalid provider produced the same four generic questions. The first no-key call took 11.08/1.72 ms. The real error appeared on stderr. The returned text lacked any fallback flag. Simulated Anthropic 401 and 429 responses did the same. An HTTP 200 with no content returned empty text. A valid retry returned the next marker. The history stored fallback text and the empty reply as ordinary guidance. [Dispatcher](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L56-L169)
- Local Anthropic and OpenAI endpoints exercised provider overrides. Git chose gpt-5.6-terra when switching from an Anthropic default to OpenAI without a model. npm sent the Anthropic placeholder. An explicit model worked in both. With fake model and key labels in successively added project, home and process sources, both start commands chose process over home over project. [Key documentation](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/docs/api-keys.md#L18-L22) puts the project ahead of home.
- The Git Gemini SDK used GOOGLE_GEMINI_BASE_URL on loopback. Empty simulated primary content led from gemini-3.6-flash to gemini-3.5-flash-lite in 1,581 ms. A process-only fetch redirect for npm simulated gemini-2.5-pro then gemini-2.5-flash in 24 ms. Both retries returned markers. A process-only Axios interceptor redirected the fixed OpenRouter endpoint locally. Omitting the model yielded static questions. Supplying a synthetic model returned a marker in 12/16 ms. These checks cover request assembly and response parsing only.
- Captured requests included goal, plan, progress, uncertainties, task context, user prompt and matching rules. A separate session omitted the rules. Reset replaced them, clearing removed them and restart lost them. A 52-rule reset kept the first 50. Appending displaced the oldest. The fixture could respond independently of the rules. [Constitution](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/constitution.ts)
- A missing solution for a mistake produced a normal text response saying logging failed. Supplying the solution worked. A duplicate in session B was recognized. Only the first sentence survived. Preference and success also persisted in ~/.vibe-check/vibe-log.json. USE_LEARNING_HISTORY=true added the session A mistake to the session B provider prompt after restart. The default omitted the learning block. [Learning](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeLearn.ts) and [storage](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/storage.ts)
- Plaintext ~/.vibe-check/history.json retained full input and output for ten interactions per session in intact runs. Call 12 included goals 7-11 and the first 100 characters of each reply. Omitted session IDs shared the default bucket. After one unexpected npm history loss, eight new profiles per build each ran twelve sequential no-key calls and restarted. Five runs per build had no delay and three waited 80 ms after each response. JSON parsing failed with extra trailing data in 2/5 Git and 1/5 npm unpaced runs. The prior session vanished on reload in each case. Each paced set retained all expected entries in 3/3 runs. Two Git snapshots contained an extra closing brace. [History implementation](https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L25-L58)

### Inferences

The history writer starts a whole-file write without waiting for prior writes. Overlapping writes plausibly explain the observed corruption. Serialize and atomically replace the history file, then repeat the restart checks. Treat learning as shared across sessions in a home. Separate homes by project. Require a visible provider status before relying on oversight. Prompt text alone cannot establish enforcement.

### Gaps

Live model quality, billing, real authentication, provider availability and one-hour session expiry remain unmeasured. The small timing-sensitive history sample establishes reproducibility only. The delay is no guarantee of durability.
