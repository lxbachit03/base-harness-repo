# Harness Improvement Resource

ID: #176_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Track formal models and detect stale verification evidence
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-formal-verification.md
- harness-improvements/1214-permission-epoch-alignment.md
- harness-improvements/1214-z3-constraints.md
- .agents/skills/formal-verification/SKILL.md
- docs-harness/formal-verification/README.md
- docs-harness/formal-verification/registry.json
- docs-harness/formal-verification/evidence.json
- .agents/skills/formal-verification/scripts/registry.py

## Objective

Register existing formal checks and show which prior results lose their
connection to the working tree when a source, model or other input changes.

## Purposes

- [x] Find the relevant model, claim, procedure and evidence from one place.
- [x] Prevent reuse of outdated evidence and identify the checks to rerun.

## Current State

The User requested phase 3 after committing [phase 2](1214-formal-verification.md).
At `E:/personal/base-harness-repo`, clean `main` at `5faf8ca` was five
commits ahead of origin/main. The full check passed for 175 IDs and 39
mirrored skills. The two Z3 models already pin their policy inputs. The
[Permission Epoch comparison](1214-permission-epoch-alignment.md) also
depends on TLC configurations, a Lean model, Rocq modules, extraction,
replay and the receiver. The skill described stale evidence but had no
common check across these files.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/formal-verification/references/coordination.md:53` — "- **STALE** means the evidence no longer matches the source or inputs." — Check the evidence against the declared inputs before reusing it.

## Proposed Improvement

Keep a versioned registry and compare normalized SHA-256 fingerprints in
a read-only checker. Separate the recorded verdict from freshness. Link
the shared comparison to its prerequisites. Reuse the specialist checks
to establish new evidence. Retire the checker if a common verification
service provides the same scoped, offline checks.

## Scope

Add the on-demand registry and its routes in `docs-harness/`, the checker
and instructions in both copies of `formal-verification`, this record and
its listing. Keep prior evidence, the specialist models, session retrieval,
CI and other work processes unchanged.

## Progress

2026-12-14. Inspected the existing source checks and the inputs of the
four methods before adding the registry.

Added the [catalog and maintenance guide](../docs-harness/formal-verification/README.md)
and a [read-only checker](../.agents/skills/formal-verification/scripts/registry.py).
The two model groups contain six checks. Each result has its own
snapshot. The replay depends on all four worker checks and pins their
specific results. Routed the folder through INDEX and the local folder
guide. Updated the skill and its mirror to consult the registry on demand.

Seeded [evidence](../docs-harness/formal-verification/evidence.json)
from the committed files that contain the earlier results. Compared
each working file with its normalized Git blob. The policy check uses
`5bf68bc`, the individual worker checks use `f80a31d` and their combined
comparison uses `5faf8ca`. No working-tree proof was promoted by default.

## Validation

The original checkout returned `CURRENT` for all six recorded results.
The checker worked from both skill trees. The final scan of 30 disposable
input trees left all 1,051 file digests unchanged.

| Change in a disposable tree | Observed result |
| --- | --- |
| Receiver source | All five worker checks stale. The policy result remained current. |
| TLC configuration, Lean source, Rocq implementation or epoch guards, separately | Only the corresponding check and replay stale. |
| Replay driver | Only replay stale. |
| Shared solver runner | Both Z3 results and replay stale. |
| Missing #058 | Only the policy check stale. |
| Changed claim or removed source in the catalog | The pinned definition no longer matched. |
| New check or missing result | Inconclusive, including dependent checks. |
| Invalid JSON, duplicate key, malformed hash, cycle, unknown dependency, path traversal or unknown model | Exit 2. No fresh verdict issued. |
| BOM and CRLF conversion, unrelated file or restored content | Original freshness preserved or restored. |
| Historical failure with matching files | Current evidence still displayed the recorded failure. |

Initially an invalid UTF-8 input hid unrelated rows. Revised the checker
and reran the case. Only Lean and replay were inconclusive and four
independent rows remained current.

In a copy, added a grant for test writing on implementation alone.
Only the policy evidence became stale. Z3 and cvc5 confirmed a conflict
with #058 on that exact input. Restoring the original file restored the
match and the original refusal. In another copy, Lean checked all 11
declarations after a comment edit. Simulating a new Lean snapshot left
the old combined comparison stale until separately reverified.

A fresh Codex session retrieved the skill and registry guide, then ran
the status command on the checkout and two copies. It reported 6, 4 and
5 reusable results respectively. It identified the Lean change and the
missing rule, proposed Lean before replay and kept the policy case
independent. It asked no additional questions, invoked no prover and
made no changes on the status request.

## Risks

- Updating fingerprints without rerunning the affected claim can hide
  stale proof. Keep inspection read-only and preserve a separate snapshot
  for each result.
- A source match does not establish a theorem. Report the recorded
  verdict, assumptions and scope separately from the file comparison.
- An undeclared dependency cannot invalidate a snapshot. Review source
  additions, tool versions and model coverage when the implementation changes.

## Decision and Result

Keep the registry and on-demand checker. Reviewed the input inventory,
snapshot references, dependency order, mirrored files, documentation,
route metadata, links and diff. The record, findings and full structural
checks passed. The base registry covers declared text files only.

This phase checked previous evidence and exercised focused Z3 and Lean
cases. It did not repeat the complete four-tool pilot or run a live Claude
session. Consumer rollout, automated hooks and CI remain outside scope.
