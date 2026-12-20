# Local observations for the Harness fit check

Read 2026-12-20. Local paths refer to [Base Harness 2.1.0](../../../../CHANGELOG.md) at `c5ce828`. The two old experiments ran on 2026-12-15. This review recomputed results from stored data without running C#, the solvers or any plug-in.

## Which claims do the old observations actually distinguish?

### Takeaway

Totals can agree with each other and still be wrong. A pending checkout response cannot predict whether a coupon needs a refund.

### Cited Findings

- Read [results.json](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/results.json) at `scores.control`. Under [the experimental ticket](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md), the [rounding control](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/control.patch) passed 1,752 of 2,354 cases. The [grader](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/score.py) counts each predicate at most once per failing case. A case can break multiple predicates.
- The result gives 602 failures. The `cart` predicate checks the discount, amount due and normalized coupon value. It flags 8, missing 594. The `conservation` predicate compares line sums with the cart. It flags 595, missing 7. The `allocation` predicate checks expected line amounts and flags all 602 **for this control**. On `scores.baseline` it flags 1,718 of 1,722 failing cases. No single predicate here guarantees correctness.
- Independently recomputed `scores.control.witnesses.near_half` using exact fractions. The lines cost `3333332432201751.46` and `6666664864403502.93` with quantity one. Multiply their sum by `0.123456789123` and then by 100. The exact discount in cents is `123456755747756497.499999999997`. The [round-once rule](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md) yields `123456755747756497`. The saved cart and sum of allocated lines both give `123456755747756498`. The check for matching sums misses this one-cent difference.
- Grouped [observed.json](../../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/evidence/observed.json) by `pending.Http`, `poll.State` and `receipt`. Of 15 cases, 14 returned 202. Eight ended Confirmed and six Failed. The latter contain four `released` receipts and two `none` (`raceB`, `expired`). One attempt returned 400. In `recovery.unknown`, the intermediate observation is held and Pending, while the final `unknown` row is confirmed. These are different observation times. The [ticket](../../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/ticket/ticket.md) specifies what to retain while the outcome is unknown.

### Inferences

- For a coupon, compute an expected amount independently and inspect each allocation. For checkout, observe the reservation and order before deciding whether a release is due. Record the interim state as well as the final state.
- The checks are ordinary arithmetic and grouped counts. They identify blind spots without needing a fresh agent run.

### Gaps

- Stored summaries do not establish how often these failures occur in practice. [The host](../../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md) did not exercise a real payment provider or broker. The old policy is specific to the trial.

## Which part of Lauren Tan’s implementation fits here?

### Takeaway

Reuse one project-owned entry point and its observations. Check the scope of the driver again when a route, fixture or expected outcome changes.

### Cited Findings

- Read a shallow clone without checkout of [cursor/plugins at aa9d1df](https://github.com/cursor/plugins/commit/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb) on 2026-12-20. [pstack 0.15.51](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/.cursor-plugin/plugin.json) names Lauren Tan. The plugin has an [MIT notice](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/LICENSE). No plug-in code ran.
- [Creation](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/create-verification-skill/SKILL.md) writes a local skill and feature map under `.cursor/skills/`, covering isolation, readiness, actions, side effects, evidence and cleanup. [Maintenance](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/maintain-verification-skill/SKILL.md) uses parallel review, a live exercise and potentially a PR. [No-prose](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/no-prose/SKILL.md) proposes editing agent-facing instructions and evaluating what remains. [The talk](https://ai.engineer/code/2026/talks/lauren-tan) ties this design to reuse across agents. [OpenAI's engineering report](https://openai.com/index/harness-engineering/) also describes local observability and enforced dependency direction.
- Existing [onboarding](../../../../docs-harness/onboarding/README.md) owns flow prerequisites and expected outcomes. [The sync planner](../../../../.agents/skills/harness-retro/scripts/sync_guard.py) treats nested onboarding records and ticket workspaces as project records. [Bug diagnosis](../../../../.agents/skills/matt-diagnosing-bugs/SKILL.md) already asks whether an observation can expose the reported symptom.
- In the [previous mock workspace](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/ticket.md#local-observation), [trial.py](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/trial.py) takes [public cases](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/public.json), compiles the Shared project through .NET with a local feed and stores receipts under scratch. It needs a prepared copy with local configuration. The hidden grader belongs outside the agent workspace.
- [Experiment #146](../../../../harness-improvements/1210-proof-rules-from-100x-in-075.md) on 2026-12-10 removed both proposed rules. In the first replay all four runs used faulty input, with shared-folder contamination within each arm. In the second replay none of the four read #075.

### Inferences

- An on-demand link inside an existing flow would avoid new startup reads. Prefer an existing command reviewed in its implementation. Never execute Markdown or assume that a local command avoids external systems. Keep replay data private. Preserve [authority](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) and the [unit-test rule](../../../../docs-harness/project-constraints/1115-unit-test-authority.md).

### Gaps

- The plugin was a reference implementation. We did not evaluate its host integration, run its agents or audit its dependencies. Base already [adapted blast-radius](../../../../harness-improvements/1205-restore-blast-radius-skill.md). Nothing here warrants a plugin install.

## How large is the startup read list now?

### Takeaway

The cost depends on host and task. Benchmark the text presented to the model separately from measured model usage.

### Cited Findings

On 2026-12-20, ran the [quick session command](../../../../.agents/skills/harness-check/references/json-output.md) on Windows at `E:/personal/base-harness-repo` with the profiles below. Count LF-normalized Unicode characters in AGENTS, INDEX, each distinct [selected path](../../../../docs-harness/INDEX.md#session-retrieval) and the full plain CLI output. Include entries with both a path and a note. The JSON paths matched the plain read list. Exclude the JSON itself, the host's prompt, catalog and task-specific reads after retrieval.

| Model and host supplied to checker | No intent | With `--intent coding` |
| --- | ---: | ---: |
| `gpt-6` / `other` | 24,505 | 24,505 |
| `claude-opus-5-5` / `claude` | 37,327 | 40,443 |
| `gemini-3.8-flash-high` / `agy` | 33,282 | 39,136 |

### Inferences

- Reuse a ticket-specific route. Loading another global checklist would expose its text even on unrelated tasks.

### Gaps

- These are simulated host selections, with no live model comparison. The path length differs from the normalized fixture label in [#207](../../../../harness-improvements/1218-select-workflow-guides-by-intent.md). Neither study measures billed tokens, cache hits or total cost per accepted ticket.
