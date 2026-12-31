# Superpowers 7.1.0 and BASE at 5a72397

Read 2026-12-31. [Pinned upstream](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) and [BASE routing](../../../../docs-harness/INDEX.md). Local counts below use the pre-study checkout on that date.

## 1. Which work is duplicated?

### Takeaway
Keep the existing boundary between permission and execution. A reviewer can challenge an extra feature without installing another workflow.

### Cited Findings
- At 5a72397, git ls-files returned 4,521 tracked files including 1,966 Markdown and 130 SKILL.md files. The 65 immediate .agents skills have 65 .claude counterparts. None of the 15 upstream directory names collided. See [BASE](../../../../.agents/skills/) and [upstream](https://github.com/obra/superpowers/tree/522986d/skills).
- [#117](../../../../harness-improvements/1205-anti-overengineering-rules-in-075.md) already merged scope rules into [#075](../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md). It declined a separate three-pass diff review after the coupon comparison. [cross-review](../../../../.agents/skills/cross-review/SKILL.md) covers outside review. [matt-diagnosing-bugs](../../../../.agents/skills/matt-diagnosing-bugs/SKILL.md) covers debugging.
- [Execution](https://github.com/obra/superpowers/blob/522986d/skills/executing-plans/SKILL.md#L35-L47) decides ambiguities locally subject to four stops. [#074](../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md) defers missing product intent. [#009](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) reserves commits and external actions. [#058](../../../../docs-harness/project-constraints/1115-unit-test-authority.md) reserves unit-test writing.

### Inferences
- An unresolved coupon threshold policy must still go to the user. Use a plan ledger for implementation choices only. No reader-denying hook was observed in the [trial](trial.md).

### Gaps
- Host discovery does not establish precedence in an interactive conversation.

## 2. Which alternative fits?

### Takeaway
Compare plain task packets, existing BASE rules and a short review reminder before adding a plugin.

### Cited Findings
- [Paired task records](runs.csv) and [trial](trial.md) show equal correctness in the small scoped sample. [External comparisons](round2-trust.md) use different problems and versions.
- [Upstream scripts](https://github.com/obra/superpowers/tree/522986d/skills/subagent-driven-development/scripts) preserve commit ranges and per-plan state in the [fixture](trial.md).

### Inferences
- The strongest incremental candidate is a range-aware review with fresh verification when one task spans commits. BASE can apply that manually.

### Gaps
- No comparison of live independent reviewers, multi-session recovery or feature delivery across services. Treat a larger comparison as a separate decision.
