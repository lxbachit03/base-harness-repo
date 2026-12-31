# Graphify on YGZ, 2026-12-31 ICT

## Scope and reproducibility

Local Windows experiment. Git clones with --no-hardlinks from Base 7e4bd68 and mock-sources/YGZ-Microservices-Multitenancy b144931bfda55938676845ccfbb282b18b298a9c. Both originals were clean. YGZ had 2,005 tracked files, including 943 .cs, 292 .tsx and 210 .ts. No original pilot question file was available at the recorded location. These tasks reconstruct its topics, not its exact wording or score. The [old decision](../../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/decision/11-23-pilot-outcome.md) covers a different host, model and metric.

- Source A. git clone --depth 1 https://github.com/Graphify-Labs/graphify.git up at 5e47ba759087462481ac1903a94134d394b83c48. Python 3.14.7 venv, pip install "up[all]", pip check clean, graphify --version 0.9.139. This is the host, skill and ancillary trial build.
- Release B. PyPI published graphifyy 0.9.139 during this run. Used pip install --no-deps --target release/pkg graphifyy==0.9.139, same interpreter and optional libraries, isolated PYTHONPATH and python -m graphify. Checked import path. [Release provenance](maturity_and_license.md). The two builds are different. Timings are single observations, including CLI startup but excluding environment setup. No speed comparison across builds.
- Set HOME, USERPROFILE, APPDATA, LOCALAPPDATA, XDG directories and caches to scratch, removed provider variables for graph commands, set GRAPHIFY_BACKEND=none, GRAPHIFY_NO_AUTO_REFRESH=1 and PYTHONHASHSEED=0. No paid model or external data source attached to Graphify. Temporary clones, graphs, logs, downloads and venv stayed under %TEMP%/graphygz-377c37. No global package or host installation.
- In each fresh clone run graphify extract . --code-only. Both scanned 1,566 code files, excluded 37 docs and 218 images and reported 178 unclassified files. Both produced 11,015 nodes, 27,620 edges, 435 communities. A took 37.96 s and B 35.00 s. Duplicate .csproj label warnings occurred. Repeat B took 16.10 s with 1,566 cached, zero re-extracted. Code-only AST required no LLM. Sending all stdout and stderr to an agent would cost 6,399 / 6,407 / 383 text tokens respectively, plus 7 per normalized CLI request. Keep the summary only.

## Six fixed retrieval tasks

Scoring contract before the runs: collect every expected path, plus both exact async method names on T3. Check coverage by literal inclusion with slashes normalized. No credit for partial tasks. Extra strings are allowed, so coverage is an upper bound on usefulness, not correctness. Paths came from source search and inspection before the graph queries. T2 excludes the definition and implementation, leaving 13 of 15 matches. T6 asks for six files including both publishers and the command type. The separate live exercise instead traces one path all the way to storage.

For each question use rg --sort path --path-separator / -n -g '*.cs' PATTERN Services, with Services/Basket for T3 and '*.ts*' under apps/admin/src for T5. Keep filenames distinct and sorted, one per line, and append sorted method names for T3. The selected patterns are expert queries with prior knowledge. T3 also matches logging lines. The selected files contain actual calls. For graph queries use graphify query KEY, optionally --budget 400. For stdio use python -m graphify.serve and query_graph with question=KEY. Keep default CLI depth 2 and MCP depth 3. Retry any ambiguous T5 with apps/admin/src/hooks/api/use-product-service.ts::useProductService, retaining the initial response. The initial CLI returned exit 3 and MCP returned an ambiguity message without a transport error.

```text
1 List the four C# files declaring, publishing or consuming BasketCheckoutIntegrationEvent.
  key: BasketCheckoutIntegrationEvent
  pattern: BasketCheckoutIntegrationEvent
2 List all 13 C# files using ITenantHttpContext including registrations but excluding its declaration and implementing type.
  key: ITenantHttpContext
  pattern: \bITenantHttpContext\b
3 List the five Basket files actively calling DiscountProtoServiceClient and both RPC method names.
  key: DiscountProtoServiceClient
  pattern: ^[^/]*_discountProtoServiceClient\.\w+Async
4 List the three C# files defining, handling or registering TenantHeaderRequirement.
  key: TenantHeaderRequirement
  pattern: TenantHeaderRequirement
5 List the admin useProductService hook, its product service and the two page consumers.
  key: useProductService
  pattern: useProductService|useLazyGetProductModelBySlugQuery
6 List the ordinary and blockchain Basket checkout publishers, shared event, Ordering consumer, command declaration and handler for CreateOrderCommand.
  key: BasketCheckoutIntegrationEvent CreateOrderCommand
  pattern: new BasketCheckoutIntegrationEvent|record BasketCheckoutIntegrationEvent|class BasketCheckoutIntegrationEvent|IConsumer<BasketCheckoutIntegrationEvent>|record CreateOrderCommand|class CreateOrderCommand |ICommandHandler<CreateOrderCommand
```

