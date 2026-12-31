# Vibe Check MCP (PV-Bhat/vibe-check-mcp-server) and its fit with Base Harness

Read 2026-12-31. All undated observations use that date. Sources include [Vibe Check 2.9.0 at ed8452f][package], [BASE at 27d9e6e][base] and the host manuals linked below. This note covers source review only.

## 1. What changed since the first study?

### Takeaway

BASE already has an MCP configuration and explicit rules for keeping changes small and complete. The [earlier baseline](alternatives_and_fit.md) predates those rules. A new comparison should keep them enabled.

### Cited Findings

- **Tracked files.** On 2026-12-31, `git ls-files` at [27d9e6e][base] listed 4,535 paths, including 1,973 Markdown, 559 JSON, 467 MJS, 391 HTML and 151 Python files. Counts group the last extension case-insensitively.
- **Skills.** On 2026-12-31, `git ls-files --stage` found 130 files named `SKILL.md`. All 65 direct [agent skills](../../../../.agents/skills/) matched the corresponding 65 direct [Claude skills](../../../../.claude/skills/) by folder name and Git blob ID. No deeper matches appeared. The tracked [MCP config](../../../../.mcp.json) lists `blender`. This says nothing about active connections.
- **Scope.** [Constraint #075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md) traces each edit to a request, necessary consequence or proof. It covers migrations, contracts, duplicates and when to add abstractions. [Constraint #058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md) reserves test writing for authorized work.
- **Prior observations.** On 2026-12-05, [improvement #117](../../../../harness-improvements/1205-anti-overengineering-rules-in-075.md) recorded a YGZ coupon task. With revised #075 and #058, 3 of 3 runs included the migration and snapshot. None added an unused helper. The baseline included both schema edits in 3 of 3 runs and an unused helper in 2 of 3. All revised runs also exposed the field on reads.

### Inferences

- **Inference.** A useful check should catch an unnecessary addition without removing required callers or schema changes. Fewer changed lines alone would miss incomplete work.

### Gaps

- The prior comparison used a single model and request without compiling the changes. It measured no Vibe Check effect.

## 2. Where would a separate reviewer help?

### Takeaway

The distinctive use case is a second model questioning a plan before an edit. The benefit depends on the context supplied and whether the provider responds. BASE already has several options for different stages.

### Cited Findings

- **Before editing.** [Goal Griller](../../../../.agents/skills/goal-griller/SKILL.md) clarifies scope and success criteria. The [Claude coding workflow](../../../../docs-harness/claude-instructions/coding-sub-session.md) enables an optional Opus 5.6 advisor at medium effort as of 2026-12-31. The coding session sends just what the question needs if the host provides that tool.
- **During planning.** Vibe Check accepts a goal and plan. Its [provider prompt][llm] invites tailored advice about assumptions or loops. The [dispatcher fallback][fallback] returns four fixed questions on an exception. Neither path inspects the repository independently. [Sequential Thinking](https://github.com/modelcontextprotocol/servers/blob/aeb33c4a7f9761f1428760579209344cbb7cb997/src/sequentialthinking/lib.ts#L226-L292) tracks revisions and branches submitted by the caller. Its handler returns bookkeeping and can log submitted text to stderr.
- **After editing.** [Cross-review](../../../../.agents/skills/cross-review/SKILL.md) requires a diff, redacts the packet, obtains independent reviews, cross-checks findings and leaves disputes for the user. Its invocation covers that review's data. The [reviewer guide](../../../../docs-harness/AGENTS-CODE-REVIEW.md) selects Gemini through Antigravity. [Harness Retro](../../../../.agents/skills/harness-retro/SKILL.md) grounds proposed improvements in ticket evidence and separates them from adopting rules.

### Inferences

- **Inference.** Compare a provider-backed call with the same plan under #075 alone. Distinguish provider responses from fallback text. Score any correct, actionable issue unique to the extra check, false alarms, required changes retained, latency and total token use through verification.
- **Inference.** Keep the scope of permission for cross-review separate from sending a plan to Vibe Check. For a local planning aid, keep sensitive content out of logs.

### Gaps

- Source inspection cannot determine which defects a live model will catch. A successful MCP response alone can represent the fallback.

## 3. How would the Harness hosts discover it?

### Takeaway

All four hosts document local stdio. Only Claude Code appears among the target's [installer adapters][adapters] for these hosts. Its default Windows lookup differs from the documented Claude Code locations.

### Cited Findings

| Host on 2026-12-31 | Documented local configuration | Fit with upstream |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/mcp) | Project `.mcp.json`, private local or user scope in `~/.claude.json` | The [adapter][claude] probes `%APPDATA%/Claude/claude_code_config.json` on Windows. An explicit path is possible. |
| [Codex](https://developers.openai.com/codex/mcp/) | `[mcp_servers.<name>]` in `~/.codex/config.toml` or trusted project `.codex/config.toml` | Use the host's own registration mechanism. |
| [OpenCode](https://opencode.ai/docs/mcp-servers/) | Version 2 documents `mcp.servers`, type `local`, and a command array | Check the installed major version. [BASE guidance](../../../../.agents/skills/utilizing-tools-opencode/SKILL.md) names the broader `mcp` key. |
| [Antigravity](https://antigravity.google/docs/mcp/) | `mcpServers` in workspace `.agents/mcp_config.json` or global `~/.gemini/config/mcp_config.json` | Use a local command and arguments in the host's configuration. |

- **Retrieval and context.** The [server][tools] advertises five tools on 2026-12-31. It registers no hook for Read, Grep or [BASE session retrieval](../../../../docs-harness/INDEX.md). [Claude Code](https://code.claude.com/docs/en/mcp) can defer MCP tools. [Codex](https://developers.openai.com/codex/mcp/) can defer starting a stdio server with a cached tool list.
- **Installer writes.** [Installation][install] checks provider keys before evaluating the configuration dry run. Interactive input can write a [home or working-directory environment file][env]. The installer can back up and rewrite client JSON. Its generated command uses unversioned `npx -y @pv-bhat/vibe-check-mcp`. The [manifest][package] requires Node 20 or newer. The [maintenance notice][maintenance] limits upstream work to fixes. The [MIT license][license] names PV Bhat and requires retaining the notices with copies or substantial portions.

### Inferences

- **Inference.** For an authorized trial, isolate the home and working directory, use a pinned local build and preserve existing entries. Verify actual discovery, a tool call and mandatory session reads separately on each available client. Treat per-host context cost as a measurement question.

### Gaps

- Manuals establish possible registration paths. This source review did not start a client, verify installed versions or measure host tokens.

## 4. Which instructions and data need special handling?

### Takeaway

The upstream examples ask for more context and authority than the tool schema needs. A local process can still send previous task details to the configured provider.

### Cited Findings

- **Prompting.** The [examples][prompt] suggest treating the tool as a user proxy, sending the full prompt, supplying a phase and chaining calls without permission. The [schema][tools] requires only `goal` and `plan`, makes `userPrompt` optional and declares no `phase` field. [Constraint #009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) governs external actions and Harness changes.
- **Data.** The [provider dispatcher][llm] defaults to [Gemini][models] and may include the prompt, progress, context, uncertainties, session rules and past interactions. [History][history] records inputs and replies in `~/.vibe-check/history.json` and shares the default session when no ID is supplied. [Learning entries][learn] use a [shared log][storage]. `USE_LEARNING_HISTORY=true` adds examples to the provider prompt. [Session rules][rules] live in process memory.

### Inferences

- **Inference.** Keep the advice subordinate to approved requirements. Avoid automatic full-prompt forwarding. Use approved, redacted material, isolated storage and distinct session IDs. Session IDs alone do not isolate the learning log.
- **Inference.** During any later integration review, weigh the loss of task detail from redaction and the loss of cross-task history from isolation against exposure. No integration or configuration change was made here.

### Gaps

- The source does not establish provider retention or the value of historical examples on BASE tasks. Verify applicable provider terms and measure the incremental benefit before sharing project material.

[base]: https://github.com/lxbachit03/base-harness-repo/tree/27d9e6ec26fa899ad9417faa7c1c668680f5b6c1
[package]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/package.json#L1-L52
[maintenance]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/README.md#L1-L3
[license]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/LICENSE
[llm]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L56-L129
[fallback]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/llm.ts#L155-L165
[models]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/models.ts#L63-L72
[adapters]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts#L66-L72
[claude]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/clients/claude-code.ts#L15-L75
[tools]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/index.ts#L71-L255
[install]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/index.ts#L250-L383
[env]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/cli/env.ts#L199-L298
[prompt]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/docs/agent-prompting.md#L15-L49
[history]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/state.ts#L8-L58
[learn]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/vibeLearn.ts#L33-L78
[storage]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/utils/storage.ts#L5-L207
[rules]: https://github.com/PV-Bhat/vibe-check-mcp-server/blob/ed8452f2d626011526b0c62f7be7d0a6f67794c1/src/tools/constitution.ts#L6-L45
