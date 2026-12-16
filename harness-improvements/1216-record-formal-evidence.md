# Harness Improvement Resource

ID: #194_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Capture verifier runs and validate Formal Registry evidence before recording
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- docs-harness/formal-verification/README.md
- .agents/skills/formal-verification/scripts/registry.py
- .agents/skills/harness-check/scripts/harness_check.py
- harness-improvements/1214-formal-verification-registry.md
- harness-improvements/1215-private-consumer-verification.md

## Objective

Generate a snapshot for one reviewed check from an actual verifier
run. Validate it before replacing the selected evidence and leave
inspection read-only.

## Purposes

- [x] Eliminate hand copying of source, model and dependency hashes.
- [x] Prevent a stale run or tool failure from becoming fresh proof.
- [x] Preserve unrelated results and private consumer data.

## Current State

Clean main at `b7ac3fa` in E:/personal/base-harness-repo, 24 commits
ahead. The User chose #194 after #193. Saved the full pre-edit report.
The five worker-authority checks and harness-permissions.z3 were
CURRENT with recorded PASS. Their 56 fingerprints cover the pilots.
They do not establish the correctness of the recording process.

The inspector already computes normalized hashes and dependency order.
The guide still requires manually composing evidence.json. A status
report offers no proof that a verifier ran on those inputs.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-formal-verification-registry.md:117` — "Updating fingerprints without rerunning the affected claim can hide" — Bind each new snapshot to a captured run and recheck its inputs.
- `harness-improvements/1214-formal-verification-registry.md:68` — "snapshot. The replay depends on all four worker checks and pins their" — Assemble fingerprints and prerequisite references from the inspector.

## Proposed Improvement

Extend the Registry CLI with explicit run capture, preview and recording.
Use the same validation for proposed and saved data. The Registry guide
owns this procedure. Retire the capture step if the verifier supplies
equivalent bound evidence directly.

## Scope

Formal verification and status tools, both skill trees, their guides,
this record and its index. Exercise writes on disposable copies. Preserve
the live catalog, evidence, model files, specialist runners and CI.

## Progress

2026-12-16. Inspected the catalog, evidence format and local verifier
contracts before changing the Registry. Added `--capture`, reviewed
`--record` previews and explicit `--write`. Reused the inspection path
to build and check fingerprints. Bound receipts to the checkout, HEAD,
working inputs, prerequisites and prior result. Preserved version 1
entries. Updated both skill trees, the Registry guide, status wording
and the consumer example.

## Validation

**Verifier runs.** Exercised capture and review with the registered
specialists. Only disposable stores received writes.

| Check | Observed evidence |
| --- | --- |
| `harness-permissions.z3`, `worker-authority.z3` | Z3 5.1.0 and cvc5 1.3.4 found no conflict across three policy actions and two order actions. A filtered query could not certify the policy. |
| `worker-authority.tla` | TLC 2.19 completed searches with 30,487 and 19 distinct states. Preview accepted the two runs together. The scope-only control violated RegrantNeedsNewOrder and could not support PASS. |
| `worker-authority.lean` | Lean 4.36.0 checked all 11 targets. |
| `worker-authority.rocq` | Rocq 9.2 closed ten theorems. Its normal kernel summary on stderr initially gave INCONCLUSIVE. After narrowing the accepted summary, review succeeded with no axioms. |

**Recording and invalidation.** A base copy kept five unrelated entries
when one result changed. A private consumer used the split arithmetic
model twice to exercise a dependency. Both solvers returned sat, sat,
unsat. With both halves rounded down, Z3 found a lost cent at discount
1 and cvc5 at discount 3. The recorder refused PASS. Harness status
reported drift for FAIL and an error for a missing solver recorded as
INCONCLUSIVE. Neither result could support a dependent. After restoring
the model, recording the prerequisite left its dependent STALE until
a new run restored both to CURRENT with recorded PASS.

**Refusals.** Changed sources, models, definitions, runners, notes,
prerequisites, a different checkout, a status report, altered receipts
and a newer result all blocked writes. Changing a source during TLC
prevented receipt creation. Two simultaneous writers produced one
winner. A changed saved verdict failed inspection. With user Git ignores
disabled for the trial, the private ignore rule protected the store.
Removing that rule exposed the files and blocked recording.

**Fresh replay.** A new worker retrieved the guide, captured the real
split run and reviewed the expected answers. Preview left all private
files intact. Writing changed only `local/evidence.json`. Repeating the
write preserved the hash and modification time. No repeated questions
or errors. Clarified proposed freshness after the worker's feedback
and repeated preview, write and identical retry on a disposable copy.

**Repository.** Routing, IDs, links, mirror, finding, record and diff
checks passed. The full formal comparison found no changed checks.
All six live entries retained CURRENT with recorded PASS. Both live
JSON files remained byte-identical.

## Risks

Matching bytes alone cannot establish coverage. Require review of the
claim, verifier output, scope and limitations before saving a verdict.
Receipts can include local paths and output. Keep them private.
Checksums detect accidental changes and provide no authentication.

## Decision and Result

Decision: keep. The recorder removes manual hash copying and blocks
stale or unsupported promotions. The trials exercised the recorder and
specialist results. They did not repeat the full cross-model runtime
comparison or run application code. A custom replay with only free-text
output needs a reviewed adapter before it can support a recorded PASS.
