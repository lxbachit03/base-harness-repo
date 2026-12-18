# Harness Improvement Resource

ID: #205_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Align worker failure choices with the active search gate
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/claude-instructions/research-subagents.md
- docs-harness/claude-instructions/search-worker/README.md
- docs-harness/layers/layer-2/hooks/search-worker-gate/README.md
- docs-harness/layers/layer-2/hooks/search-worker-gate/search_worker_gate.py

## Objective

Offer only usable recovery choices for the failed search. Preserve
existing direct reads and the User's control over delegation.

## Purposes

- [x] Keep source discovery available after worker failure without promising a blocked search or overriding the User's switches.

## Current State

The User accepted this part of #203 for phase 1. Base E:/personal/base-harness-repo,
main at 7b8fbe1, only #204 edits pending.
The failure question offered “search here” even for a repository grep.
The installer check reported current. With the marked worker and installed
hook, a directory Grep event was denied, while a named INDEX file was
not vetoed. The existing instructions allow one or two requested files.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs-harness/claude-instructions/research-subagents.md:48-50` — "two failed searches" — Route the failure question to scope-aware options under the existing gate.

## Proposed Improvement

Keep a short failure trigger in the session guide and the exceptional
choices with the worker steps. Revisit the options if the host changes its
actual search restrictions.

## Scope

Claude search guidance and its worker README. Keep the switch, permission
rules, installed gate, settings, script and other hosts unchanged.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Moved the failure choices behind a link in the existing session guide.
The active host and search switches remain unchanged.

## Validation

Fresh read-only scenario and acceptance criteria. For a blocked
directory search, explain the available options after failure and the
single User decision. Distinguish a named-file read and an unavailable
host. Preserve all switches. Simulate events only.

- The installed hook and its canonical copy were identical. The read-only
  installer check returned current for both script and settings.
  Eight simulated events produced four denials (directory Grep, repository
  Grep, source Glob and shell git grep) and four without a veto (named
  Grep, Read, docs listing and a subagent Grep). No hook rule changed.
- The fresh read-only worker followed the link after a hypothetical timeout.
  Given a directory search, active gate and no second host, it offered
  one choice between retry and Haiku Explore at the selected effort.
  It kept a User-named file local and requested a source or narrower scope
  when no route remained. No real User question or switch change.
  This checks guidance and event handling, not a live Claude session.
- The Registry comparison showed no impacted checks. All six stayed
  CURRENT with recorded PASS. No solver rerun or evidence update.
  Full Harness Check, record validation and finding citations passed.

## Risks

A broad exception could defeat the search policy. Check named files and
broad searches with the installed hook and compare both script copies.

## Decision and Result

Decision: keep. The scoped choices leave the User in control of
retries and delegation. The existing gate still enforces its limits.
