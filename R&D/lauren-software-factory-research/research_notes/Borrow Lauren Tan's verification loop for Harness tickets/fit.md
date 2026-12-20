# Lauren Tan (@poteto) and the gap between ticket checks and product behavior

Read on 2026-12-20 in Bangkok. Compared the [2026-12-07 post](https://x.com/poteto/status/2130046873268334977) via its [public mirror](https://allahabadi.dev/hot-toast/2026-12-09/skip-software-factory-use-checks-you-own/) with [Base 2.1.0](../../../../CHANGELOG.md) at `c5ce828`. Local observations below use that date and revision. Historical trials retain their own dates.

## How far does each practice reach?

### Takeaway

Base already separates inexpensive checks from questions that need judgment. Its most reusable technical precedent is comparing an independent expectation with a real implementation.

### Cited Findings

- **Codebase shape.** [Codebase Design](../../../../.agents/skills/matt-codebase-design/SKILL.md) favors small interfaces with explicit invariants. [Blast Radius](../../../../.agents/skills/blast-radius/SKILL.md) asks for a critical assumption exercised against real code. Its [MIT attribution](../../../../.agents/skills/blast-radius/LICENSE-pstack.md) identifies Tan's pstack as the source.
- **Static analysis.** `git ls-files` in the [Base tree](../../../../) counted 1,435 tracked files, including 954 Markdown and 92 Python files. The [full checker](../../../../.agents/skills/harness-check/scripts/harness_check.py) exited 0, routed 211 IDs and matched 39 skills across two trees, 300 identical files per tree. It checks Harness structure. Product type errors and forbidden imports require project tools.
- **Testing.** The [2026-12-15 YGZ comparison](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md) compared real C# outputs with an independent rational calculation. The [saved scores](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/results.json) show 632 of 2,354 baseline cases passed. A deliberately faulty rounding strategy passed 1,752. All six drafts and finals passed every case. In the [negative control](../../../formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/control.patch), the algorithm allocated a one-cent discount across two equal lines as `[1, 1]`. The experimental rule expected `[1, 0]`.
- **Formal methods.** The [catalog](../../../../docs-harness/formal-verification/registry.json) and [six saved PASS verdicts](../../../../docs-harness/formal-verification/evidence.json) cover worker authority and Harness permissions. [Method selection](../../../../.agents/skills/formal-verification/SKILL.md#select-by-evidence) distinguishes bounded state exploration, constraint solving and proofs under assumptions. Implementation claims still require comparison.
- **Runtime.** [YGZ recovery on 2026-12-15](../../../../harness-improvements/1215-ygz-pending-checkout-recovery.md) matched 15 local scenarios. These included pending checkout, cart restoration despite duplicate replies and eventual coupon settlement. The exercise used PostgreSQL, Marten and in-memory MassTransit. Real broker delivery, authenticated gateway traffic and provider callbacks remain unverified.
- **Feedback.** [Harness improvements](../../../../.agents/skills/improve-harness/SKILL.md) require relevant fresh replay. [Offline scoring](../../../../.agents/skills/improve-harness/references/replay-scoring.md) accepts reviewer observations and flags missing evidence. Citations are labels. The [CI study](../../../../harness-improvements/1214-formal-verification-ci-pilot.md) stopped at advice.
- **Judgment.** [Task authority](../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md) and [ticket rules](../../../../docs-harness/tickets/README.md) reserve scope, acceptance decisions and closure authority. A required User decision cannot become a default just because checks pass.

### Inferences

The [2026-12-15 trial](../../../../harness-improvements/1215-ygz-formal-methods-controlled-trial.md) measured median review times of 86.3 seconds for ordinary review and 167.7 seconds with SMT. Perfect drafts left no measured headroom. A matched trial with seeded defects and clean controls would test detection and false alarms.

### Gaps

This review inspected saved results. It did not rerun solvers, C# services or hosted CI. The YGZ rounding rule was experimental. Product owners must confirm the rule before use.

## What would make a ticket easier to verify?

### Takeaway

The [solve workflow](../../../../.agents/skills/ticket-solving/SKILL.md#solve) already asks for evidence per affected criterion. A reviewer still has to determine whether the evidence is relevant and current.

### Cited Findings

- In [the checker](../../../../.agents/skills/harness-check/scripts/harness_check.py), `check_ticket_evidence` checks populated sections and flags unchecked boxes for review. Running `--ticket docs-harness/tickets/completed/TBD-code-graph-pilot-ygz --check-resolution` returned 0 with the [unchecked scope item](../../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket.md#acceptance-criteria) and [illustrative U4 default](../../../../docs-harness/tickets/completed/TBD-code-graph-pilot-ygz/ticket-DoD.md). This matches the [intended behavior](../../../../harness-improvements/1216-ticket-lifecycle-and-dod.md). Neither notice establishes a product failure.
- [Session routing](../../../../docs-harness/INDEX.md#session-retrieval) distinguishes Claude Code and Antigravity. Codex and OpenCode use `other` with non-Claude models. The [runner](../../../../.agents/skills/improve-harness/scripts/replay_arms.py) launches Claude CLI. [Other hosts](../../../../harness-improvements/1216-score-agent-replays.md) can supply common records. The [2026-12-18 comparison](../../../../harness-improvements/1218-select-workflow-guides-by-intent.md) measured 9.0%–26.8% shorter lookup input in characters across six configurations. Token costs and live host parity remain unmeasured.
- [Consumer storage](../../../../docs-harness/formal-verification/README.md#consumer-setup) keeps personal evidence under ignored `local/`, protected during sync. Routine checks require no Registry setup.
- The [formal recorder](../../../../harness-improvements/1216-record-formal-evidence.md) rejects changes to declared inputs and dependencies between capture and recording. It requires a reviewed adapter for custom replay output. A checksum alone cannot establish that a check covers the claimed behavior.

### Inferences

Pilot one ticket using existing [Validation](../../../../docs-harness/templates/ticket.md#validation) space. Pair each required claim with its source, expected and observed result, reviewed command, input revision or fingerprint, and a private evidence reference. Check a bad case and a good case independently. Treat absent or stale support as inconclusive. Keep a waiver separate from a passing observation.

Use a reviewer or an independent observer to supply the measured result. Keep the ticket checker read-only. Never execute commands copied from ticket text. This preserves the [existing separation](../../../../docs/PHILOSOPHY.md) between repeatable checks and decisions.

### Gaps

The pilot would add no startup reads, installed dependencies, hooks or external data transfer. Its review cost and error detection need measurement. Run only authorized checks, keep private captures local and respect [unit-test authority](../../../../docs-harness/project-constraints/1115-unit-test-authority.md).