Use tiktoken 0.14.0 o200k_base encode_ordinary, UTF-8 and LF. Count fields separately. CLI request = Python subprocess.list2cmdline(argv), MCP request = compact JSON array of tool name and argument object. Responses = stdout + stderr or MCP text blocks joined with LF. Do not count transport, wrapper code, private reasoning or caching. No host usage was available. The schema serialization of 13 MCP tools via list_tools().model_dump_json(exclude_none=True) costs 1,903 separately. Do not assume every host sends the same representation.

Each graph arm adds its measured query to the same prompt, source verification and canonical answer as rg. Each of three passes repeated the source search once per task and reused that result in the four arms. Source checks matched across repeats. After verification, all 18 cases per arm contain the complete answer by construction. This measures the incremental cost of requiring a graph before a full check. It cannot show how often an agent skips or narrows the search. The more informative standalone metric is coverage before verification. Failed retrievals stay in the totals. The first MCP instrumentation attempt read isError instead of is_error, discarded one 1,446-token response and restarted the series. Excluded preflight samples include one 413-token budget probe, a 1,580-token T5 retry probe and 66 tokens for an ambiguous callers probe.

| Arm | Full coverage before verification | Items present / 111 | Median response | Median verified text | Sum verified text |
|---|---:|---:|---:|---:|---:|
| rg | 18/18 | 111 | 423 | 596 | 14,025 |
| CLI 400 | 0/18 | 39 | 401.5 | 1,026.5 | 21,951 |
| CLI default | 6/18 | 87 | 1,585.5 | 2,418 | 45,219 |
| MCP default | 6/18 | 78 | 1,539 | 2,156.5 | 42,504 |

[Source A](source-runs.csv) and [wheel B](release-runs.csv) agree on every text count. Median verified text covers all 18 source-verified outputs. For the six complete graph-only retrievals (T2 and T4 only), take prompt + graph request + graph response + answer. This gives 2,234.5 for CLI default and 1,719 for MCP. No successful median exists for CLI 400. For T4 the default CLI rendered all 26 nodes and 39 edges with 2,544 actual response tokens despite a 2,000 target. A budget is approximate.

## Precise definitions can cost less

[Wheel B, direct definitions](definitions.csv). Three repetitions, alternating order. Ask “Return only the C# declaration path:line for SYMBOL.” Compare graphify def SYMBOL to rg -n --path-separator / -g '*.cs' '^public (sealed )?(record|interface|class) SYMBOL\b' Services. Require a single distinct location and verify it against the declaration on disk with a local scorer. rg passed 18/18, median 102.5. Graphify passed 15/18, median 82. Three misses returned both the declaration and constructor for TenantHeaderRequirement. The declaration was present. A human could filter it. Each miss consumed 85 prompt/command/response tokens plus 2 for “unresolved”. For the same five successful symbols the paired median is 106 vs 82. The 24-token gap is entirely command syntax. Matched outputs are identical in size. No index or skill costs included.

## Targeted probes on A

- graphify path CheckoutBasketHandler CreateOrderHandler (1.55 s) and chain CheckoutBasketHandler.Handle CreateOrderHandler.Handle (0.50 s) returned no directed flow. Retrying path --undirected (1.50 s) connected them via the shared ICommandHandler interface. That relationship cannot establish event delivery. Wheel B also found no directed path.
- explain ITenantHttpContext (1.55 s), def ITenantHttpContext (0.57 s), query BasketCheckoutIntegrationEvent --dfs --budget 400 (1.48 s), outline of BasketCheckoutIntegrationEventHandler.cs (0.45 s) ran. callees BasketCheckoutIntegrationEventHandler.Consume (0.50 s) showed MapToCreateOrderCommand but omitted the subsequent sender dispatch.
- callers useProductService remained ambiguous even with the suggested FILE:NAME syntax (0.56 s), as both apps share the same basename. The query command supports the working double-colon retry. importers for admin product.service.ts (0.47 s) returned six lines including unrelated modules. tests CheckoutBasketHandler was ambiguous (0.64 s). tests CheckoutBasketHandler.Handle (0.70 s) reported no tests. This does not prove no tests exist.

See [host isolation](host-trial.md), [additional feature tests](extra-trial.md) and [architecture inventory](product_and_architecture.md).

## Fresh Codex agents on checkout

