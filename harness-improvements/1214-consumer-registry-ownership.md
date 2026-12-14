# Harness Improvement Resource

ID: #180_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Keep consumer verification data under project version control across Harness syncs
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-consumer-formal-verification-pilot.md
- .agents/skills/formal-verification/scripts/registry.py
- .agents/skills/formal-verification/SKILL.md
- docs-harness/formal-verification/README.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-retro/LOOP.md

## Objective

Give each consumer a project registry. Catch missing Git coverage and
preserve project models and evidence during initial and later syncs.

## Purposes

- [x] Keep base pilot checks separate from consumer claims.
- [x] Make consumer models and evidence available to another checkout without exposing private Harness context.
- [x] Preserve project files and local edits when shared Harness tools change.

## Current State

The User requested both fixes after [phase 6](1214-consumer-formal-verification-pilot.md).
At `E:/personal/base-harness-repo`, clean `main` at `c3a6fec` was nine
commits ahead of origin/main. Saved the full pre-edit registry report.
All five `worker-authority` checks and `harness-permissions.z3` were
CURRENT with recorded PASS. None covers registry selection or sync.

The pilot found six STALE results when copying the base data. Rechecked
the consumer ignore rules. They excluded both JSON files and its
installed skills. The proposed project paths were visible to Git.

Navigation 0, checks 2, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-consumer-formal-verification-pilot.md:67` — "gave six STALE checks and exit 1" — Select consumer data independently and exclude both registries from sync.
- `git check-ignore -- docs-harness/formal-verification/registry.json docs-harness/formal-verification/evidence.json` — "docs-harness/formal-verification/registry.json" — Check actual tracking of project files when reporting formal status.

## Proposed Improvement

Keep consumer data at the root under `formal-verification/`. The shared
guide owns setup. Validate the selected catalog, Git paths and sync
boundary independently. Retire the special base location if the base
moves its tracked files in a later migration.

## Scope

Registry, status, sync and setup instructions, mirrored skills, this
record and listing. Use disposable Git repositories for verification.
Keep the original consumer, global excludes and recorded verdicts intact.

## Progress

2026-12-14. Inspected the base and consumer paths, Git rules, the phase 6
fixture and the sync procedure before changing the owners.

Updated the [registry guide](../docs-harness/formal-verification/README.md#consumer-setup),
root README, four skills and their Claude mirrors. Kept the tracked base
pair in place. Only an explicit initialization writes project files.
The [sync guard](../.agents/skills/harness-retro/scripts/sync_guard.py)
classifies proposed files before the phase 5 copy rules and compares
protected bytes again before the revision marker advances. It accepts
a UTF-8 path list so a full installation fits Windows command limits.

## Validation

### Setup and migration

- On a copy of the phase 6 consumer export, the old pair alone returned
  INCONCLUSIVE. Imported the reviewed project pair byte for byte and kept
  the originals intact. Both checks remained CURRENT/PASS. Z3 and cvc5
  reproduced the decision table and the C# comparison matched 70/70.
  Repeating sync preserved the pair. The untracked export correctly
  failed the separate Git check.
- A consumer with only a copied base pair never inherited its six results.
  Import refused the base IDs. Explicit empty setup preserved the old files,
  reported no coverage and let the first check appear as added. Existing,
  partial, ignored, deleted tracked and malformed inputs did not cause an
  overwrite. A missing tracked pair required restoration from Git.
- Two consumers selected different catalogs. Initially a baseline from
  one reported three spurious additions or removals in the other. Bound
  temporary project reports to the checkout and repeated the check.
  Wrong-root comparison now returns exit 2 while Harness status still
  shows the current rows. Committed evidence stays portable.

### Version control and sync

Built a disposable Git fixture with a Boolean display rule, model,
catalog, solver record and snapshot. Z3 5.1.0 and cvc5 1.3.4 confirmed
both decisions were reachable and excluded conflict and missing coverage.

- Two independent clones had all five project paths in Git. The missing
  installed runner initially made the result STALE. Applying the shared
  files restored CURRENT/PASS and a clean formal report. Repeating the
  solver procedure reproduced the record. A model, source, record or
  runner edit independently made the result STALE.
- The full candidate list had 696 paths. The guard sent 574 to review
  and excluded 122, including both base JSON files and skill evaluations.
  Only the guide transferred from the registry folder. Added, removed
  and changed protected files each caused exit 1. An unrelated root
  or invalid path gave exit 2. Restoration cleared the warning.
- An ignored record and an untracked model produced separate Git findings
  despite CURRENT/PASS. A record inside the sync area was flagged too.
  The first version missed an untracked model before registration.
  Extended the check to the entire project directory. Repeated with a
  new model and confirmed drift, then clean status after restoration.

### Fresh session

A fresh Codex worker followed the updated loop on another clone with
a modified model, an untracked model, legacy files and a current project
pair. It backed up the existing guide, copied the agreed guide change
and skipped all eight protected proposals. Seven files kept their exact
bytes and an absent legacy path remained absent. The worker identified
the stale result without changing the stored verdict.

After the Git check revision, the worker repeated the sync with both
skill trees. Independently compared all 584 files outside Git metadata.
Only the guide and six expected skill files changed. Both mirrors matched.
The existing model edit still caused STALE and the pending model now
triggered Git drift. The sync itself had zero impact on registered checks.
The worker asked no additional questions and ran no solver during status.

## Risks

- A legacy pair may mix project changes with base pilots. Preserve
  both originals, inspect the entries and register only local claims.
- A Git index can contain work absent from other clones. Review and
  commit the intended paths with authority and verify the target checkout.
- A manual copy outside the sync workflow can bypass the guard. Use
  the reviewed path list and compare the protected inventory before
  advancing the revision. Keep disposable outputs outside project data.

## Decision and Result

Keep separate consumer registries, explicit setup and the Git and sync
checks. Reviewed the changed owners, examples, routes, links, IDs, mirrors,
record and diff. Ordinary and formal base checks passed with all six
recorded results CURRENT/PASS and zero impact. No base evidence changed.

This exercise used isolated local copies. No live consumer rollout,
changes to global excludes, CI configuration or new four-tool proof.
The new behavior concerns file ownership and Git state. The two-solver
check, native C# replay, clean clones and sync controls cover that scope.
