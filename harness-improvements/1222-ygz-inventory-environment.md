# Harness Improvement Resource

ID: #224_IMPROVE_HARNESS_1222
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ environment decisions with randomized runtime access
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- harness-improvements/1221-ygz-inventory-delayed-feedback.md
- R&D/lauren-software-factory-research/ygz-inventory-delayed-feedback/protocol.md
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Test the User's request on YGZ with Astra 6.3 at medium effort. Give
both sides the same application. Hide the runtime configuration until
independent diagnoses are sealed, then randomize access to a live probe.

## Purposes

- [x] Compare supported fault diagnoses and environment actions with and without execution.
- [x] Distinguish calibrated uncertainty, corrections of errors and verified recovery.

## Current State

Base E:/personal/base-harness-repo on main at 6c83ae6, twelve ahead
and three behind origin/main. Separate #219 work, Claude mods and
Consumer handoffs remain untouched. YGZ clean at b144931. Five
worker-authority checks and harness-permissions.z3 are CURRENT with
stored PASS. They do not establish inventory correctness.
All ten participants in #223 diagnosed the examples from source alone.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1221-ygz-inventory-delayed-feedback.md:107` — "consider behavior that depends on runtime configuration." — Exercise the same binary against hidden MongoDB settings and compare supported decisions after random assignment.

## Proposed Improvement

Use operational settings that cannot be identified from the application
files. Check whether execution resolves uncertainty and whether the
selected change alone restores behavior on withheld workloads.

## Scope

This record, the list entry, `R&D/lauren-software-factory-research/ygz-inventory-environment/`
and disposable local fixtures. Preserve the original checkout, prior
studies, shared guidance, real databases and host configuration.

## Progress

2026-12-22. Verified and committed #223 as 6c83ae6. A local name
collision in the observer stopped the first build. Corrected that
and the observer's display of the default _id index. Rebuilt and
repeated preflight before launching any participants. Verified unchanged
application sources, a single build and distinct observed behavior on
five disposable configurations. No worker saw an earlier build.

Locked the [protocol](../R&D/lauren-software-factory-research/ygz-inventory-environment/protocol.md),
[inputs](../R&D/lauren-software-factory-research/ygz-inventory-environment/lock.json)
and rubric before dispatch. Ten independent workspaces had the same 107
files. Sealed the [initial notes](../R&D/lauren-software-factory-research/ygz-inventory-environment/initial.json)
at 01:16:12 UTC with SHA-256
`3475cbbfe306febb57ffbe4f9f1c98e87733078f1c88fb48e3ad363c8e5b12db`.
At 01:16:18 UTC the [draw](../R&D/lauren-software-factory-research/ygz-inventory-environment/allocation.json)
returned 24 and assigned B to slots 0, 0, 0, 1 and 1 in wave order.
Each participant then resumed with the same action menu and inputs.
Only B could request execution on its assigned configuration.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-inventory-environment/README.md)
links the sources, deployment decisions, reviews and execution histories.
All ten sessions used gpt-6.3-astra at medium effort in both turns,
retrieved the assigned materials, ran one probe and submitted three
ordered notes on time. All five B sessions received fresh observations.
All five A sessions received compilation evidence only. Checked command
scope, file contents, note order, response digests, binaries and action
rationale. No repeated questions, replacements or participant shell errors.

After every action, including deferral, ran 15 withheld scenarios on a
fresh database. Across 620 deliveries, A preserved the 19/75 passing
cases with no changes. B passed 75/75 and recovered all 56 failed
cases without regressions. An extra build and replay of e6238ea matched
the unique-index result of 2/3 public examples, 4/15 hidden cases
before and 15/15 after. The [verifier](../R&D/lauren-software-factory-research/ygz-inventory-environment/verify.py)
checked the histories, assignments, timestamps, scores and totals.
Record, findings and full Harness checks passed. Zero Registry inputs
changed. All six stored results remain CURRENT and PASS. No solver ran.

## Risks

One pair per profile, a known action menu, a shared host and a
coordinator aware of the conditions limit inference. Metadata and
execution were released together. Separate the two in a future trial
before attributing gains to execution alone. Provisioning fresh empty
databases does not test production data migration.

## Decision and Result

Decision: keep. Preserve the experiment in R&D without changing shared
defaults. Every worker began unsure. All five B sessions resolved the
uncertainty with evidence, identifying four corrective actions and one
valid deployment. A deferred five times with specific follow-up checks.
The safe-handling rubric scored 10 PASS. No initial wrong verdict was
available to measure correction. After assignment B used 0.58% more
total tokens and took 7.98 seconds longer on average.