Three fresh workers per arm, assigned gpt-6.3-astra with host default effort. No individual host bill or token telemetry available. Simulated request: “On YGZ trace how an ordinary (non-blockchain) basket checkout reaches order persistence. Give the six key file paths, method chain and evidence of the handoff, max 200 words.” Prefix the graph arm with $graphify. Use A's existing graph, skill-codex.md and skills/codex/references/query.md. Baseline uses rg on C# only. Success requires six source paths, dispatch to the Basket handler, publication and contract, consumer mapping and dispatch, order handler and repository save. Checked each answer against these stages. Static proof only.

| Arm and run | Calls | Prompt | Commands | Generated result text | Answer | Sum before skill | Complete result visible |
|---|---:|---:|---:|---:|---:|---:|---|
| rg 1 | 5 | 40 | 401 | 10,253 | 366 | 11,060 | yes |
| rg 2 | 5 | 40 | 301 | 182,833 | 369 | 183,543 | no |
| rg 3 | 8 | 40 | 629 | 85,093 | 372 | 86,134 | no |
| Graphify 1 | 18 | 43 | 939 | 7,669 | 430 | 9,081 | yes |
| Graphify 2 | 22 | 43 | 780 | 8,409 | 413 | 9,645 | yes |
| Graphify 3 | 14 | 43 | 648 | 5,448 | 359 | 6,498 | yes |

Both arms passed 3/3. [Per-command counts](agent-calls.csv) include unsuccessful lookups, retries and source verification. Sum each normalized command and its captured text once, including in-memory vocabulary selection, plus prompt and saved answer. The graph median is 9,081 before guidance and 26,074 with one read each of the 13,242-token skill and 3,751-token reference. These unique text counts exclude startup, harness code, finding reference files, shell warnings, display wrappers, overlapping rereads and session recovery. Some workers resumed after workspace credit interruptions. The baseline median of 86,134 is generated volume only. Two additive globs matched seed data. The viewer clipped rTwo3 and rThree4 (153,994 and 80,788 output tokens). Re-reading these logs programmatically did not show every line to the model. No defensible three-run baseline median for visible text. Only pair 1 has complete logs on both sides. That pair favors graph retrieval before guidance and rg after guidance. Neither comparison establishes a general reduction. Results are sensitive to filters. In new measurements, use bounded output on both arms and capture host usage.

The ordinary chain starts at BasketController.CheckoutBasket and CheckoutBasketHandler.Handle. The BasketCheckoutIntegrationEvent carries OrderId. BasketCheckoutIntegrationEventHandler.Consume maps the message to CreateOrderCommand. CreateOrderHandler.Handle delegates to GenericRepository.AddAsync, which calls SaveChangesAsync. No broker or database ran.

## Additional A probes and limits

- affected ITenantHttpContext (1.23 s) returned reverse relationships. save-result (0.21 s) stored a synthetic question and answer after scoring. reflect (0.54 s) generated LESSONS.md from one unclassified memory.
- graphify benchmark (1.41 s) printed 546.0x. With no supplied word count, [its implementation](https://github.com/Graphify-Labs/graphify/blob/5e47ba759087462481ac1903a94134d394b83c48/graphify/benchmark.py#L60-L89) used 11,015 nodes × 50 words × 100/75 = 734,333 estimated corpus tokens versus 1,345 estimated average response tokens. It never measured an agent doing the task.
- Additional stdio tools on YGZ, seconds and response tokens: affected ITenantHttpContext 0.010/1,117, get_node 0.060/95, get_neighbors 0.002/712, get_community 11 0.002/1,429 (truncated), god_nodes 0.007/143, graph_stats 0.048/68, shortest_path between handlers 0.043/27 (no path), import_cycles 0.013/997 (20 candidates, not independently validated). All six resources returned data on the docs graph. get_section on the post-hook docs graph failed twice (0.070 and 0.085 s), even when started at the parent. The node referenced docs-harness/INDEX.md below a root already scoped to docs-harness. A fresh single-file update (0.79 s) and get_section INDEX.md::Session retrieval (0.066 s) returned lines 5–49. Check the actual text even if MCP is_error is false.
- Not run: list_prs, get_pr_impact, triage_prs and hosted review need a PR source outside the offline dataset. HTTP/Docker and native marketplace plugin activation would require a separate service or host configuration. Stdio and CLI-installed skills were exercised. Live database pushes, PostgreSQL, Workspace, cloud providers, deep semantic enrichment and automatic labels lack isolated services, credentials or a local model. No remote add, transcription or browser rendering of CDN-backed pages under the local-only scope. No representative Office, PDF or media trial corpus was supplied. No ingestion of external histories, real merge conflict, production hooks or authenticated cross-host agent session was exercised. The trial covers the local decision, not interoperability with those integrations.
