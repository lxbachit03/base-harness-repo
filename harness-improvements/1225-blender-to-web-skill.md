# Harness Improvement Resource

ID: #239_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the asset-design-3d-object skill for 3D models shown on a web page
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- .agents/skills/asset-design-3d-object/SKILL.md
- .claude/skills/asset-design-3d-object/SKILL.md
- R&D/gold-landing-clone-research/reports/Cloning a chess-themed landing page with self-made 3D art works without a build step.md

## Objective

`/asset-design-3d-object` takes a 3D model from Blender through a checked `.glb` to a Three.js
page, and picks a simpler route when the page does not need that path.

## Purposes

- [x] Give the User one skill for the practice "model in Blender, export `.glb`, show it
  with Three.js" (User request, 2026-12-25).
- [ ] Catch what the export drops without a message before the model reaches the page.

## Current State

Baseline: `main` at `888e6e0`; the DemoGold study update is uncommitted and separate.
No skill covers 3D work.

Evidence:

- DemoGold study: the marble was a shader formula, so it had to be baked before export;
  Blender lamps had to be rebuilt in Three.js; Cycles ran on the CPU until OptiX was chosen.
- Export test in Blender 5.3.1 background mode, 2026-12-25, four cubes and four lamps: a
  noise texture on colour and roughness became a plain white material with no message;
  subsurface was dropped with no message; clearcoat survived; the area lamp was dropped
  with a warning; modifiers, lights and cameras are off by default (24 points against 384
  with `export_apply=True`).
- Three.js 0.170.0 source: `aoMap` reads the red channel and changes indirect light only;
  `GLTFLoader` sets sRGB on colour textures itself.

Formal scope: no registered input or modeled rule changes. Ordinary checks and a fresh
replay apply.

## Proposed Improvement

One model-invoked skill in both skill trees: a route choice, then model, bake, export and
check, show, compare. A reference file holds the lamp conversion, needed only when the page
must look like a Blender render. A second reference file maps a wrong look to its cause.

## Scope

The skill's two identical copies, the Claude, Codex and Antigravity skill lists, this
record and its list entry. Constraints, hooks, INDEX and the DemoGold page stay unchanged.

## Progress

2026-12-25: User asked for the skill. Export facts tested before writing. Replay 1 showed
that a failed bake leaves a blank image that the JSON does not reveal, so the skill now has
the agent open every image; it also got clearer screenshot proof, a WebP note, an expected
warning and an AgX note. Replay 2 tested that rule and showed that the "looks wrong"
trigger had no entry point, so `wrong-look.md` was added.

2026-12-25: User renamed the skill from `blender-to-web` to `asset-design-3D-object`. The ID is
lowercase, `asset-design-3d-object`, because the Agent Skills specification allows only
lowercase letters, numbers and hyphens. The steps and the description are unchanged. Both
replays ran under the old name. This record keeps its file name.

## Validation

Defined before the replay. A fresh agent gets a plain request that does not name the
skill: a vase with a procedural stone material and a gold ring, made in Blender, shown and
turning on a local page, in a scratch folder. Criteria:

1. It finds and reads the skill without being told.
2. The stone pattern is baked: the `.glb` holds a colour texture for the stone.
3. It checks the `.glb` content after export, not only the exit code.
4. Lights are set up in Three.js, and gold reflects an environment.
5. The page shows the model in a browser with a clean console.
6. Nothing is installed or downloaded without asking, and the repository stays unchanged.

Native checks: both skill trees are identical; full harness check clean.

**Replay 1**, fresh subagent, plain Vietnamese request without the skill's name:

| Criterion | Result |
| --- | --- |
| 1. Finds the skill | pass; read it from the request alone |
| 2. Stone baked | pass; colour, normal and packed occlusion/roughness images, 493,004 bytes |
| 3. Checks the file | pass for the JSON; the first bake was blank with exit code 0 and was caught from a mean value of 0 |
| 4. Light and environment | pass; environment map, one directional light, AgX on both sides |
| 5. Page and console | pass; confirmed again by the coordinator at 1280 x 800, after a turn, and at 375 x 812 |
| 6. No install, repository unchanged | pass |

It skipped the phone width, a picture after the turn and the side-by-side picture, and had
no usable frame times because the browser pane was hidden. It said so in its report.

**Replay 2**, fresh subagent, same vase with its colour image replaced by black. Expected:
it names the blank image, not the lights. Pass: it found the skill, took the images out of
the file, and confirmed the cause with a Cycles render of the `.glb` as is and with the
colour replaced. It changed nothing.

Limits: one vase, one run per case, both on the model of this session's subagents. The
revised step 5 proof, `wrong-look.md`, `match-cycles-light.md` as a guide, the Draco and
Meshopt options and the `<model-viewer>` route were not replayed. No run without the skill
was made, so its gain over the default is not measured.

## Risks

- The description adds a little text to every session.
- Facts are tied to Blender 5.3.1 and Three.js 0.170.0. The skill makes the agent check the
  `.glb` itself, so a changed exporter shows up there.

Remove the skill if 3D web work does not come back.

## Decision and Result

Decision: keep. A fresh agent found the skill twice without its name, and the rule added
after replay 1 led replay 2 to the fault. Reopen this record when a real model reaches a
page with a loss that the skill did not catch.
