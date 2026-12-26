# Harness Improvement Resource

ID: #245_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the original teach, Anatomy and Visual Explainer skills
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- .agents/skills/matt-teach/SKILL.md
- .agents/skills/anatomy/SKILL.md
- .agents/skills/lesson-path/references/teach.md
- .agents/skills/visual-explainer/SKILL.md
- R&D/teach-research/reports/Keep the full teach skill - a new session resumes the course from files.md
- R&D/anatomy-research/reports/Keep the full Anatomy skill for real mechanisms - not as the default diagram.md
- R&D/visual-explainer-research/reports/Keep the full Visual Explainer - the installed copy needs its packages.md
- harness-improvements/1225-lesson-path-from-balesbh.md

## Objective

The upstream skills behind `lesson-path` can be run on their own: `matt-teach`, `anatomy` and
`visual-explainer-original` exist in both skill mirrors, next to the adapted versions.

## Purposes

- [x] Have the original skills available besides the enhanced `lesson-path` (User, 2026-12-25:
  "tạo thêm một cái skill gốc của autonomy và skill gốc của teach. Với skill teach thì thêm
  prefix "matt". Ngoài ra thêm cái skill gốc của skill visualizer luôn").

## Current State

- Baseline: `main` at `020df35`, clean, 43 skills per mirror.
- "autonomy" is read as Anatomy: the study of 2026-12-23 covers exactly teach and Anatomy, and
  no skill or source named autonomy exists in Base or BaleSBH.
- `lesson-path` holds only a method adapted from teach. No Anatomy file was in Base.
- `visual-explainer` is an adapted copy: models off, no remote fonts, a shorter `SKILL.md`, and
  no MCP, PPTX or video code.
- The study advised Borrow for teach and Pilot for Anatomy; the User now asks for the skills.

## Proposed Improvement

Copy each skill from its studied commit with the MIT notice. Change only what conflicts here.

| Skill | Source commit | Changes |
| :--- | :--- | :--- |
| `matt-teach` | `mattpocock/skills` `6634aff` | Name; in a Harness repository it asks for a folder outside any repository, because `./lessons/` equals `Lessons/` on Windows and learning records are personal |
| `anatomy` | `wheresryan22/anatomy` `1482e84` | No file changed. Left out: built example HTML and PDF (about 25 MB, rebuilt by each `build.mjs`), upstream tests, repository files |
| `visual-explainer-original` | `nicobailon/visual-explainer` `916b212` | Name, also in the ten `commands/`; user-invoked only, so ordinary HTML reports keep using `visual-explainer`; left out: Pi extension and plugin manifest |

## Scope

The three new folders in both mirrors, the skill lists in `docs/tools/claude`, `codex` and
`antigravity`, this record and its list entry. No existing skill, INDEX, hook or setting.

## Progress

2026-12-25: record created, skills copied, skill lists updated.

## Validation

- `harness_check.py` full: `RESULT: clean`; 46 skills, 503 files mirrored.
- Copies against upstream: `anatomy` equal except the added notice in `LICENSE`;
  `visual-explainer-original` and `matt-teach` differ only as listed above.
- `anatomy`, in a scratch copy: all seven framework-free examples build. Four pages equal the
  upstream page. `push-button` and `arcade-cabinet` are equal once their PDF is present (the
  build then adds a PDF link). `raptor-engine` still differs with its PDF present; the diff
  seen before that showed one number that differs in its last decimal.
- `visual-explainer-original` rendered one small test page, exit 0. Its visual check was
  skipped: `playwright-core` is not installed.
- Fresh replay, one Sonnet 5.6 subagent, first turn of `/matt-teach` on DNS, no writes: it asked
  for a folder outside any repository and for the reason to learn, and planned every file there.
- The host lists `anatomy`. It does not list the two user-invoked skills, as intended.

Not run: a new Anatomy figure, its browser checks and printing, the video, PPTX and MCP parts of
Visual Explainer, a full `matt-teach` lesson, and other hosts. No formal claim is affected.

## Risks

- `anatomy` is model-invoked as upstream wrote it. Its description (1,018 characters, about 250
  tokens) loads in each session and triggers on ordinary explanatory diagrams.
- `anatomy` example builds write beside the script. Run them in a copy of the folder, or the
  two mirrors differ.
- `anatomy/scripts/publish.mjs` can fork, push and open a public pull request. Upstream and
  #009 both require the User's explicit yes.
- `visual-explainer-original` loads Google Fonts in its pages, runs `<ve-flow>` models from the
  page source by default and needs npm packages that are not installed for MCP, PPTX and
  video. Use it on trusted sources.

## Decision and Result

Keep; completed 2026-12-26. Limits: see "Not run" above.

The User was offered user-invoked only for `anatomy` and chose to keep automatic invocation
(2026-12-26: "Giữ tự kích hoạt").

The User also chose to keep both `visual-explainer` (adapted) and `visual-explainer-original`
under these names (2026-12-26: "Giữ cả hai"). Later that day the User asked for one skill:
[#248](1226-merge-visual-explainer-skills.md) merged both into `visual-explainer`.
