# Harness Improvement Resource

ID: #116_IMPROVE_HARNESS_1204
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Report links to base-only files as info in a consumer repository, so a fresh Harness copy passes its checks
CREATED: 2026-12-04
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- .claude/skills/harness-check/

## Objective

In a consumer repository (git does not track `docs-harness/`), `harness_check.py` reports
a link whose missing target lies under a path only the base Harness repository has
(`harness-improvements`, `docs/raw-requirements`, `docs/tools`, `Lessons`, `R&D`) as an
`info` row instead of drift, in `index-links` and `links`. Every other broken link stays
drift, and the base repository is checked as before.

## Purposes

- [x] A fresh Harness copy in another repository opens every session with a clean quick
  check instead of drift it cannot fix (User, 2026-12-04: keep only this fix, "Tìm và sửa
  một lỗi sẽ gặp ở mọi repo áp dụng (P1)").
- [x] Keep drift meaningful in a consumer, so a real broken link still stands out.

## Current State

Baseline: `main` reset to `f367515` at the User's request (2026-12-04), dropping the five
later commits (`7d27b26`, `79d75cd`, `9ef29c2`, `05d24be`, `21b38b8`; local branch
`backup/main-before-reset-21b38b8` keeps them). This fix first landed in `05d24be` and is
ported here onto the older script.

Evidence (2026-12-01, synthetic consumer `demo-shop` with `AGENTS.md`, `docs-harness/`
git-ignored, `.agents/skills` and `.claude/{skills,hooks,settings.json}` copied in): the
quick check returned drift in `index-links` for INDEX links
`../docs/raw-requirements/README.md` and `../harness-improvements/README.md`; the full
check also reported `links` drift of 24 links into `harness-improvements/` (17),
`docs/raw-requirements/` (2), `docs/tools/` (3), `Lessons/` (1) and `R&D/` (1). Three
fresh sessions in that copy each reported the drift and left it, since a consumer cannot
fix it.

## Proposed Improvement

- `Checker.consumer()`: git runs at the root and does not track `docs-harness/INDEX.md`
  (cached).
- `BASE_ONLY_ROOTS` and `base_only_miss()`: a "missing target" under one of those paths,
  in a consumer, goes to an `info` row (count and three examples) instead of the drift
  list, in `check_index_links` and `check_links`.
- `SKILL.md` rows `index-links` and `links` name the rule; mirror synced.

## Scope

The files above and this record's list entry. INDEX and the documents that hold those
links are unchanged: the links are right in the base repository.

## Progress

2026-12-04: record created; implemented as proposed on the `f367515` script.

## Validation

- This repository: full and quick check `RESULT: clean`, no base-only row.
- Scratch consumer copy (tracked `AGENTS.md`, `docs-harness/`, `.agents/skills`,
  `.claude/skills`, `.claude/hooks`; `docs-harness/` excluded from git): quick check clean
  with the base-only links in an `info` row; full check `links` lists them as `info`.
- Control: a probe link to a missing non-base-only file in the consumer stays drift.

## Risks

- A consumer that keeps its own folder under one of those names (`docs/tools/`) would
  see a broken link there as `info`. Accepted: the row still lists it.
- A new base-only folder must be added to `BASE_ONLY_ROOTS`; until then its links show
  as drift in a consumer, which is visible, not silent.

## Decision and Result

Decision (2026-12-04): keep; STATUS completed. The change is script output, so the proof
is the check run in a consumer copy; no fresh agent replay was run (cost; the 2026-12-01
version of this fix was proven the same way).

Limits:
- `improve-harness` records assume `harness-improvements/` exists; a consumer has none.
- The full `links` check walks the whole consumer repository (only `.git` and
  `node_modules` skipped); slow on a large repository.
