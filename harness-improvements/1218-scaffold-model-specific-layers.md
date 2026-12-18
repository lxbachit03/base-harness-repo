# Harness Improvement Resource

ID: #210_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Select exact model add-ons in newly scaffolded Harness layers
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs/raw-requirements/layers/layers.json
- docs/raw-requirements/skills/init-harness-repo.json
- docs-harness/layers/README.md
- .agents/skills/init-harness-repo/SKILL.md
- .agents/skills/init-harness-repo/scaffold.md
- .agents/skills/init-harness-repo/scripts/scaffold.py

## Objective

Generate a linked layer-1/agents guide and separate shared toggles
from the Base exact model and effort selection rule at startup and status checks.

## Purposes

- [x] Keep common instructions active without loading guidance for another model or effort.

## Current State

The User accepted this part of #203 for phase 3. Base E:/personal/base-harness-repo,
main at 0fa1beb, clean after the phase 2 commit.
A disposable run produced eight files and 18 local links. The minimal
scaffold loaded every enabled direct instruction, with no agents folder
or model filter. Base already has an exact selector and user-owned
activation switches. Layer requirements 1–4 call for model selection.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs/raw-requirements/layers/layers.json:45` — "không load những instruction của AI model khác" — Route model add-ons separately from shared instructions.

## Proposed Improvement

Keep the scaffold self-contained. Use the existing Markdown generator,
guarded write boundary and link checks. Compare selections with the
Base selector. Revisit the guide if the Base matching rule changes.

## Scope

Both init-harness-repo skill copies and this routed record. Preserve
the four answers, generic layers and existing-file protection. No
instructions for a particular vendor are installed.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Added the agents directory guide, routing links and corresponding
generator checks to both copies. Kept model and effort out of the
interview and preserved the authoring and activation decisions.

## Validation

Fresh read-only scenario and acceptance criteria. Given a generated
map and several enabled model files, identify only the matching path,
keep shared enabled guidance, handle missing effort, disabled and unknown
models, and leave all toggles alone. Check both default and custom routes.

- Ran preview, write and check on disposable Git roots. Both skill trees
  produced byte-identical default outputs. The nested folder and custom
  routing name included Vietnamese, spaces, parentheses, # and %. Each
  generated nine Markdown files and 24 working local links. The preview
  created nothing. Repeated writes reported conflicts with no changes.
- Kept a root instruction and the existing agents guide by explicit path.
  Their bytes and an existing add-on stayed unchanged. A deleted guide
  and an omitted link to the selection rules each failed check with exit 1.
  Git reported eight ignored paths on the default layout and one on the
  custom layout. This is local ignore policy. No Git rules changed.
- Exercised Base select_layers against the generated layout with temporary
  add-ons. Eleven cases covered high, disabled low, unmatched effort,
  ID alone, another model, legacy without a checkbox, family prefix,
  wrong case, unknown model and the two documentation names. Only an
  exact candidate was inspected. Every enabled selection asked for a
  path announcement. The minimal installation itself uses the generated
  instructions and has no dependency on the Base checker.
- A fresh reader selected only shared.md and agents/alpha-1-high.md.
  It noticed the heading suffix and that the investigator's sample links
  were appended to the wrong section. Clarified the Activation prefix,
  regenerated the sample and put its added links under layers. The reader
  confirmed 11/11 layer links, the suffixed heading, the same selection
  and no fallback for disabled or missing effort variants. No User
  question or toggle changes. The sample hashes matched after replay.

Full Harness Check, record and finding checks passed. The separate
Registry comparison found no affected checks. All six remained CURRENT
with recorded PASS. No solver rerun or evidence update.

## Risks

Unexpected template output can overwrite local policy or misroute a
session. Check custom folders and collisions in temporary targets, then
confirm the disk verifier catches a missing route and a missing file.

## Decision and Result

Decision: keep. New scaffolds select exact model add-ons while retaining
enabled shared guidance. Existing checkouts were not migrated.
