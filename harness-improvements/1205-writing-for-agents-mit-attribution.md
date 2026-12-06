# Harness Improvement Resource

ID: #120_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Credit Matt Pocock's MIT license in the copied writing-for-agents skill
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- .agents/skills/writing-for-agents/
- .claude/skills/writing-for-agents/
- R&D/mattpocock-skills-research/reports/Matt Pocock skills should not be installed - borrow two ideas and credit the copied versions.md

## Objective

Both mirrors of the `writing-for-agents` skill carry a `LICENSE` file that names the
upstream source (`mattpocock/skills`, `skills/productivity/writing-for-agents`) and
holds the upstream MIT copyright and permission notice.

## Purposes

- [x] Meet the MIT condition that copies or substantial portions keep the copyright
  and permission notice (User request, 2026-12-05).
- [x] Let a reader of the skill folder see where the text came from, without adding
  any always-loaded context.

## Current State

Baseline: `main` at `4840b67`, clean except the untracked
`R&D/mattpocock-skills-research/`. The skill was added in commit `84bd1ee`
(2026-08-15, "feat: integrate skill writing-for-agents"). The `mattpocock-skills`
study (2026-12-05) found that its description is identical to upstream, a word-level
diff of `SKILL.md` against upstream commit `4536c43` shows only punctuation changes,
and no file in either mirror names the author, the license or the source. Upstream is
MIT, "Copyright (c) 2026 Matt Pocock", and requires the notice in "all copies or
substantial portions". The repository root has no `LICENSE` or `NOTICE` file.

## Proposed Improvement

Add one `LICENSE` file to each mirror folder: a source line (upstream repository, path,
Harness import commit, last comparison commit) followed by the upstream MIT text
verbatim. Leave `SKILL.md`, `SKILL-MECHANICS.md` and `agents/openai.yaml` unchanged, so
the skill's description and loaded text stay the same.

## Scope

May change: the two new `LICENSE` files, this record, and its line in
`harness-improvements/README.md`. Must not change: the skill's instruction files, any
other skill, routing, or the R&D study.

## Progress

- 2026-12-05: record created; `LICENSE` added to both mirrors.

## Validation

- Both `LICENSE` files are byte-identical, and the MIT text matches upstream
  `LICENSE` at `4536c43`.
- The two skill folders stay identical (`diff -r`).
- `harness-check --quick` reports clean.
- The final diff touches only the files in Scope.
- No behaviour replay: no agent-facing text changed, and the skill loader reads only
  `SKILL.md`.

## Risks

None known. A later re-sync from upstream must keep the `LICENSE` file.

## Decision and Result

Keep. Checks run on 2026-12-05:

- `cmp` shows the two `LICENSE` files are identical, and lines 8 onward match upstream
  `LICENSE` at `4536c43` byte for byte.
- `diff -r` shows the two skill folders are identical.
- `harness-check --quick`: `RESULT: clean (exit 0)`; 115 resources are routed through a
  folder README, one more than before this record.
- `git status`: the changes are the two `LICENSE` files, this record and one line in
  `harness-improvements/README.md`, plus the earlier untracked R&D study.

Not attempted: a behaviour replay, because no agent-facing text changed. Nothing is
committed.
