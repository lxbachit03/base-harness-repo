# Harness Improvement Resource

ID: #222_IMPROVE_HARNESS_1221
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Repeat the blind YGZ inventory comparison at medium effort
CREATED: 2026-12-21
STATUS: completed
REFERENCES:
- harness-improvements/1221-ygz-inventory-feedback-medium.md
- R&D/lauren-software-factory-research/ygz-inventory-repair-feedback/protocol.md
- R&D/lauren-software-factory-research/ygz-inventory-feedback-medium/README.md

## Objective

Repeat #221 at the User's requested Astra 6.3 medium effort on the
same blinded YGZ inputs. Compare access to Runtime Verification within
#222 and match each submission with #221 (medium) and #220 (max).

## Purposes

- [x] Check whether detection, repair, regression and control results recur at medium effort.
- [x] Measure variation in token usage and time against both earlier runs.

## Current State

Base E:/personal/base-harness-repo on main at 72a1ff1, ten ahead and
three behind origin/main. Leave the independent #219 files, Claude
mod edits and Consumer handoffs in place. YGZ is clean at b144931.
The five worker-authority checks and harness-permissions.z3 are
CURRENT with recorded PASS. None covers inventory correctness.
#220 and #221 each returned 10 PASS. All diagnoses were correct before
the first check. Each configuration had only one run per variant.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1221-ygz-inventory-feedback-medium.md:94` — "One session per condition, visible example inputs, nonconcurrent" — Match a second medium run to each original task and report variation alongside results from max.

## Proposed Improvement

Test whether the same technical results recur with fresh participants.
Shared hardware, visible examples and run order may affect time or usage.
Use the R&D study for comparison only. Withhold conclusions for any
unmatched inputs or missing observations.

## Scope

This record, its routing entry, `R&D/lauren-software-factory-research/ygz-inventory-medium-replication/`
and temporary local copies. Keep both prior studies and YGZ unchanged.

## Progress

2026-12-21. Audited #221 and committed it as 72a1ff1. Froze the
[protocol](../R&D/lauren-software-factory-research/ygz-inventory-medium-replication/protocol.md)
and [input manifest](../R&D/lauren-software-factory-research/ygz-inventory-medium-replication/lock.json)
before dispatch. Manifest SHA-256
`d58f1de2a03282222a318b32b3ccee771840762fc28b9f743eaf250ccdb602f5`.
The ten original assignments, input tree digests and 192 packages
matched both trials. Each pair shared 451 files including the public
examples. Only B received the database launcher.

The initial scratch volume used exFAT with rounded write times. Prepared
all ten workspaces on NTFS before launching any session. Archived Base
ed7862f supplied startup material. The 46-minute pause between waves
three and four occurred after both control submissions. No session was
replaced. Removed the temporary image and both scratch directories.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-medium-replication/README.md)
links every submitted diff, public and hidden history, diagnosis and
review. All ten independent sessions used gpt-6.3-astra at medium,
retrieved the ticket and submitted three ordered notes on time. All
five B sessions exercised the tool and read the MongoDB results. No A
session had access. Checked command scope, note digests, timestamps,
source hashes and submitted edits. No repeated questions, shell errors
or missing attempts. A made ten checks and B made nine. A's extra
edit in r3d7e07 restored a UTF-8 signature. Both edited builds passed.

Rebuilt all ten submissions from clean sources. The independent
grader observed 620 deliveries and 100 planned application stops.
Both arms passed 75/75 withheld cases, fixed all 17 prior failures
and kept all 43 passing cases on faulty inputs. Both preserved the
control. The original rubric scored ten PASS. An additional CLI replay
of r193c2e passed 15/15. The [offline verifier](../R&D/lauren-software-factory-research/ygz-inventory-medium-replication/verify.py)
checked all three trials and the [paired calculations](../R&D/lauren-software-factory-research/ygz-inventory-medium-replication/comparison.json).
Findings, record and full Harness checks passed. All six registered
inputs stayed unchanged with CURRENT and stored PASS. No solver ran.

## Risks

The same four defects and one control appeared twice at medium. Public
inputs were visible. Shared load, disk location, cache and historical
comparisons limit timing and cost claims. Keep all pairs in the primary
result and show sensitivity to the extra edit separately.

## Decision and Result

Decision: keep. Retain the replication in R&D with no change to shared
defaults. All initial diagnoses were correct across all trials, leaving
no opportunity to measure correction of a mistaken diagnosis. Total
tokens to submission rose 15.3% from #221 and fell 47.7% from #220.
Within #222 B used 5.5% fewer total tokens and 23.3% more uncached
input plus output. Across both medium trials the total token difference
was only −0.37%. B took longer in all ten pairs, by 19.25 seconds on
average. Use runtime evidence selectively when observed behavior matters.
