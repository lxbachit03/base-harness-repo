# Harness Improvement Resource

ID: #244_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Bring the enhanced lesson-path skill from BaleSBH into Base
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- .agents/skills/lesson-path/SKILL.md
- .agents/skills/lesson-path/references/teach.md
- .agents/skills/lesson-path/scripts/build_page.py
- .agents/skills/lesson-path/scripts/render_lesson.mjs
- .agents/skills/lesson-path/scripts/review.py
- .agents/skills/visual-explainer/SKILL.md
- harness-improvements/1128-lesson-path-skill.md
- R&D/teach-research/reports/Keep the full teach skill - a new session resumes the course from files.md
- R&D/anatomy-research/reports/Keep the full Anatomy skill for real mechanisms - not as the default diagram.md

## Objective

`lesson-path` in Base does what the BaleSBH version does: it teaches a saved course with a
course mentor, picks the next exercise from learning evidence, and builds illustrated pages
for a course and its chapters. It names nothing that exists only in BaleSBH.

## Purposes

- [x] Have the enhanced skill in Base, not only in BaleSBH (User request, 2026-12-25: "đưa
  bản lesson-path ở BaleSBH về Base Harness đi").

## Current State

- Base: one commit, `0c4a893` (2026-11-28, #112); 7 files.
- BaleSBH: `D:/repos/harness-repos/bale-sb-harness` at `2bef08c`, clean tree; 13 files,
  changed by `fc8c2be`, `c2f2658`, `af29556`, `bf3808c`, `bd22f79`, `8a47303` and `92f3f79`
  (2026-12-19 to 2026-12-23).
- The Visual Explainer kit files compared (`render.mjs`, `tags.mjs`, `html.mjs`, `kit.css`)
  are the same in both repositories.
- Text that holds only in BaleSBH: the BALE.json English practice route, domain resolution
  through a domain's own `AGENTS.md` and INDEX, "BASE offline", BALE handoffs, and the
  glossary rules limited to SDH.
- Before the change: `harness_check.py` `RESULT: clean`; `Lessons/base-harness-repo` rebuilds
  byte-identical.

## Proposed Improvement

- Copy the 13 files from BaleSBH `2bef08c`.
- In `SKILL.md` and `references/teach.md`, remove the BaleSBH-only text above. Apply the
  glossary rules to every course with chapters instead of SDH only.
- Merge the two descriptions, so that both building a path and studying one trigger the skill.
- Copy the result to `.claude/skills/lesson-path/` and update `docs/tools/codex/README.md`.

## Scope

Changes only the files above, this record and its list entry. BaleSBH stays read-only.
This improvement only rebuilds the `Lessons/base-harness-repo/` page; its new content is a separate
User request, noted under Progress.

## Progress

2026-12-25: record created; files copied and adapted. After the fresh replays:

- The hint box showed before the learner asked for it: `.hint{display:grid}` overrode the
  `hidden` attribute. This fault was already in Base (#112) and is in BaleSBH too. Added
  `.hint[hidden]{display:none}` and rebuilt the example page (one line).
- `SKILL.md`: Visual Explainer loads in study mode only when the turn shows a diagram;
  drawings go into `visual` data, not `.src.html`; every new path gets a `MENTOR.md`; the
  packet-journey notes now stand after the paragraph that introduces that kind.

2026-12-25, later: the User asked to enhance `Lessons/base-harness-repo`. That page now has a
mentor file, 12 Level 1 questions and five visuals, so `SKILL.md` names it as the example for
both. Building it showed that text in the three Station 1 cards spread out vertically on wide
screens; `.panel` now has `align-content:start`.

## Validation

Native checks, 2026-12-25:

- `harness_check.py`: `RESULT: clean`; 43 skills mirrored.
- Before the hint fix the example page rebuilt byte-identical with the new builder.
- Illustrated test data with all four kinds (`flow`, `compare`, `simulate`,
  `packet-journey`): `OK`, 23 citations checked, same bytes from both skill copies.
  `--require-visual` without a visual and a packet journey of nine steps both exit 1.
- `review.py`: five inputs (due, pending, gap first, empty, future date) gave the result
  that `teach.md` describes.
- Built-in browser: the four visuals open with the answer and respond; no sideways scroll at
  375 and 1024 px; no console message. Hints are hidden until asked for, on both pages.

Fresh replays, one run each, Sonnet 5.6 subagents in an isolated copy, before the revisions
above:

- Build a path for `explain-clearly`: data, mentor file and page written under `Lessons/`;
  `--require-visual` printed `OK`, 17 citations checked, 0 unchecked; a `compare` visual.
- Study turn on a saved test course with two evidence notes: read the mentor and followed it,
  picked the due review (`purpose`) over the assisted one, asked one question, gave no
  answer away and wrote no file.

Not run: the skill after the last wording changes in a fresh session, a course with chapters
and glossaries, Claude grading and plan generation on a published page, keyboard use, and
the evals. No formal claim is affected.

## Risks

- The skill body is longer (more than twice). It loads only when the skill runs.
- The two copies can drift again. BaleSBH stays the owner of its own Vault rules.
- An illustrated page needs Node.js. The build stops with a clear message without it.

## Decision and Result

Keep; completed 2026-12-25. Base now has the BaleSBH version without its Vault-only rules.

Limits: see "Not run" above. A page without a visual is still a fragment without a declared
character set, as before; an illustrated page is a full document. BaleSBH still has the hint
fault; it was not changed.
