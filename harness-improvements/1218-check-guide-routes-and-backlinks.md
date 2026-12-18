# Harness Improvement Resource

ID: #209_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check routes and backlinks for unnumbered Harness guides
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/INDEX.md
- docs-harness/templates/README.md
- docs-harness/layers/layer-2/hooks/README.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/references/manual-checks.md

## Objective

Report missing forward routes, return links and stale owner links on
the shared navigation surface, including hook and exact model guides.

## Purposes

- [x] Find unreachable guides and missing return links without activating a disabled hook or making every artifact a startup read.

## Current State

The User accepted this part of #203 for phase 2. Base E:/personal/base-harness-repo,
main at a58ccb9, only #207 and #208 edits pending.
The ID check covered 208 records but skipped unnumbered guides. At
#203 two hook guides lacked forward links from the owner. Removing the
disabled hook without removing a folder left the quick check clean.
Only one of ten layer Markdown files directly linked back to INDEX,
though several had valid parent links.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs-harness/layers/layer-2/hooks/README.md:37-42` — "Hooks carry no global resource ID" — Enumerate both the actual guides and their owner links independently of numbered records.

## Proposed Improvement

Use the existing local link parser. Accept navigation through the owner
README or INDEX and provide concise backlinks where absent. Keep file
selection independent of the check. If the navigation contract changes,
change the scope and manual checklist together.

## Scope

Shared guide files at the Harness root, top-level folder READMEs,
active and completed list READMEs, and layer and host guide trees.
Skip ID records, work artifacts, private stores and template contents.
Only update navigation in the affected guides and both checker copies.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Added guide-routes to quick and full checks in both trees and documented
the scope in the template guide and checker checklist. Added 33 return
links and two forward links to the hook list. No activation changes.

## Validation

Fresh read-only scenario and acceptance criteria. Remove a route
or backlink on disposable copies, add an unlisted file and delete a
linked disabled hook. Require actionable drift without a new session read.
The fresh reader should identify which link needs work from native output
and leave the files and toggles unchanged.

- Before adding links, the new check identified 35 missing directions.
  The final inventory found 48 shared guides with both directions. It
  prunes workspace trees and does not add the guides to session reads.
- On isolated copies, deletion of the disabled Jev guide, a bad anchor,
  inline-code and fenced-code links, a wrong parent, and an unlisted
  guide all caused drift. Template content, ticket attachments, a
  private Registry file and completed plan content stayed outside the
  guide inventory. The normal session never selected the disabled hook.
- The fresh #207 reader diagnosed an omitted hook route and a missing
  Claude coding backlink together (exit 1). It named both source files,
  kept Jev disabled and left the workspace unchanged. No User question.
  All changes were in Base and private scratch, with no Consumer sync.

The Registry comparison found no affected checks. The six registered
checks remained CURRENT with recorded PASS. No solver rerun or evidence
update. Full Harness Check, record checks and finding citations passed.

## Risks

Following arbitrary links could inspect private data or depend on
historical tickets. Restrict traversal to guide ownership and keep
activation separate. Compare required session reads with the baseline.

## Decision and Result

Decision: keep. Keep the two-way checks scoped to shared guidance. A clean
navigation row does not prove that a source is current or a hook enabled.
