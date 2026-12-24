# Harness Improvement Resource

ID: #111_IMPROVE_HARNESS_1128
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Move harness-improvements/ from docs-harness/ to the repository root
CREATED: 2026-11-28
STATUS: completed
REFERENCES:
- harness-improvements/README.md
- docs-harness/INDEX.md
- .agents/skills/improve-harness/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py

## Objective

Improvement records live in `harness-improvements/` at the repository root instead of
`docs-harness/harness-improvements/`. Every live path, every Markdown link and the
harness check follow the move; INDEX still routes `[IMPROVE_HARNESS]` to the folder.

## Purposes

- [x] Put the improvement records at the repository root (User request, 2026-11-28:
  "move @docs-harness/harness-improvements/ ra thư mục root").

## Current State

Baseline: `main` at `d8ac117`; the only other change is the User's
`docs-harness/HERDR-APP.md`, left untouched. The folder holds 95 records and a README
(IDs `#015` to `#111`). About 50 references outside it name the old path; the harness
check walks only `docs-harness/` for ID resources and routed READMEs.

## Proposed Improvement

- `git mv docs-harness/harness-improvements harness-improvements`.
- A one-off script rewrites every relative Markdown link to or from a moved file, and
  every repo-relative `docs-harness/harness-improvements` path string.
- INDEX Folder Tree drops the folder; its `[IMPROVE_HARNESS]` route points to
  `../harness-improvements/`.
- `harness_check.py` also walks `harness-improvements/` for ID resources and accepts
  its README as a routed list.

## Scope

All tracked files that name the folder, except two left as written: the User's
requirement source `docs/raw-requirements/` (it states the old location), and the
`init-harness-repo` scaffold, which describes the layout of a new Harness repository.
Record bodies keep their history; only their paths and links change.

## Progress

2026-11-28: record created before the move.
2026-11-28: link script rewrote 96 files, then `git mv`; manual fixes in INDEX (Folder
Tree line removed), `docs-harness/README.md`, `templates/README.md` (plain-text
relative paths), `improve-harness` (records sit at the repository root) and
`harness_check.py` (walks `harness-improvements/` too; its README counts as a routed
list); both skills mirrored. The User's `docs-harness/HERDR-APP.md` checked unchanged.

## Validation

- Full harness check `RESULT: clean`: IDs, metadata, index entries and every local link.
- `git grep "docs-harness/harness-improvements"` finds only the two out-of-scope sources
  and this record.
Results 2026-11-28: full harness check `RESULT: clean` (111 IDs #001-#111, 111 index
entries, 1405 local links in 353 files, 22 mirrored skills identical); `git grep` of the
old path finds only `docs/raw-requirements/skills/improve-harness.json` and this record.
The scaffold uses `{{HARNESS_DIR}}/harness-improvements`, so it names no literal old path.

- Replay (pending): a fresh session asked for a Harness improvement writes its record
  under the root `harness-improvements/`.

## Risks

- The raw requirement and the scaffold now differ from this repository's layout.
  Mitigation: named in Scope; the User decides whether to change them.

## Decision and Result

Decision (2026-12-24): keep; STATUS completed. The User asked to close this record after a reconciliation with existing evidence; no new replay ran.

Evidence: later improvement runs wrote their records under the root `harness-improvements/`,
from [#113](1129-session-start-token-cut.md) (2026-11-29) to
[#230](1222-runtime-release-assessment.md) (2026-12-22). The full harness check of 2026-12-24
routes all 234 resources and finds no broken link.

Earlier decision (2026-11-28), superseded:

Pending fresh rerun. Keep. Next case: the next `improve-harness` run, owner its session.
