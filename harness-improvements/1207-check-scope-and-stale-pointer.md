# Harness Improvement Resource

ID: #135_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Skip mock-sources in the harness_check link scan and repoint the stale SESSION.md line
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- harness-improvements/README.md
- harness-improvements/1207-review-finding-format.md

## Objective

The full `harness_check` run reports `RESULT: clean` on this repository, and
`harness-improvements/README.md` names the current owner of task authority.

## Purposes

- [x] Keep the full check's RESULT meaningful: drift from git-ignored replay clones
  of other projects hides real drift in this repository.
- [x] Send a reader of the improvements README to the file that owns task authority,
  not to a retired file.

## Current State

2026-12-07, main `6661dad`. Found by the #132 and #133 review replays:

- `.agents/skills/harness-check/scripts/harness_check.py:52`: `SKIPPED_DIRS =
  (".claude/skills", "docs-harness/templates")`. The full run reports `[drift] links:
  30 of 3193`, every row under `mock-sources/YGZ-harness-replay/`, which
  `.gitignore:7` ignores (`/mock-sources/*`).
- `harness-improvements/README.md:5`: "docs-harness/SESSION.md owns task authority."
  `docs-harness/SESSION.md` does not exist; task authority is owned by
  `docs-harness/harness-constraints/0822-user-authority-operation-gate.md`.

## Proposed Improvement

Add `mock-sources` to `SKIPPED_DIRS` (both mirrors) and to the `links` row of the
`harness-check` skill table; replace the README sentence with a link to 0822.

## Scope

Changes: the script and skill in both `harness-check` mirrors, line 5 of
`harness-improvements/README.md`, this record and its README entry. Out of scope: a
check for retired plain-text paths (old records name retired files on purpose, so it
would report history as drift).

## Validation

Mechanical change, checked by script; no replay. Pass: the full `harness_check` run
returns `RESULT: clean (exit 0)` with the link count lower by the `mock-sources/`
files only, `--quick` stays clean, the mirrors stay identical, and the README link
resolves.

## Risks

A real Markdown file placed under `mock-sources/` is no longer link-checked; that
folder holds only git-ignored clones and its tracked README.

## Decision and Result

**Keep** (2026-12-07).

| Full check | Markdown files | Local links | Failing | RESULT |
| :--- | :--- | :--- | :--- | :--- |
| Before | 998 | 3194 | 30, all under `mock-sources/` | drift (exit 1) |
| After | 498 | 1597 | 0 | clean (exit 0) |

The 500 files no longer scanned are exactly the Markdown files under `mock-sources/`
(998 − 498). The new README link to 0822 resolves. `--quick` stays clean, and the
mirrors are byte-identical (33 skills, 232 files). Line endings in the script and the
README were made CRLF throughout (the earlier appended README entries were LF-only).
