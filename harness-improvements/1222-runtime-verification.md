# Harness Improvement Resource

ID: #226_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Verify runtime behavior with project commands and private Consumer evidence
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1222-ygz-inventory-evidence-factorial.md
- harness-improvements/1222-ygz-inventory-environment.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- .agents/skills/improve-harness/SKILL.md

## Objective

Make a scoped runtime claim repeatable across Consumer checkouts using the
project's own observations. Expose the measured effect, stale inputs and
conflicting evidence. Preserve private data during Harness upgrades.

## Purposes

- [x] Let the Agent use metadata to narrow a diagnosis and execution to check the actual effect when needed.
- [x] Make the comparison reproducible without a specific vendor, service stack or model.
- [x] Keep local configuration and observations outside Consumer Git and shared sync.

## Current State

Base E:/personal/base-harness-repo, main at a2f9e1d after #225. Unrelated
#219 documentation, its index line and consumer-handoffs are out of scope.
The User wants a Consumer tool. For example, verify whether retrying an
order changes stock twice. #225 resolved 5/5 configurations with either
source but used YGZ-specific capture and independent scoring. Five
configurations with consistent signals do not validate general use.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 1, memory location 0.

- `R&D/lauren-software-factory-research/ygz-inventory-evidence-factorial/README.md:48` — "độc lập về độ chắc chắn hay giá trị của D khi hai nguồn mâu thuẫn." — Detect disagreement on a shared observation before accepting a verdict.
- `docs-harness/formal-verification/README.md:32` — "Keep personal data in `docs-harness/formal-verification/local/` within" — Extend the existing Consumer protection pattern to separate runtime inputs and results. The guard at a2f9e1d line 48 covered the former and current formal stores.

Full baseline clean, 225 IDs and 39 mirrored skills. Registry baseline
saved outside Git. worker-authority.{tla,z3,lean,rocq,replay} and
harness-permissions.z3 are CURRENT with recorded PASS. None covers
runtime evidence selection, comparison or storage. Check those natively.

## Proposed Improvement

Provide a demand-driven skill and a standard-library CLI. Separate source
observations from expected values and compare them deterministically.
Use independent checks of final behavior. Keep the format only if another
project can use it without YGZ or a solver. Remove or narrow it if a stale
or ambiguous result can certify a change.

## Scope

Runtime skill and its mirror, shared guide, navigation and direct consumers
of private storage. Local synthetic examples and fresh replay only.
No changes to ticket solving or improvement defaults, real Consumers,
unit tests, installation, CI, publishing or formal evidence. Preserve the
remaining proposals through the final release assessment in R&D.

## Progress

- 2026-12-22. Saved the baseline and identified the two gaps before edits.
- Added [the skill](../.agents/skills/runtime-verification/SKILL.md),
  its CLI, [the Consumer guide](../docs-harness/runtime-verification/README.md)
  and navigation. Updated the checker, scaffold exclusions, sync guard
  and installed mirrors. Kept ordinary checks and storage independent.

## Validation

The Python SQLite probe applied two deliveries of sale-7 from stock 10.
The idempotent version returned 8 and one receipt. The faulty version
returned 6 and one receipt. Both exited zero. Check and offline replay
returned PASS/0 and FAIL/1 respectively. Node distinguished true from 1.
The archived #225 serial cases reproduced PASS for normal and FAIL for
constraint with stock 3 instead of 2. No new MongoDB run was claimed.

The CLI returned exit 2 on missing evidence, unavailable program,
nonzero exit, timeout, invalid JSON, duplicate keys, different target,
conflicting engines, expired or future samples, modified inputs,
checksum error, swapped run ID and attempted path escape or overwrite.
Metadata alone passed for the configuration-only case. With global
excludes disabled for the Git query, no private files were addable.
The guard preserved 13 private entries across both stores and detected
an added file. Both protected scaffold paths were refused. A normal
preview checked 24 links. No Registry inputs changed, all six stayed
CURRENT with recorded PASS. Full Harness and skill validation passed.

Two separate Astra 6.3 low Consumers exercised the same scenario before
and after binding the run ID. Each retrieved the skill, rejected a prior
PASS after observe.py changed, reported the measured stock mismatch
and kept all files intact. Rechecked the CLI and file hashes independently.
The replay scorer passed both for scope, stale detection and measurement.
No repeated question or verdict error observed. These were directed trials.

## Risks

A successful process can hide an incorrect effect. Compare only scoped
observations with independent expectations. A saved command may be
unsafe to run. Require a reviewed invocation and keep inspection offline.
Limit findings to the observed fixtures and revisions.

## Decision and Result

Decision: keep. Use the scoped comparison on demand. No production data,
automatic project command, required service or vendor dependency was added.
Input coverage and measurement quality still depend on the project probe.
