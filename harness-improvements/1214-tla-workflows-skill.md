# Harness Improvement Resource

ID: #169_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check workflows with TLA+ and coordinate worker orders by permission epoch
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- .agents/skills/tla-workflows/SKILL.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- docs-harness/harness-constraints/1120-session-role-and-judgment.md

## Objective

Give an agent two independently usable workflows in `tla-workflows`. Check a bounded
design with TLC, or coordinate a worker assignment whose authority can expire.

## Purposes

- [x] Reuse TLA+ for workflows beyond the permission experiment.
- [x] Carry a permission epoch from dispatch to result acceptance. Require a new order
  after regrant, even when the same worker, action and target return.

## Current State

On 2026-12-14 the User selected both general workflow verification and worker
coordination after the two-worker pilot. Baseline at `D:/repos/base-harness-repo`
was `main` at `6e3e630`, ahead of origin/main by three commits. Six untracked
research files under `R&D/formal-methods-skills-research/` were already present.
The full check passed with 168 resources, 34 mirrored skills and 263 files.

The pilot used TLC 2.19 on Windows and a cooperative SQLite receiver. The two
Codex workers made ten requests with epoch checks. Two succeeded and eight
were denied. The comparison without an epoch check admitted the old order.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `Get-Content -LiteralPath './worker-epoch-live/comparison.csv' -Encoding UTF8` — "57,control,w1,Attempt,C1,POSTED,1,1828166358229340350,oldOrderBlocked,expected divergence,oldOrderExecuted" — Check the assigned epoch inside the receiver's write transaction. Preserve the failing design as a TLC control.

## Proposed Improvement

A reusable TLC runner can make bounded results and counterexamples inspectable.
A local order ledger can reject stale submissions even after the target is restored.
The pilot used one trusted receiver. It provides no evidence about external systems
or hostile workers. The skill owns both workflows. Retire a helper if the host
provides its operation and the same observable checks.

## Scope

The new skill under `.agents/skills/`, its byte-identical Claude mirror, this record
and its index entry. Keep session retrieval, host configuration, grants and
existing research files unchanged.

## Progress

2026-12-14. Recorded the baseline before creating the skill. Initialized
[tla-workflows](../.agents/skills/tla-workflows/SKILL.md) with skill-creator.
Kept automatic discovery and split the two procedures into on-demand references.
Mirrored the nine files under `.claude/skills/tla-workflows/`.

Reused our pilot model, base configuration and scope-only control. The new
[TLC runner](../.agents/skills/tla-workflows/scripts/tlc.py) uses Java directly.
It stores evidence outside the skill. The [order ledger](../.agents/skills/tla-workflows/scripts/epoch.py)
uses the Python standard library. Each new grant invalidates older orders.
Only submission of the local result reference is serialized with the grant check.

## Validation

2026-12-14 on Windows, with all generated models, grants and results in scratch.

- Python 3.14, JetBrains Runtime 25.0.3 and TLC 2.19 from tla2tools.jar 1.7.4.
  The restored worker model completed at 1,012 distinct states. A wider
  configuration with three workers and three grants completed at 25,127.
  The control violated `RegrantNeedsNewOrder` on grant, issue, revoke,
  regrant and attempt. The reachability probe showed a fresh order succeeding.
- Separate models returned exit 1 for deadlock and temporal violation.
  Missing JAR, invalid configuration and a one-second timeout returned
  inconclusive with exit 2. A liveness check using a local module in a path
  containing spaces completed. The runner refused to overwrite its evidence.
- A fresh Codex worker retrieved the order reference and exercised the
  coordinator commands on task k9. It rejected late R1 after regrant.
  A fresh status process showed a closed task with only R2 accepted.
- A separate native worker checked two assigned orders in two rounds.
  The coordinator rejected the original during revocation and after regrant,
  including a relabeled epoch. Task, worker, action and target mismatches
  were rejected. Two concurrent submissions of the new `total-96` result
  yielded one acceptance and one duplicate denial. Closing was terminal.
- A fresh modeler used the skill for a two-item cancellation queue. A
  duplicate assertion inside `TypeOK` initially masked the intended property
  name in the weakened model. Revised the guidance to separate domain checks
  and isolate the named claim before declaring a control successful. The rerun
  reached processing with a positive witness. Removing the cancellation
  guard exposed `NoCancelledProcessed` on Cancel(A) followed by Process(A).
- Both skill copies passed skill-creator's `quick_validate.py`. The host
  lacked PyYAML, so validation used a checksum-verified wheel from scratch
  without installing it. The helpers themselves need no third-party Python
  packages. Reviewed the diff, links and matching file bytes. No replay
  needed further user input.

## Risks

- A bounded result can hide missing behavior. Require a reachable positive case
  and a failing variant that exercises the intended property.
- A worker may treat a preflight as authority. The receiving system must check
  the current grant at the effect and reject expired orders.
- A shared file cannot authenticate its callers. Limit the local ledger to
  cooperative handoffs and identify the actual receiver for separate effects.

## Decision and Result

Keep both paths. The queue rerun completed at 20 distinct states before and
after restoring the guard. A fresh process recovered the correct order result
after revocation and regrant. The findings, record and full Harness checks
passed with 169 routed resources and 35 mirrored skills.

The replays invoked the skill by name on Codex. Automatic selection on a new
host, caller authentication, Herdr integration and remote writes were not
tested. The SQLite ledger covers cooperative local acceptance only.
