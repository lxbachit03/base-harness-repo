# Harness Improvement Resource

ID: #249_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Keep each skill's setup inside that skill
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- docs/rnd-setup/README.md
- harness-improvements/1226-add-motion-studio.md
- harness-improvements/1226-merge-visual-explainer-skills.md

## Objective

Each skill that needs an install holds its guide, script and check in its own `setup/` folder.
`docs/rnd-setup/` keeps the order for a new computer, `check.ps1` and the parts no skill owns.

## Purposes

- [x] Move the setup into the matching skill (User, 2026-12-26: "move phần setup vào skill
  tương ứng luôn").
- [x] Set up this repository on another computer from start to finish (User, 2026-12-26).

## Current State

- Baseline: `main` at `223403c` with uncommitted work. The guides sat in `docs/rnd-setup/`, so a
  running skill had no path to them, and Visual Explainer and Blender MCP each had two copies of
  their install steps.
- `.gitignore` excluded the whole `motion-studio` folder, so a clone had nothing there to follow.
- `z3-constraints/references/checking.md` is an input of a registered check; it stays unchanged.

## Proposed Improvement

| Skill | `setup/` holds |
| :--- | :--- |
| `visual-explainer` | npm packages, FFmpeg; `references/setup.md` keeps only what is not install steps |
| `motion-studio` | guide and `install.ps1` in Git; the unlicensed zip is ignored and copied by hand |
| `asset-design-3d-object` | Blender, Blender MCP, `install.ps1`; the steps left `blender-mcp.md` |
| `formal-verification` | Z3, cvc5, TLC, Lean, Rocq, `install.ps1`; the specialist skills link to it |
| `desktop-control` | `agent-desktop` |
| `prd-research` | `pypdf`, `pdfplumber` |
| `typesafe-ai` | the API key |

The guides are Vietnamese because the User follows them by hand. The HyperFrames skills keep their
own upstream setup notes. Base programs, other agents, HAD and accounts stay in `docs/rnd-setup/`.

## Scope

Those skills in both mirrors, links in `tla-workflows`, `lean-proofs`, `rocq-proofs`,
`z3-constraints` and `docs-harness/DESKTOP-CONTROL.md`, `docs/`, one benchmark link and
`.gitignore`. No install runs without the User's yes.

## Progress

2026-12-26: guides moved, links repointed.

## Validation

- Clean clone with the uncommitted files: `harness-check --quick` clean with `motion-studio` not yet
  installed. Its `install.ps1` stops without the zip, installs both mirrors with it, gives the same files as
  the copy in use, and refuses a second run. The clone was on the same computer, not a new one.
- `formal-verification/setup/install.ps1` ran for TLC with a file already here. The Blender script ran
  before the move, into a scratch folder, and changed only its path. Downloads of Z3, cvc5 and Lean, and
  every `winget` line, did not run; only their addresses or package names were checked.
- Links in the 31 touched files resolve. Mirrors match. No registered formal input changed.
- Fresh Haiku Explore agent, five requests with a missing tool, read-only: it reached the right guide and
  command each time in 2 to 4 files and asked for the User's yes. It found that the formal guide had no
  command for one tool; added.

## Risks

- A computer where only one mirror gets the zip shows a mirror difference until `install.ps1`
  copies it to the other.
- Before the install, `motion-studio` is a folder without `SKILL.md`; hosts skip it.

## Decision and Result

Keep. Each of the seven skills holds its own setup, and `docs/rnd-setup/` links to them in order.
