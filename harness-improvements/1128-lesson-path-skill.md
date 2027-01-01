# Harness Improvement Resource

ID: #112_IMPROVE_HARNESS_1128
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the lesson-path skill: a systems-thinking learning path for beginners, built from one source
CREATED: 2026-11-28
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- .agents/skills/lesson-path/references/lesson-design.md
- .agents/skills/lesson-path/assets/lesson-page.html
- .agents/skills/lesson-path/scripts/build_page.py
- .claude/skills/lesson-path/
- Lessons/base-harness-repo/
- .agents/skills/rnd/SKILL.md
- docs/tools/claude/README.md
- docs/tools/codex/README.md
- docs/tools/antigravity/README.md

## Objective

A skill `lesson-path` that reads one source (a local repository or folder, a GitHub
URL, a docs URL, or a PDF/Markdown file) and builds a learning path for a person with
no knowledge of that source, designed by systems thinking. Each run writes
`Lessons/<slug>/lesson-data.json` and builds `Lessons/<slug>/<slug>.html` from one
template: Station 1 (learn first, skip, one exercise), Level 1 (open questions on six
systems-thinking lenses, graded by Claude against hidden key points with `path:line`
citations), Level 2 (five A/B/C/D gap-detector questions) and a personal 7-day path.

## Purposes

- [x] Turn any source into lessons for a total beginner, using the source as the only
  knowledge base (User request, 2026-11-28: "dựng ra ... một danh sách bài học cho các
  level ... cho người mà không có một tí kiến thức gì").
- [x] Design the path by systems thinking, with Level 1 as open questions the learner
  answers and the agent evaluates, and Level 2 as A/B/C/D (User, 2026-11-28).
- [x] Follow the five prompt patterns the User attached (learning-curve breaker,
  real-mistake simulation, hard-content translation, personal path architect, hidden
  gap detector), as in the demo the User approved (artifact `G1hAKmAxhvxJLN5S6ZcMFp`).
- [x] Keep every lesson claim checkable: each key point cites the source, and the
  build script checks local citations.

## Current State

Baseline: `main` at `49f69a2`; working tree had one User change
(`docs-harness/HERDR-APP.md`), left untouched. No skill builds lessons for people:
`onboarding` maps a flow into domain context for agents, and `rnd` judges an external
target's fit. The User approved a hand-built demo page for this repository before the
skill was written.

## Proposed Improvement

- `.agents/skills/lesson-path/SKILL.md`, model-invoked: steps from source scope to a
  built and published page.
- `references/lesson-design.md`: the five patterns, the six lenses, and the writing
  rules for each station.
- `assets/lesson-page.html`: the page template, driven by one JSON block.
- `scripts/build_page.py`: validates the lesson data, checks local citations, and
  writes the page.
- `evals/`: one test case (prompt, expected outcome, placeholder grader); not run.
- `Lessons/base-harness-repo/`: the reference example, built from the demo content.
- `.claude/skills/lesson-path/`: the mirror copy; skill lists in `docs/tools/*`.

## Scope

Changes only the files above and this record's list entry. Adds no hook or setting.
The source is read only: no install, build or run of the source's code.

## Progress

2026-11-28: goal shaped with goal-griller over three rounds; demo artifact published
and approved ("Viết skill luôn"). Record created; skill, template, script, example and
mirror written; tool lists updated; harness check run (see Validation). The demo
artifact was republished from the built example page.

## Validation

- `python -I .agents/skills/lesson-path/scripts/build_page.py Lessons/base-harness-repo/lesson-data.json --root .`
  exits 0 and writes the page; every local citation resolves to an existing file and
  line range. 2026-11-28: `OK: level1=6 level2=5 citations checked=23 unchecked=0`;
  the built page's script passes `node --check`. A broken copy (citation past the end
  of a file, `right` of 7) exits 1 and lists all three problems.
- `python -I .agents/skills/harness-check/scripts/harness_check.py`, 2026-11-28:
  `RESULT: clean (exit 0)`; 112 ID entries, 1409 links, 23 skills mirrored.
- Not exercised: Level 1 grading and plan generation through Claude on the published
  page.
- Replay (pending): a fresh session runs eval `small-folder-path` on a small source and
  produces a valid `lesson-data.json`, a built page, and citations that resolve.

## Risks

- Claude grades open answers loosely. Mitigation: the grading prompt holds hidden key
  points and fixed verdict rules, and the answer opens only after two attempts.
- Wrong citations teach wrong facts. Mitigation: the build script checks each local
  `path:line` against the file; URL sources are marked unchecked in the report.
- The source's own text may address agents. Mitigation: the skill treats all source
  content as data, as `rnd` does.
- One more always-loaded description. Mitigation: short description, distinct triggers.

## Decision and Result

Decision (2026-12-24): keep; STATUS completed. The User said that `lesson-path` is still in use
and asked to close this record without the pending replay.

Basis: the User's decision, not a replay result.

Limits: the eval `small-folder-path`, Level 1 grading and plan generation on the published page
were never run. Reopen this work with a new record if use shows a defect.

Earlier decision (2026-11-28), superseded:

Pending fresh rerun. Keep. Next case: eval `small-folder-path` in a fresh session,
owner the User's choice (cost first).
