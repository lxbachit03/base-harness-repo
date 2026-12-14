# Harness Improvement Resource

ID: #181_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Evaluate CI checks for formal evidence and selective verification
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-consumer-registry-ownership.md
- docs-harness/formal-verification/README.md
- .agents/skills/formal-verification/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-retro/scripts/sync_guard.py

## Objective

Evaluate which parts of the registry and formal verification workflow
can run unattended on pull requests and which need a full proof environment.

## Purposes

- [x] Assess whether CI can detect invalid or stale evidence reliably and at a practical cost.
- [x] Identify the conditions for adopting these checks in the base and consumer repositories.

## Current State

The User requested phase 7 after [#180](1214-consumer-registry-ownership.md).
At `E:/personal/base-harness-repo`, clean `main` at `6d6b547` was ten
commits ahead of origin/main. Saved the pre-edit report. All five
`worker-authority` checks and `harness-permissions.z3` were CURRENT with
recorded PASS. None models CI decisions. No tracked GitHub Actions
workflow was present. The earlier consumer uses service pipelines and
keeps shared Harness tools outside its tracked project data.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `docs-harness/formal-verification/README.md:82` — "A recorded failure is still a failure." — Check a current failure with both CLIs before selecting a CI command.
- `docs-harness/formal-verification/README.md:126` — "check can disappear from the current selection and still need review." — Compare against the target revision and exercise loss of coverage.

## Proposed Improvement

Try a read-only check first. Compare it with explicit solver, proof
and replay procedures selected through the formal skill. Measure both
cost and missed outcomes before recommending any required check.

## Scope

This record and its listing. Use local clones and disposable outputs.
Leave workflow files, services, branch settings, real consumer files,
models and evidence unchanged.

## Progress

2026-12-14. Reviewed the existing CLI contracts, recorded input paths,
available local tools, repository layout and pipeline triggers.

Used isolated clones of `6d6b547` and the synthetic Git consumer from
#180. Git refused a direct local clone of the base on this volume.
Cloning from a local Git bundle preserved the exact revision without
changing Git configuration. Recorded return codes, JSON reports and
timings outside the checkouts. Injected faults only in disposable copies.

## Validation

### Clean checkout

The base had six matching results. The consumer had the project registry
and its evidence but lacked the installed solver runner. Registry returned
STALE (1) and Harness status lacked INDEX (2). A trusted copy of the
[guard](../.agents/skills/harness-retro/scripts/sync_guard.py) selected
574 shared paths and skipped 122, including the base pair. Checked for
collisions with tracked files before copying. All six consumer files
kept their original bytes. The second scan found one CURRENT/PASS result
and five project paths in Git.

Both repositories passed on Windows with Python 3.14.7 and Git 2.56.1.
Repeated the clean-clone status procedure inside a cached, network-disabled
Linux amd64 container with Python 3.11.2 and Git 2.39.5. Both passed.
The Linux run used a separate trusted checkout and a read-only bundle
mount. These were local processes, not hosted pipeline runs.

### Decision controls

The 19 cases below used a trusted copy of both checkers. Exit codes for
the two commands are independent. Artificial verdict changes exercised
reporting only. Every altered input was restored.

| Case | Registry | Harness with formal status | Interpretation |
| --- | --- | --- | --- |
| Clean, documentation, unregistered code, restoration (4) | 0 | 0 | No impact on registered inputs. Review the actual diff separately. |
| Policy source, model whitespace, Lean source, constraint #058 (4) | 1 | 1 | Stale. Lean also affected replay. #058 affected only the policy check. |
| Untracked model or broken INDEX link (2) | 0 | 1 | Git or structural drift, independent of proof. |
| Current recorded FAIL | 0 | 1 | A freshness-only job missed the failure. |
| Current recorded INCONCLUSIVE | 0 | 2 | Missing assurance. |
| No snapshot, empty catalog, malformed JSON, missing evidence file or another checkout's baseline (5) | 2 | 2 | Preserve diagnostics. A failed comparison still allowed the separate status report. |
| Removed a check and its snapshot | 0 | 0 | Five current passes remained. JSON impact showed the removed check. |
| First registration after an empty baseline | 0 | 0 | New claim. Reran the solver and reproduced its record. |

A small decision procedure on the actual reports identified seven drift
cases, six inconclusive cases, one removal, one registration and four
cases with no registered impact. Treat absence of impact as a scope
statement. The real range `c3a6fec..6d6b547` changed 18 files, including
three canonical checker or sync scripts, with zero modeled impact. Give
changes to the verification tools their own review and regression checks.

A fresh Codex worker independently inspected the removal using the skill,
guide, Git diff and both CLIs. Both exited 0. The worker identified the
loss of `harness-permissions.z3`, recommended review and left every file
unchanged. It needed no further questions or solver invocation.

### Cost and proof

Five local runs per command, median seconds with installed tools. Baseline
capture, checkout, tool installation and agent time are outside the
Harness status measurement.

| Procedure | Base | Synthetic consumer |
| --- | ---: | ---: |
| Registry JSON | 0.133 | 0.092 |
| Harness formal status with full output and an existing baseline | 0.759 | 0.543 |
| Z3 and cvc5 on the local policy | 1.005 | 0.402 |

The [formal skill](../.agents/skills/formal-verification/SKILL.md)
selected the existing procedures for six checks. One serial run took
60.5 s with cached dependencies. The figures below are seconds per step,
including process startup. This is an observation on one machine.

| Procedure | Seconds | Evidence |
| --- | ---: | --- |
| TLC 2.19, Java 25.0.3 | 4.22 | 30,487 distinct states and 19 constrained trace states, no violation within the existing bounds. |
| Z3 5.1.0 and cvc5 1.3.4 | 1.84 | Both models excluded conflicts. The permission model still leaves some edits and delegation uncovered. |
| Lean 4.36.0 | 6.49 | All 11 declarations passed the axiom audit. |
| Rocq 9.2, Stdlib 9.1.0, OCaml 4.14.2 | 14.91 | Ten theorems and the extracted step closed. Kernel check reported no axioms. |
| Extraction and SQLite replay | 23.39 | Rebuilt from source, compared both extractions and matched 4,449 steps across 103 histories. |
| Cross-model comparison | 9.66 | Z3 and cvc5 agreed on 3,437 decisions. Lean matched 3,359, excluding 78 missing rows. |

Used the [alignment commands](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>)
and the [Rocq verifier](../.agents/skills/rocq-proofs/scripts/verify.py)
with the pinned image from the pilot. The weakened TLC control violated
`RegrantNeedsNewOrder`. Z3 and cvc5 found the deliberate older-order
conflict. The original models passed again. Missing Z3 or Lean returned
2 while status still reported the recorded passes. A whitespace edit
made the consumer model stale. Its solver reproduced the decisions but
freshness remained STALE without an evidence update.

## Risks

- Exit 0 can hide a removal. Require review for removed checks, changed
  claims, new evidence and verification tool changes. Preserve the
  original reports for comparison.
- A clean runner can lack shared dependencies. Provision a reviewed,
  pinned Harness separately. Keep the project data intact. Run only
  reviewed procedures in isolated jobs with no deployment authority.
- Service path filters can omit evidence-only changes. The sampled
  consumer pipeline listed service and library paths. Evaluate registry
  changes in a separate validation job. Actual server policies are unknown.

## Decision and Result

**Keep as an advisory CI candidate.** No merge requirement or pipeline
was enabled. Measure hosted costs, missed changes and unrelated drift
before making an individual check required.

1. Use a separately pinned tool checkout. Capture the target report and
   inspect the proposed revision in the same disposable checkout path.
   In consumers provision the matching Harness for both revisions. Save
   the baseline outside that path. Never substitute an empty successful
   report for a missing baseline.
2. Run the [status procedure](../docs-harness/formal-verification/README.md#harness-status)
   with `--root`, `--formal --full --baseline`. Also collect the registry's
   `--json --baseline` report. Keep each exit code and the revision IDs.
   Treat 2 or a missing report as incomplete, 1 as needing diagnosis.
   Even at 0 inspect every impact entry with `after` equal to JSON `null`.
   A removal needs an explicit decision before an automatic pass.
3. Use the skill for method selection and interpretation. CI can run
   fixed, reviewed commands for affected claims and prerequisites.
   Rerun the complete comparison on a schedule or on shared model changes.
   Publish diagnostics separately from versioned evidence. Never let a
   status job refresh snapshots or authorize a merge by itself.
4. For the GitHub base, start with an optional pull request check.
   If required later, avoid skipping the whole workflow by path as
   [GitHub documents](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax).
   For Azure Repos, evaluate a separate optional
   [build validation policy](https://learn.microsoft.com/en-us/azure/devops/repos/git/branch-policies?view=azure-devops#build-validation)
   on the target branch. [Azure Repos PR triggers](https://learn.microsoft.com/en-us/azure/devops/pipelines/repos/azure-repos-git?view=azure-devops#pr-triggers)
   depend on branch policies.

Reviewed the record, routing, links, IDs, mirrors and diff. The base
retained six CURRENT/PASS results with zero impact. Hosted runners, cold
tool installation, live pull requests, merge policies, billing and
production-sized consumer performance remain unmeasured.
