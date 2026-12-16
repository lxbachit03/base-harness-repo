# Harness Improvement Resource

ID: #196_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check Domain metadata and freshness against changed sources
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- docs-harness/domain/README.md
- docs-harness/templates/domain.md
- docs-harness/templates/README.md
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/plans/completed/0902-evidence-backed-domain-freshness.md

## Objective

Identify malformed domain records, recorded stale knowledge and domains
whose declared evidence overlaps a change. Report the reason for review
without rewriting policy or asserting a change in business behavior.

## Purposes

- [x] Check both the domain classification and the current confirmation tag.
- [x] Find direct and dependent claims to review from a reproducible change set.
- [x] Keep confirmation, recorded freshness and change impact separate.

## Current State

Clean main at `bf30e65` in E:/personal/base-harness-repo, 26 commits
ahead. The User selected #196 after #195. The base has no canonical
domain records. All six registered formal checks were CURRENT with
recorded PASS before editing. None models this checker.

On a disposable consumer with three domain records, the full check
returned 0 for both a consistent copy and a copy carrying conflicting
confirmation tags plus active/STALE. The metadata reader retained only
the first TAG. The checker had no domain impact selection.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `docs-harness/domain/README.md:26` — "New observed knowledge starts with separate TAG: [DOMAIN] and TAG: [UNCERTAIN]" — Validate the whole classification, including legacy combined lines.
- `docs-harness/domain/README.md:48` — "check. First compare changed paths and symbols with domain REFERENCES and" — Select candidate domains by changed path and follow documented dependencies.

## Proposed Improvement

Extend the existing read-only checker. Reuse the resource inventory,
metadata, date and link handling. Let the domain guide own the evidence
format and interpretation. Replace path matching if the project supplies
an equivalent dependency index with claim-level evidence.

## Scope

The checker, its skill and direct workflow guides, the domain template,
both skill trees, repository README and this record and its index.
Use disposable data. Preserve real knowledge, confirmation, Registry
evidence and the session-start checks.

## Progress

2026-12-16. Reproduced the missed metadata conflicts before editing.
Preserved repeated TAG values in the existing metadata reader. Added
domain checks to the full run and a focused `--domain` command. Added
`--since` for changes spanning commits and `--changed` for explicit
paths. Updated the domain guide and template, domain-audit,
ticket-solving and harness-check in both skill trees.

## Validation

**Metadata.** The same invalid consumer now returns 1 and identifies
both contradictory tags and active/STALE. The consistent consumer still
returns 0. A former DOMAIN_UNCERTAIN ID with a CONFIRMED tag passed,
as did legacy combined tags. Missing and repeated tags, absent IDs,
misnamed folders, missing READMEs, inconsistent dates, empty references,
missing sections and incomplete validation fields produced drift.

**Freshness.** A properly paired needs-review/STALE result passed the
metadata check and surfaced the unresolved refund claim as freshness
drift. Its dependent also needed review. A source overlap by itself
returned 0 with the affected domains. No tags or decisions changed.

**Git and paths.** A disposable local clone exercised unstaged edits,
both names of a rename, an untracked path with spaces and the committed
difference from HEAD~1. A second clone without a checkout exposed
staged deletions. The first comparison missed a directory once its last
file disappeared. Matching individual path components fixed that case.
Repeated the comparison on the deletion set and an explicit path.
Similarly named sibling directories stayed separate. An unknown
revision, a missing Git checkout in focused mode and an escaping path
returned 2. Explicit paths worked without Git.

**Dependencies.** Price.cs selected Pricing and its dependent Checkout.
An unrelated path selected neither. A percent-encoded Markdown link,
line citation, backticked path, full resource ID, schema and flow
evidence selected the intended domains. A three-domain cycle terminated
and listed each domain once. Both skill copies agreed and the fixture
hashes were unchanged.

**Fresh replay.** An independent read-only worker retrieved the revised
guide and used the focused check on three exports. It identified the
direct and dependent claims, distinguished invalid tags from a recorded
stale result and preserved User confirmation. No repeated questions or
edits. Added the suggested export example and repeated the command.

**Repository.** Findings, record, session, ID, route, link, mirror and
diff checks passed. The existing PRD example and completed ticket checks
passed. The full formal comparison showed zero changes. Six checks
remained CURRENT with recorded PASS. No solver rerun was needed.

## Risks

A changed path can leave a claim intact. An undeclared dependency can
hide relevant changes. Review the actual diff and claims before use.

## Decision and Result

Decision: keep. Use the checker to select candidates for claim review.
The base has no real domain records. The trials used disposable data
and did not assess live consumer policy, changed symbol semantics,
completeness of the evidence map or actual User confirmation.
