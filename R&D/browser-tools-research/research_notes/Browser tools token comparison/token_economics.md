# Browser automation costs in Claude Code

Read and recalculated on 2026-12-31 (UTC+7). The current source comparison covers [Playwright CLI 0.1.27](https://raw.githubusercontent.com/microsoft/playwright-cli/d699ce8a1bab86b75e25caf3c465b821b1ca24a1/package.json) and [Playwright MCP 0.0.88](https://raw.githubusercontent.com/microsoft/playwright-mcp/8725bb0ab6791d126c60561ba9c78b2782fe7779/package.json). Both pin Playwright Core `1.67.0-alpha-2026-12-17`. Documentation dates below are access dates. Historical runs retain their original dates.

## 1. How much does a screenshot cost?

### Takeaway

The original practical advice holds for the pane sizes measured in November. Halving both sides saves about 74% of visual input tokens. The savings apply to the image alone. They do not predict total task cost.

### Cited Findings

- **Vendor formula, 2026-12-31.** [Anthropic Vision](https://platform.claude.com/docs/en/build-with-claude/vision) counts `ceil(width/28) × ceil(height/28)` after resizing. Claude 4.7 and later accept up to 2,576 pixels on the long edge and 4,784 visual tokens. Other models accept 1,568 pixels and 1,568 tokens. Ordinary image inputs may be downscaled. The API rejects oversized screenshots and zooms in its own browser and computer tool results. [Claude Code’s MCP client](https://code.claude.com/docs/en/mcp) can resize inline images and keep the original on disk.
- **Local evidence, 2026-11-23.** [Harness replay #096](../../../../harness-improvements/1123-browser-screenshot-scale.md) measured pixel dimensions. It used the older area approximation for token estimates. Its pane zoom cropped the region without enlarging it. The tested sizes do not establish a permanent pane limit or a Chrome extension default.
- **Recalculated estimates, 2026-12-31.** The table uses the [Vision formula](https://platform.claude.com/docs/en/build-with-claude/vision) and assumes these exact pixels reach the model. The first two rows use [#096](../../../../harness-improvements/1123-browser-screenshot-scale.md). The last two illustrate the [November comparison](../../reports/Browser_tools_token_comparison.md).

| Image | Full size | Visual tokens | Half size | Visual tokens | Reduction |
| --- | --- | ---: | --- | ---: | ---: |
| Pane | 800×600 | 638 | 400×300 | 165 | 74.1% |
| Pane | 800×500 | 522 | 400×250 | 135 | 74.1% |
| Example viewport | 1280×800 | 1,334 | 640×400 | 345 | 74.1% |
| Example CLI PNG | 1280×720 | 1,196 | 640×360 | 299 | 75.0% |

- **Anecdote, 2026-02-23.** [Claude Code issue #27869](https://github.com/anthropics/claude-code/issues/27869) reports 18 screenshots, 64% of transcript bytes and 17% of a subscription allowance after resuming. The reporter’s estimate of 279k tokens per turn lacks a controlled comparison. [Anthropic’s history guidance, read 2026-12-31](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool), describes compaction and model-specific handling of older images.

### Inferences

- **Inference.** Compare dimensions delivered to the model. File size, base64 bytes and CSS viewport dimensions alone cannot determine visual tokens. Tall images may hit the long-edge limit well before the token ceiling. Crop the relevant region when detail matters.
- **Inference.** Use a small screenshot for layout, a targeted text read for tiny labels and a higher-detail region when the visual rendering itself matters. A stored screenshot costs no image tokens until a model receives it.

### Gaps

- There is no new pane or extension usage trace in this calculation. The historical example cannot rank those tools at equivalent image sizes.

## 2. Which observations enter context?

### Takeaway

Both Playwright interfaces can return a link to the page tree. Asking for a full snapshot or reading that file can put the whole tree into context. Measure the content the agent actually reads.

### Cited Findings

- **Self-reported, read 2026-12-31.** [Microsoft’s CLI comparison](https://playwright.dev/agent-cli/introduction) labels CLI lower cost without a measured ratio. [Snapshot controls](https://playwright.dev/agent-cli/snapshots) include a subtree, depth limit, and explicit filename.
- **Source check, 2026-12-31.** The shared [response builder](https://raw.githubusercontent.com/microsoft/playwright/d4b2d94168e1ccf49a2e1105cef3f2fec7f342a0/packages/playwright-core/src/tools/backend/response.ts) writes automatic snapshots to YAML and returns a link. An explicit snapshot without a filename can return the tree inline. When revisions are available, automatic responses can also include a diff if shorter than the tree and at most 4,000 JavaScript string units including line breaks. The response may include generated code and events.
- **Vendor guidance, read 2026-12-31.** [Claude Code](https://code.claude.com/docs/en/mcp) normally loads MCP names and server instructions first, then definitions on demand. Models, settings and gateways can change that. [Anthropic’s API browser toolset](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) quotes about 6,600 input tokens for its default definitions and prompt. That estimate belongs to `browser_toolset_20260801`. The same guide recommends scoped tree reads and an observation at the end of a batch.
- **Independent of Microsoft, measured 2026-11-02.** [UI Verify](https://uiverify.ai/blog/playwright-cli-vs-mcp) counted returned text on a large release-notes task with MCP 0.0.84 and CLI 0.1.23. Full reads cost 163,786 and 163,804 tokens respectively. Targeted lookups cost 445 and 465. These are tool-output counts for one unusually large page. UI Verify sells related tooling.

### Inferences

- **Inference.** Search for the target control or inspect its subtree first. Bundle predictable actions and verify the resulting state. Recheck after an unexpected page change. Preserve screenshots for questions about pixels.
- **Inference.** Do not charge Claude Code the entire API toolset on every session. Include the actual loaded schemas, CLI skill or help, file reads and recovery turns in a task comparison.

### Gaps

- No direct schema cost was measured here for the Desktop pane or Chrome extension. The per-action text measurements omit model reasoning, caching and retries.

## 3. Which method costs less per successful task?

### Takeaway

The historical pane trial favored the pane on one form. Independent Playwright comparisons change direction with the task and metric. Playwright MCP, the Desktop pane and Claude in Chrome are separate implementations.

### Cited Findings

- **Local arithmetic, rechecked 2026-12-31.** The [2026-11-23 trial](../../reports/Browser_tools_token_comparison.md) reported three successful runs per route with CLI 0.1.25 on Edge. The two background counts average 52,737. Subagent totals average 65,884.7 for the pane and 68,694.7 for CLI. Subtracting that background gives 13,147.7 and 15,957.7. The gap is 2,810 tokens, or 21.4% of the adjusted pane average and 4.3% of its gross average. Mean elapsed times are 22.9 and 28.1 seconds. The CLI checked layout through geometry. The pane used screenshots. The CLI skill was never isolated in a separate trial.
- **[Slack Engineering, 2026-06-11](https://slack.engineering/agentic-testing-where-agents-fit-in-the-e2e-testing-stack/).** In the Search Discovery token table, matching Opus 4.6 rows give about 3.8M tokens over 40 turns for MCP versus 6M over 85 turns for CLI. The 3.5M MCP figure used Sonnet 4.5. Slack reports cumulative work, with no optimization for token use. Its wider reliability experiment spans other setups.
- **[Checkly, 2026-07-30](https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/).** Three repetitions of a shop task in Claude Code ended at 48–50k context tokens for MCP and 45–48k for CLI with its skill. These ranges describe final context only.
- **[ThinkRun, 2026-11-05 to 2026-11-07](https://raw.githubusercontent.com/dundas/thinkrun/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/README.md).** Claude Code 2.1.318, Sonnet 5.5 medium, MCP 0.0.84 without shell and CLI 0.1.23 with its skill and shell. Recomputed on 2026-12-31 from the pinned [MCP rows](https://raw.githubusercontent.com/dundas/thinkrun/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/results.jsonl), [CLI rerun](https://raw.githubusercontent.com/dundas/thinkrun/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/results-cli-open-bash.jsonl) and [docs task](https://raw.githubusercontent.com/dundas/thinkrun/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/results-demotask-claude.jsonl). Exclude smoke runs. Group by task and arm. Include failures in medians of `inputAll` (including cached input) and `costUsd`. Divide total reported cost by successful runs for the last column. Each cell lists MCP first, then CLI.

| Task | Median input tokens | Median USD per attempt | Successes | USD per success |
| --- | ---: | ---: | ---: | ---: |
| One item, 20 products | 159,752 / 123,153 | 0.0825 / 0.0997 | 5 of 5 / 5 of 5 | 0.0820 / 0.0994 |
| One item, 400 products | 130,005 / 104,251 | 0.0556 / 0.0780 | 5 of 5 / 5 of 5 | 0.0567 / 0.0789 |
| Eight items, 400 products | 149,575 / 124,329 | 0.0934 / 0.0889 | 5 of 5 / 3 of 5 | 0.0825 / 0.1530 |
| Find locator docs and capture screenshots | 43,649 / 60,220 | 0.0277 / 0.0620 | 5 of 5 / 5 of 5 | 0.0368 / 0.0663 |

- **Countercheck, 2026-11-05 to 2026-11-07.** [ThinkRun’s shell-enabled MCP follow-up](https://raw.githubusercontent.com/dundas/thinkrun/92e6262192f8b6538df5bff7ded5122bb0a03e49/benchmarks/playwright-cli-vs-mcp/results-followup-claude.jsonl) changed the dense shop median to 207,050 input tokens and USD 0.0914. CLI then cost less per attempt on that task. The [methods](https://thinkrun.ai/blog/playwright-cli-vs-mcp) describe different run batches and shell access. Full event logs are unpublished.
- **[Kodziak, 2026-12-16](https://www.kodziak.com/blog/playwright-mcp-vs-cli/).** Sonnet 5.5 in Claude Code 2.1.348 used CLI 0.1.26 and MCP 0.0.87 on macOS. All 12 shop runs succeeded. For 402 products, mean reported cost was USD 0.067 for MCP and USD 0.080 for CLI. The ranges overlap. Only three runs per setup were available.

### Inferences

- **Inference.** The available evidence cannot support a fixed savings multiplier. In ThinkRun’s long task, including failed attempts reversed the apparent median cost advantage. A different permission set also changed the comparison.
- **Inference.** For a new local comparison, fix the model, effort, permissions, starting context, viewport and success criterion. Alternate fresh sessions. Separate tests with and without the CLI skill. Log success, latency, final context, cumulative fresh input, cache writes, cache reads and output. [Claude Code usage guidance, read 2026-12-31](https://code.claude.com/docs/en/costs), distinguishes estimated API cost from subscription usage.

### Gaps

- No study above compares all routes on the current Windows installation with equal visual verification. The November totals lack per-request cache accounting. Cross-host token proxies cannot establish the Claude bill.
