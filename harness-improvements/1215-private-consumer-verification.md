# Harness Improvement Resource

ID: #189_IMPROVE_HARNESS_1215
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Keep personal consumer verification data out of Git and Harness sync
CREATED: 2026-12-15
STATUS: completed
REFERENCES:
- harness-improvements/1214-consumer-registry-ownership.md
- docs-harness/formal-verification/README.md
- .agents/skills/harness-retro/LOOP.md

## Objective

Keep a Consumer Repo's personal Registry, models and records under
docs-harness, ignored by the consumer Git index and preserved across sync.

## Purposes

- [x] Keep personal verification artifacts local to the checkout.
- [x] Preserve existing data during adoption and repeated Harness updates.
- [x] Keep the base pilots and evidence freshness checks independent.

## Current State

Clean main in E:/personal/base-harness-repo at `5c5792e`, 18 commits
ahead. Saved the full pre-edit report. The worker-authority TLA+, Z3,
Lean, Rocq and replay checks and harness-permissions.z3 were CURRENT/PASS.
They cover the base pilots. They do not verify personal storage behavior.

The User uses Harness personally. The earlier policy in #180 assumed
shared evidence. On this host the global ignore covered docs-harness.
A disposable Git consumer exposed both newly initialized root files.
The existing guard already skipped nested data and allowed the guide.

Navigation 0, checks 1, rules 1, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1214-consumer-registry-ownership.md:38` — "installed skills. The proposed project paths were visible to Git." — Initialize a self-ignored personal store under the protected path.
- `harness-improvements/1214-consumer-registry-ownership.md:109` — "- An ignored record and an untracked model produced separate Git findings" — Check for exposed or tracked personal data instead of requiring index membership.

## Proposed Improvement

Use a dedicated local directory below the shared guide. Keep the
preexisting guard's exact-file allowlist. Separate freshness from Git
visibility. Retain the earlier root as a migration source. A global
ignore already helps on this machine. A local rule also works without
that setting. Revisit the default if sharing becomes a requirement.

## Scope

Registry, status checks, installation and sync guidance, both skill trees,
routing and this indexed record. Use disposable consumers for validation.
Preserve base evidence, user Git settings and real Consumer Repos.

## Progress

Reproduced the old behavior before editing. Changed [consumer setup](../docs-harness/formal-verification/README.md#consumer-setup)
to use `docs-harness/formal-verification/local/`. Its own ignore rule
covers the entire store and itself. No project ignore files or Git
settings change. Private folders stay outside the shared INDEX.

Freshness remains independent of exposure to Git. The status report
flags indexed and addable files in both locations. The old store can
still be inspected. Explicit migration copies reviewed files, relocates
catalog paths and keeps snapshot bytes unchanged. A partial private pair
cannot fall back to a previous store. No source file needs to move.

The [guard](../.agents/skills/harness-retro/scripts/sync_guard.py)
allows only the shared guide in this subtree. Enumeration propagates
directory errors. Updated the sync, initialization, status and model
guides in both skill trees.

## Validation

**Storage and migration.** With global Git settings disabled for the
disposable process, an empty store left no visible Git paths. Repeated
initialization and creation over a tracked destination were refused.
The empty report was INCONCLUSIVE and worked as a first baseline.
The base refused consumer initialization. An older pair beside the guide
could be copied explicitly. Imports rejected the copied base pilots.

A disposable consumer used the two-line numeric example with Z3 and
cvc5. Its registered result was CURRENT/PASS. The earlier root copy
kept its bytes after migration. The new result was STALE because inputs
and evidence paths moved. The two locations rejected each other's
baseline. A baseline from another checkout also failed. A partial local
pair was INCONCLUSIVE despite a readable root pair.

**Git and sync.** With the ignore rule disabled only in the fixture,
formal-git reported ten addable files. A separate temporary Git index
populated from an existing tree exposed three tracked paths. Restoring
the private rule and using the fixture's normal index cleared the warning.
The real Git index was untouched.

Two file-by-file sync passes took 580 paths into review and skipped
139 proposed entries. Only the deliberately old shared guide changed.
All 13 protected file hashes stayed identical, including ignored,
hidden, unregistered and previous data. A missing path stayed absent.
Changing a model and removing a hidden file each produced the exact
changed path and guard exit 1. Restoring the bytes cleared the warning.
The Registry independently marked the changed model STALE. An invalid
path and a different consumer's snapshot each gave guard exit 2.

**Fresh session.** A new worker used the installed guide and
`--init from-root` in a disposable consumer. Only the nine new local
files appeared. Git ignored all nine with the per-directory rule alone.
The five originals were intact, and the guard protected all 14 paths.
The worker correctly reported missing proof for the unfinished fixture
and visibility of the five originals. It left both conditions visible.
The sample ticket's reference to a root README absent from this fixture
was an informational link. Check the target branch if that link is needed.
No repeated question or additional User decision was required.

The base comparison kept all six recorded results CURRENT/PASS with
zero changed checks. Reviewed affected paths, routing, links, mirrors,
findings, record metadata and diff. No model snapshots were refreshed.

## Risks

An ignored folder needs a separate personal backup. Previously tracked
files need a separate Git decision. Avoid mirroring entire directories.

## Decision and Result

Decision: keep the private default and copy-only migration. This
supersedes the consumer tracking recommendation of #180. The guard
applies to the documented Harness sync. A manual directory replacement
or cleanup of ignored files can still lose local data. Keep a separate
personal backup. No live consumer was migrated.
