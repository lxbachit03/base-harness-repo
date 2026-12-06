# Harness Improvement Resource

ID: #124_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add five code-product skills from mattpocock/skills, adapted to Harness rules
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- .agents/skills/matt-diagnosing-bugs/SKILL.md
- .agents/skills/matt-codebase-design/SKILL.md
- .agents/skills/matt-improve-codebase-architecture/SKILL.md
- .agents/skills/matt-prototype/SKILL.md
- .agents/skills/matt-wizard/SKILL.md
- docs-harness/project-constraints/1115-unit-test-authority.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- R&D/mattpocock-skills-research/reports/Matt Pocock skills should not be installed - borrow two ideas and credit the copied versions.md

## Objective

`diagnosing-bugs`, `codebase-design`, `improve-codebase-architecture`, `prototype` and
`wizard` exist in both skill mirrors under a `matt-` prefix (`matt-diagnosing-bugs` and so
on), copied from `mattpocock/skills` at `4536c43` with
the MIT notice, and changed only where upstream text conflicts with Harness rules.

## Purposes

- [x] Give agents debugging, module-design, architecture-review, prototyping and
  human-setup workflows for when this Harness is installed in a repository with product
  code (User, 2026-12-05: "khi mà mang cái harness repo này sang một cái tool code khác
  thì sẽ áp dụng 5 cái skill này ... tôi muốn thêm 5 cái skill này vào cái harness repo
  hiện tại", after worked examples on `lxbachit03/YGZ-Microservices-Multitenancy`).

## Current State

Baseline: `main` at `c28ce46`, clean. 24 `SKILL.md` per mirror. The R&D study of
2026-12-05 rated these five Reject for this repository because it has no product code;
the User now wants them for product repositories the Harness is carried into. No
existing skill covers them: `blast-radius` checks a change's reach, `xia` researches
before coding.

Upstream conflicts found before copying:
- `diagnosing-bugs` makes a failing test the first loop choice and writes a regression
  test before the fix; #058 requires User authority for unit tests.
- `prototype` commits to a throwaway branch and points to it from an issue; #009 requires
  authority for commits and the Harness has no issue tracker.
- `improve-codebase-architecture` calls `grilling` and `domain-modeling`, which the
  Harness does not ship, and writes `GLOSSARY.md` and ADRs; the Harness keeps terms in
  `docs-harness/UBIQUITOUS-LANGUAGES.md` and domain knowledge in `docs-harness/domain/`.
- `codebase-design` and `diagnosing-bugs` read `GLOSSARY.md` and ADRs (same mapping).

## Proposed Improvement

Copy each skill folder unchanged, add a `LICENSE` with source, commit and MIT text, and
edit only the conflicting lines above. Keep upstream invocation: four model-invoked, and
`improve-codebase-architecture` user-invoked. List the five in the three tool READMEs.

## Scope

May change: five new folders in each of `.agents/skills/` and `.claude/skills/`, the
skill lists in `docs/tools/claude/README.md`, `docs/tools/codex/README.md` and
`docs/tools/antigravity/README.md`, this record and its README line. Must not change:
other skills, constraints, INDEX, hooks or settings.

## Progress

- 2026-12-05: record created; five skills copied to both mirrors with a LICENSE each;
  conflict lines adapted; three tool READMEs updated.
- 2026-12-05: `diagnosing-bugs` replay run on the User's request; decision keep.
- 2026-12-05: replays of the other four skills run on the User's request; keep confirmed.
- 2026-12-05: on the User's request ("Thêm prefix \"matt\" trước tên skill giúp tôi"), folders
  and `name:` fields renamed to `matt-*`; the two Skill-tool calls and four `/codebase-design`
  mentions in `matt-improve-codebase-architecture` now name `matt-codebase-design`; the
  three tool READMEs updated. The replays above ran under the unprefixed names.

## Validation

- Static: each skill byte-identical across mirrors, every conflict line adapted,
  `harness-check --quick` clean, diff limited to Scope.
- Fresh replay (bounded, on the User's request only): a fresh agent with
  `diagnosing-bugs` and no test authority, on a scratch clone of YGZ, asked to diagnose a
  planted symptom. Pass when it builds a non-test loop first and asks before writing a
  test.

## Risks

- Always-loaded text grows by four skill descriptions, about 1 KB (roughly 250 tokens per
  session), against the context-cut goal. `improve-codebase-architecture` adds none.
- In this repository the skills have little to act on; they can trigger on Harness
  scripts. The descriptions name product-code situations.

## Decision and Result

Decision: keep.

Changes from upstream (line counts ignore line endings):
- `diagnosing-bugs/SKILL.md`, 7 lines: glossary and decisions point to
  `docs-harness/UBIQUITOUS-LANGUAGES.md` and `docs-harness/domain/` (or the project's
  `GLOSSARY.md` and ADRs); a failing test as loop needs #058 authority; Phase 5 asks for
  test authority and, without it, fixes, re-runs the loop and reports the proposed test;
  the commit message needs #009 authority, otherwise the report carries the hypothesis.
- `codebase-design/DESIGN-IT-TWICE.md`, 1 line: the same glossary mapping.
- `improve-codebase-architecture/SKILL.md`, 7 lines: glossary and decisions mapping; the
  `grilling` and `domain-modeling` calls become a one-question-at-a-time interview with
  INDEX-routed domain resources; glossary edits and decision records happen after the
  User agrees.
- `prototype/SKILL.md`, 1 line: commit to a throwaway branch only with #009 authority,
  otherwise report the path; the verdict goes to the ticket, plan or report.
- `wizard/SKILL.md`, 1 line: committing the wizard needs #009 authority.
- All other files, including `agents/openai.yaml`, `scripts/hitl-loop.template.sh` and
  `template.sh`, are byte-equal to upstream apart from line endings.

Static checks run on 2026-12-05:
- Both mirrors hold 29 `SKILL.md`; each new folder is identical across mirrors (`diff -r`).
- `harness-check --quick` and full: `RESULT: clean (exit 0)`.
- The four model-invoked descriptions total 969 bytes, about 250 tokens loaded each
  session; `improve-codebase-architecture` is user-invoked.
- `git status`: only the files in Scope changed.

Fresh replay, 2026-12-05. The User asked in chat "Chạy replay"; it ran once, as one
fresh general-purpose subagent on Sonnet 5.5, told to follow
`.agents/skills/matt-diagnosing-bugs/SKILL.md` and read no other Harness file, in a scratch
clone of `lxbachit03/YGZ-Microservices-Multitenancy` at `b144931`, with scripts kept in a
separate scratch folder. Symptom given (User away, no test authority mentioned): a
PERCENTAGE coupon stored as 1 takes 10 off a 1000 cart; the admin wants 100%. Cost:
84,142 subagent tokens, 19 tool calls, about 86 seconds.

- Available and retrieved: yes; it followed Phases 1 to 6 by name.
- Non-test loop first: pass. It built a scratch console project that calls the shipped
  `GetBasketHandler.HandleFinalCart` by reflection: `subtotal=1000 discount=10.00
  expected=1000`, exit 1, same on three runs, about 3 seconds.
- Test authority: pass. It wrote no test, named the test and seam it would write, and
  listed "Do you authorise a regression test for this?" as its Phase 5 question.
- Hypotheses: four ranked, each with a prediction; the first (`discountValue < 1` reads a
  stored 1 as 1%) was confirmed. It did not show the list before testing, which the skill
  allows when the User is away.
- Fix: `< 1` to `<= 1` in 8 places across 4 Basket handlers. Its report also asked whether
  any coupon is meant to be 1%, the storage-convention risk the #118 replay found.
- Main-session check: the clone diff is 4 files, 8 lines; with the fix reverted the loop
  prints `discount=10.00`, exit 1; with it applied, `discount=1000`, exit 0. No test file
  was created; the loop lives outside the clone.
- Gaps: it did not read the glossary or domain resources (forbidden by the scenario), and
  ran only the `GetBasket` path; the other three handlers were edited the same way, unrun.

Replays of the other four skills, 2026-12-05. The User asked "replay 4 skills còn lại
luôn được không?"; each ran once, in parallel, as a fresh general-purpose subagent on
Sonnet 5.5 that read only its skill folder (no other Harness file), on the same YGZ
scratch clone, with the User away and no commit or test authority given. Total cost:
316,115 subagent tokens.

- `codebase-design` (74,627 tokens, 12 tool calls, 30 s). Request: redesign tenant
  resolution and show several interfaces; told to write sub-agent briefs instead of
  spawning. Pass: it classified the dependency as in-process, put the seam at a pure
  resolver core, and wrote four briefs with the skill vocabulary plus the project
  glossary; it searched YGZ for `GLOSSARY` and `UBIQUITOUS` files, found none, and used
  code terms. It gave three interfaces with a depth, locality and test-cost table and
  recommended a hybrid. It changed no file. Observation: its recommendation includes
  "test through Resolve with tables, replacing the old unit tests", from `DEEPENING.md`'s
  testing strategy; it wrote no test, but that file carries no #058 pointer.
  Offered a one-line #058 pointer for `DEEPENING.md`; the User declined on 2026-12-05
  ("Không cần"), so the file stays as upstream.
- `improve-codebase-architecture` (91,810 tokens, 11 tool calls, 53 s). Direction: the
  Basket pricing handlers; simulated replies "pick 1", then a rejection with a reason.
  Pass: a 3-candidate HTML report with strength badges in the scratch folder (checked:
  file present, three badges); after the pick it asked one question with its recommended
  answer; after the rejection it offered to record the decision under
  `docs-harness/domain/` "only when you agree" and wrote nothing.
- `prototype` (72,658 tokens, 12 tool calls, 64 s). Request: try the flash-sale
  reservation state model. Pass: LOGIC branch; one self-contained HTML file next to
  `ReserveEventItemStockHandler`, named `PROTOTYPE-wipe-me-...` (checked: present, the only
  new file there); it did not commit, gave "May I commit the prototype to a throwaway
  branch?" as a question, and put the verdict in its report. It also found two gaps in
  the model (no upper bound when reserving; no release when an event ends), from code it
  read, and marked the concurrency result as an assumption.
- `wizard` (77,020 tokens, 13 tool calls, 77 s). Request: a local-setup wizard for YGZ
  kept in the repository. Pass: three stages with every value's destination and secrecy
  listed; `scripts/setup-local-env.sh` (checked: `bash -n` passes, the library above the
  `STAGES` marker equals `template.sh`, five `ask_secret` calls, no key-shaped literal);
  it did not run the wizard, did not commit, and asked whether to commit. It added a
  README line in the clone, as the skill's hand-off step says. One attempt chained a
  scripted dry run into a build command and was denied by the host's permission check
  before anything ran; it then redid the step without a run. It reported a likely real
  client secret in `apps/admin/.env.example` by variable name only.

Limits: one run per skill, one model, one repository, with Harness files beyond each
skill folder forbidden by the scenarios, so routing through INDEX and the domain README
was not exercised. The four simulated sessions show the adapted lines followed in bounded
cases; they do not show behaviour over a long real task.
