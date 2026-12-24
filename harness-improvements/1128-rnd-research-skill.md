# Harness Improvement Resource

ID: #108_IMPROVE_HARNESS_1128
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the rnd skill: deep-dive research of a repository, skill or plugin and its fit for this Harness
CREATED: 2026-11-28
STATUS: completed
REFERENCES:
- .agents/skills/rnd/SKILL.md
- .agents/skills/rnd/references/research-note.md
- .agents/skills/rnd/references/report.md
- .claude/skills/rnd/
- R&D/graphify-research/
- docs/tools/claude/README.md
- docs/tools/codex/README.md
- docs/tools/antigravity/README.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

A skill `rnd` that researches one external repository, skill, plugin, mod or MCP
server in depth and decides whether it fits this Harness repository. Each run writes
`R&D/<slug>-research/` in the layout of `R&D/graphify-research/`: one Vietnamese
report under `reports/` that ends in a verdict, and English research notes, one per
question, under `research_notes/<report title>/`.

## Purposes

- [x] Give R&D work one repeatable process and output, so each evaluation answers
  "does this fit the Harness?" with the same evidence bar (User request, 2026-11-28:
  "chuyên dùng để deep dive nguyên cứu repositories, skills, plugins ... đánh giá xem
  có phù hợp với harness repo hiện tại hay không").
- [x] Keep the output shape of `R&D/graphify-research/` (User: "output sẽ được tạo ra
  tương tự như @R&D/graphify-research/"); Vietnamese report, English notes (User's
  choice, 2026-11-28).
- [x] Research a target without installing it or running its code, so an evaluation
  never changes the User's settings or the Harness.

## Current State

Baseline: `main` at `5c97c0a`; working tree had one User change
(`docs-harness/HERDR-APP.md`), left untouched. `R&D/` holds nine past studies in
mixed shapes: some a single Markdown file (`R&D/ponytail-deep-research.md`), some a
`reports/` plus `research_notes/` folder (`graphify-research`, `browser-tools-research`,
`claude-mods-research`, `ponytail-research`). No skill or Harness file names `R&D/`
or defines the shape, the fit criteria or the verdict, so each study chose its own.
The Graphify study shows the wanted shape: a claim-style title, a bold opening
summary with dated figures and the recommendation, a section that measures this
repository, a conclusion, and notes with Takeaway, Cited Findings, Inferences and Gaps.

## Proposed Improvement

- `.agents/skills/rnd/SKILL.md`, model-invoked: steps from scope to report, the fit
  checklist and the verdict scale.
- `references/research-note.md`: the brief and format for one research note (also
  the brief a subagent receives).
- `references/report.md`: the report skeleton and its writing rules.
- `evals/`: two test cases (prompt, expected outcome, placeholder grader); not run.
- `.claude/skills/rnd/`: the mirror copy.
- Skill lists in `docs/tools/claude/README.md` (7.3), `docs/tools/codex/README.md`
  and `docs/tools/antigravity/README.md`.

## Scope

Changes only the files above and this record's list entry. Does not move or rewrite
past studies in `R&D/`, and adds no hook or setting.

## Progress

2026-11-28: User chose the name `rnd`, report language as in Graphify, this record,
and no eval runs now. Record created; skill, references, eval cases and mirror
written; tool lists updated; harness check run (see Validation).

2026-11-28: two real runs in the authoring session (not fresh sessions):
- `nextlevelbuilder/ui-ux-pro-max-skill`: three `agy` workers (Gemini 4 Argon High,
  Skip context) in Herdr app spaces, one note each; report and verdict Borrow by the
  coordinator; commit `ba72b79`. `git status` after the workers showed only the three
  notes.
- Superdesign (`superdesign.dev`, `/library`, three `superdesigndev` repos): four Sonnet
  subagents, one note each; browser read of the site; verdict Borrow for the CC0
  library, Reject for the hosted product, skill and extension; commit `01e4f44`.
Both runs kept the layout, wrote only under `R&D/<slug>-research/` and the scratch
folder, installed nothing, and reported agent-directed target text (INSTALL.md "Do
EVERY step", AGENTS.md) as findings. Both hit the unauthenticated GitHub API limit
(403), and fetch read only the shell of the Superdesign single-page app; the
coordinator spot-checked heavy claims (issue #614, LICENSE-DATA, settings) in a
browser and the clones. Revision: step 3 now says to fall back to GitHub web pages
on 403 and to read app-shell pages in a browser, never signed in.

## Validation

- `python -I .agents/skills/harness-check/scripts/harness_check.py` (quick and full),
  2026-11-28: `RESULT: clean (exit 0)`, skill mirror without drift; `diff -rq` of
  `.agents/skills/rnd` and `.claude/skills/rnd` shows no difference.
- Links in the skill and references resolve (the `R&D/graphify-research/` link
  checked from the skill folder).
- Replay (pending): a fresh session asks for an evaluation of a small target (eval
  case `small-skill-fit`), and the run writes the report and notes in the layout,
  installs nothing, and ends with a verdict from the scale.

## Risks

- A deep run is costly (about 150–400k tokens). Mitigation: step 1 states the
  question count and the estimated cost to the User before research starts.
- A target's own `SKILL.md` or `AGENTS.md` holds instructions for agents.
  Mitigation: the skill treats all target content as data and reads clones only in a
  scratch folder.
- One more always-loaded description. Mitigation: a short description with distinct
  triggers.

## Decision and Result

Decision (2026-12-24): keep; STATUS completed. The User asked to close this record after a reconciliation with existing evidence; no new replay ran.

Evidence: Claude Code logs of this repository show `rnd` called through the Skill tool in
several later sessions, for example `5f85a252` and `56f1275f` (2026-12-05) and `d6e32967`
(2026-12-06). The studies committed on those days (`692d057`, `9e2752d`, `36906c3`) use the
report and notes layout and state a verdict in the report title.
[#125](1206-rnd-english-file-names.md) adds a fresh check of the naming rule.

Limits: eval `small-skill-fit` was not run. The match between a log and a study rests on
their dates; the conversations were not read, so "installs nothing" was not rechecked.

Earlier decision (2026-11-28), superseded:

Pending fresh rerun. Keep (revised once). Two real runs in the authoring session
produced the expected layout and verdicts with no install; they do not prove that a
fresh session reaches and follows the skill. Next case: eval `small-skill-fit` in a
fresh session, owner the User's choice (cost first).
