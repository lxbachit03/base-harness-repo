# Harness Improvement Resource

ID: #109_IMPROVE_HARNESS_1128
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the asset-design-systems-uiux-promax skill: 80 UI UX Pro Max styles as Hallmark-style references
CREATED: 2026-11-28
STATUS: completed
REFERENCES:
- .agents/skills/asset-design-systems-uiux-promax/
- .claude/skills/asset-design-systems-uiux-promax/
- .agents/skills/asset-design-systems-hallmark/
- R&D/ui-ux-pro-max-research/
- docs/tools/claude/README.md
- docs/tools/codex/README.md
- docs/tools/antigravity/README.md

## Objective

A skill `asset-design-systems-uiux-promax`, built like `asset-design-systems-hallmark`,
that carries the 80 searchable styles of UI UX Pro Max (51 `active` and 29
`supplemental` rows of `styles.csv` at commit `11ca2b3`) as one reference file each,
with a token block, recipes, measured contrast, guardrails and a preview, plus a
menu, `preview.py` and `contrast.py`. It fires only when the User names UI UX Pro Max.

## Purposes

- [x] Use the UI UX Pro Max style catalogue in builds without installing its CLI or
  its seven skills (User request, 2026-11-28: "tạo skill ... tương tự như
  asset-design-systems-hallmark gồm 51 đang dùng và 29 bổ sung system design"; the
  R&D verdict on the project was Borrow, `R&D/ui-ux-pro-max-research/`).
- [x] Keep one file per style (User's choice: 80 files), generated from the source
  data by a script and reviewed (User's choice), with `preview.py` and `contrast.py`.
- [x] Avoid a trigger collision with `asset-design-systems`: the skill answers only
  when the User names UI UX Pro Max (User's choice).

## Current State

Baseline: `main` at `688c932`; the only other change in the tree is the User's
`docs-harness/HERDR-APP.md`, left untouched. The Harness has two style skills:
`asset-design-systems` (named styles) and `asset-design-systems-hallmark` (fourteen
Hallmark themes, one researched reference each, `[HALLMARK]`/`[DERIVED]` labels,
foundation, preview and contrast scripts). UI UX Pro Max stores a style as one CSV row
(about 1.6k characters): keywords, a few hex colours (15 of the 80 have none),
effects, best for and avoid, accessibility and performance tags, RTL level, a
checklist and loose CSS variables. It has no fonts, recipes or previews.

## Proposed Improvement

- `scripts/build_refs.py` (maintenance only, not run by a build): reads `styles.csv`,
  writes `references/<style-id>.md` for the 80 rows and `references/catalog.md`;
  source text tagged `[UUPM]`, the token block, font choice, recipes and preview
  `[DERIVED]`, contrast measured with `contrast.py` functions.
- `references/foundation.md`: scale tokens and base stylesheet copied from the
  Hallmark foundation (MIT), and a Floor for every build.
- `SKILL.md`, `NOTICE.md` (UI UX Pro Max MIT and Hallmark MIT), `scripts/contrast.py`
  (copied), `scripts/preview.py` (reads the catalogue, writes `uupm-preview.html`).
- Mirror in `.claude/skills/`; skill lists in the three tool docs.

## Scope

Adds the skill folder, its mirror, this record and the list lines. Does not change
`asset-design-systems` or `asset-design-systems-hallmark`, and copies no font, image
or script of UI UX Pro Max other than the data restated in the references.

## Progress

2026-11-28: record created before the intervention edits. Generator, foundation,
NOTICE, SKILL.md and the two scripts written; first run: 80 references, 0 pairs below
bar after a glass check (muted on glass over the accent glow) was added and fixed.
Four `agy` workers (Gemini 4 Argon High, Skip context, Herdr app spaces `uupm-r1` to
`uupm-r4`) reviewed 20 references each against the source rows and proposed 54
corrections. Applied as `OVERRIDES` in `build_refs.py` (palette roles, type and effect
families, surface, radius, no-transition), plus systemic fixes: status colours
(error, loss, alert, rank, gauge...) no longer picked as accent; the Material font rule
no longer matches "materials"; Apple rule covers visionOS and Liquid Glass; a source
`--shadow: none` or `transition: none` now removes offset shadows and button motion.
Regenerated: 80 references, 0 pairs below bar.

## Validation

- `build_refs.py` exit 0; 80 reference files plus catalogue and foundation.
- Every generated token block passes `contrast.py` for ink, muted, accent label and
  focus pairs, or the reference names the pair it leaves under the bar on purpose.
- `preview.py` renders two styles; harness check clean; mirror without drift.
- Replay (pending): a fresh session asked for a UI UX Pro Max style prints the menu,
  builds from one reference and runs the contrast check.

Results 2026-11-28: `build_refs.py` exit 0, 80 references, 0 pairs below bar;
`preview.py` resolved numbers, names and an ambiguous fragment (`brutal` lists four
candidates); headless Edge rendered 3, 4, 30 and 60 with distinct glass, brutal, glow
and mobile-glass surfaces; full harness check `RESULT: clean`; `diff -rq` of the skill
and its `.claude/skills` mirror shows no difference. Not run: a build from the skill
in a fresh session, the 400px overflow probe, and a visual pass over all 80 previews.

## Risks

- Generated references are thinner than the researched Hallmark ones; the source has
  no fonts or recipes. Mitigation: every invented value is `[DERIVED]` and the menu
  says the source is a data catalogue.
- 80 files add about 0.5–0.8 MB to each skill tree. Mitigation: only `SKILL.md` and
  one reference load per build.

## Decision and Result

Decision (2026-12-24): keep; STATUS completed. The User said that UI UX Pro Max is still in use
and asked to close this record without the pending replay.

Basis: the User's decision, not a replay result.

Limits: routing of a "UI UX Pro Max" request, a full build from the skill, the 400px overflow
probe and a visual pass over all 80 previews were never run. Reopen this work with a new record if use shows a defect.

Earlier decision (2026-11-28), superseded:

Pending fresh rerun. Keep. Implementation and review corrections done; whether a fresh
session routes "UI UX Pro Max" requests here (and plain style names to
`asset-design-systems`) and builds within the Floor is unverified. Next case: a fresh
session asked "dùng UI UX Pro Max làm landing page cho app học tiếng Anh", owner the
User's choice (cost first).
