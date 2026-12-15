# Harness Improvement Resource

ID: #188_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Choose proportionate formal checks for everyday Harness work
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1214-ygz-coupon-formal-verification.md
- harness-improvements/1215-ygz-formal-methods-controlled-trial.md
- .agents/skills/formal-verification/SKILL.md
- docs-harness/formal-verification/README.md
- R&D/formal-methods-skills-research/README.md
- R&D/formal-methods-skills-research/ROADMAP.md

## Objective

Make the findings through phase 12 usable in normal development,
Agent coordination and Harness maintenance. The User asked to pause
further research and standardize current practice now.

## Purposes

- [x] Keep straightforward changes lightweight while protecting relevant evidence.
- [x] Route an actual product rule to an appropriate check and verify its observable effect.
- [x] Preserve a clear boundary between a pilot, a recorded result and a new verification.

## Current State

At E:/personal/base-harness-repo, main was clean at `070f14a`, 17 commits
ahead after #187. Captured the full Registry report before the R&D
roadmap or operational changes. The six checks were CURRENT/PASS,
`worker-authority.tla`, `.z3`, `.lean`, `.rocq`, `.replay` and
`harness-permissions.z3`. They cover declared inputs for the two base
models. The YGZ observations belong to the experiments.

Navigation 1, checks 1, rules 1, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-ygz-coupon-formal-verification.md:133` — "Boolean permission runner alone cannot express the discount arithmetic." — Support reviewed numeric SMT-LIB models with explicit queries and cross-checks.
- `harness-improvements/1215-ygz-formal-methods-controlled-trial.md:129` — "in the C# scores. It gives no basis for a mandatory Harness rule." — Give routine work a clear stopping point while preserving required verification.
- `harness-improvements/1215-ygz-formal-methods-controlled-trial.md:61` — "observer, dependencies and session routing. No YGZ model was supplied." — Route a new application claim to a scoped project model when the catalog has no match.

## Proposed Improvement

Use the existing formal-verification skill for scope and method selection.
Connect current workflows to it and provide one reusable numeric path in
z3-constraints. A complete request can go directly to the relevant check.
The earlier pilots worked with bespoke adapters. Retain native tools when
they suffice and remove redundant guidance if it produces extra work.

## Scope

Shared guidance, existing skills and their mirrors, a local SMT-LIB runner,
the research summary and paused roadmap. No change to grants, automatic
session checks, Registry snapshots, CI, deployments or sample applications.

## Progress

Saved the baseline. Summarized phases 1–12 and kept 13–18 in
[the paused roadmap](../R&D/formal-methods-skills-research/ROADMAP.md).
The [operator guide](../README.md#dùng-formal-methods-trong-công-việc)
links to the methods and their prerequisites.

The [scope decision](../.agents/skills/formal-verification/SKILL.md#decide-the-scope)
is shared by direct coding, ticket-solving and improve-harness. INDEX
routes relevant changes to the Registry guide. Harness-check reports
the scope of saved answers. Routine work keeps native checks.

The [project rule guide](../.agents/skills/z3-constraints/references/project-rules.md),
[runner](../.agents/skills/z3-constraints/scripts/run_smt.py) and
[example](../.agents/skills/z3-constraints/assets/split.smt2) support
numeric models outside the Boolean permission checker. The runner
compares an explicit sequence of solver answers. The caller interprets
the claim and compares the actual implementation. Updated both skill trees.

## Validation

**Native checks.** Used Python 3.14.7 and the local Z3 5.1.0 and cvc5
1.3.4 binaries matching the [phase 12 hashes](../R&D/formal-methods-skills-research/research_notes/ygz-agent-comparison/evidence/environment.json).
No global tools were installed. From the root with the two executable
paths supplied via `Z3_EXE` and `CVC5_EXE` or the matching CLI options,
run the following example.

```text
python -I .agents/skills/z3-constraints/scripts/run_smt.py .agents/skills/z3-constraints/assets/split.smt2 --expect sat sat unsat
```

- Both engines found the 1-cent witness, exposed double rounding and
  excluded a violation on two equal lines priced 1–100 cents. Z3 alone
  and the mirrored runner returned the same answers.
- The runner reproduced the original replies, including witnesses, of
  both engines for L, M and Q in the [phase 12 evidence](../R&D/formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md).
  Expected sequences were `sat sat sat unsat`, `sat sat unsat` and
  `sat unsat sat sat unsat`, respectively. This replays existing models.
  No new YGZ experiment or C# rebuild ran.
- A wrong expected answer returned 1. Wrong counts, invalid input,
  unknown, timeout and a missing requested solver returned 2.
  Initial probes exposed echo text mistaken for an answer and a numeric
  binding named `error` mistaken for a diagnostic. Rechecked both after
  distinguishing query counts, echoed replies and actual error strings.
- The existing permission checker found no overlap on its three actions.
  It retained uncovered cases for edits and delegation. A live implement
  request without test authority still produced only denial for writing tests.
- On an isolated copy, changing the permission JSON made just
  `harness-permissions.z3` STALE. Restoring the bytes restored all six
  CURRENT results. On the working tree the full comparison found zero
  impact and six CURRENT/PASS entries. Existing snapshots stayed intact.
  No general rerun of the TLA+, Lean or Rocq proofs was needed.

**Fresh sessions.** Three independent worker sessions used the changed
guidance without the coordinator's chat. Two disposable consumers each
received 580 Harness files selected by the sync guard. Neither received
the base Registry, R&D tree or previous solver evidence.

1. A static heading correction removed only the extra letter.
   The worker read back the result and checked its diff. It skipped
   formal tooling. An independent tree comparison confirmed the scope.
2. Asked to verify an equal-price split with both solvers, a worker
   identified the missing project catalog, used the project guide,
   ran the example and checked equivalence to the Python expression.
   The worker and coordinator each observed all 10,200 valid price and
   discount pairs without a discrepancy. No files changed. Coverage
   excludes caller validation, unequal prices and longer carts.
3. A status-only worker used the full formal rows, found six recorded
   passes and correctly declined to infer YGZ pricing coverage. It ran
   no solver. This worker reported an unknown model ID for session
   routing. The coordinator's gpt-6 route also had no add-on.

No session needed another User decision. Reviewed links, changes, the
record, findings, mirror parity and ordinary and formal Harness checks.
The exercise covers routing and tool behavior on this host.

## Risks

Keep solver answers tied to a reviewed property. Check the same inputs
against the implementation before making an implementation claim.
Use explicit authority for setup, retained evidence and external actions.

## Decision and Result

Decision: keep the shared selection guidance and numeric path for
on-demand use. Use project checks for ordinary changes. Report a gap
when a required proof is unavailable. Solver answers alone do not
justify a production claim. The research roadmap remains paused.
