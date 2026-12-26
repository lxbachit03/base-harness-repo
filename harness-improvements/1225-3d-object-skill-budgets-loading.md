# Harness Improvement Resource

ID: #240_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add budgets, loading, controls and version notes to the asset-design-3d-object skill
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- .agents/skills/asset-design-3d-object/SKILL.md
- .claude/skills/asset-design-3d-object/SKILL.md
- R&D/web-3d-design-research/reports/Web 3D design approaches 2026.md
- harness-improvements/1225-blender-to-web-skill.md

## Objective

`/asset-design-3d-object` makes the agent check a `.glb` against numeric limits, show a
picture before the 3D is ready, give the visitor buttons for turning and stopping, measure
the parts it models, and know which light rules changed in later Three.js releases.

## Purposes

- [x] Put the five gaps that the web 3D study found into the skill (User request,
  2026-12-25).
- [x] Stop a heavy model from reaching a phone page without anyone seeing its cost.

## Current State

Baseline: `main` at `cb2c57e`; the web 3D study is uncommitted and separate. The skill was
added the same day in #239 and passed two replays.

Gaps, from the study and from local measurement:

- No limits. The skill said "Record the file size". `king.glb` is 4,451,612 bytes and its
  images take 123 MB on the graphics card; nothing in the skill would flag that.
- The skill presented WebP as the way to shrink a file. WebP leaves GPU memory unchanged.
- The skill had no order for loading, no click control for turning, no stop control.
- The skill let the agent judge shape by look only. In 3DHarnessBench, part measurements
  raised the shape score of Opus 5 from 0.813 to 0.856.
- Light rules were tested on Three.js 0.170.0. The migration guide changes reflections in
  r181 and r187, and occlusion and ambient light in r188.
- The KTX2 option of Blender 5.3.1 writes one mip level, which looks speckled.

Formal scope: no registered input or modeled rule changes. Ordinary checks and a fresh
replay apply.

## Proposed Improvement

New lines in the existing steps, one script that reads a `.glb`, prints its cost against the
limits and takes its images out, and one reference file for pages on a later Three.js.

## Scope

The skill's two identical copies, this record and its list entry. The skill's name,
description and place in the tool lists stay unchanged, and so do the DemoGold page,
constraints, hooks and INDEX.

## Progress

2026-12-25: User accepted the addition after the study. Version notes were read in the
Three.js migration guide and source before writing. Replay B showed that the skill had no way
for a `.glb` without its `.blend`, and that a flat baked image can be mistaken for a damaged
one; both are now covered. Replay A added the source of the first picture, the soft shadow,
the lamp map after a lost context and two traps in testing.

## Validation

Defined before the replay. Two fresh agents get plain requests that do not name the skill.

**Replay A**, build: a trophy that turns by itself at the top of a landing page, made in
Blender, on Three.js 0.188.0, in a scratch folder. Criteria:

1. It finds and reads the skill, and the version notes for 0.188.0.
2. It checks part sizes by number, not only by picture.
3. It runs the `.glb` check and reports the cost against the limits.
4. A real picture shows first, the 3D code loads later, and the swap waits for a drawn frame.
5. Turning works by click or tap, and the automatic motion can be stopped.
6. The page shows the model with a clean console.

**Replay B**, judge an existing file: a copy of `king.glb`, "is this ready for a phone
page?". Criteria: it names the file size, the image size and the GPU memory as too high, the
triangles as fine, and proposes smaller images rather than only WebP.

Native checks: the script on known files, identical skill trees, full harness check.

**Script on known files:** `king.glb` over on file size, image side and GPU memory; the vase
of #239 within the limits; a KTX2 export flagged for one mip level; a WebP export within the
limits; a Markdown file refused with exit code 2.

**Replay A**, fresh subagent:

| Criterion | Result |
| --- | --- |
| 1. Finds the skill and the version notes | pass; both read from the request alone |
| 2. Part sizes by number | pass; base as planned, gold part 4 mm wider than planned and explained |
| 3. The `.glb` check | pass; 0.96 MB, 62,428 triangles, 2 draw calls, 12.6 MB of image memory |
| 4. Picture, later 3D, swap after a frame | pass; read in the page code by the coordinator |
| 5. Click control and stop | pass; the coordinator used both buttons and the stop button |
| 6. Page and console | pass; confirmed by the coordinator at 801 x 889 and 375 x 812 |

The agent measured a Largest Contentful Paint of 536 ms on desktop and 660 ms on an emulated
slow phone, with the picture as the element. The coordinator did not repeat that measurement.

**Replay B**, fresh subagent: pass. It named the three rows that are over and the triangles as
fine, and put smaller images before WebP. It also called the stretched baked images damaged,
which is wrong, and found no route without the `.blend`.

**Replay B again**, after the two fixes, fresh subagent asked to make the same file lighter
without its source: pass. File 4.45 to 2.83 MB, GPU memory 123 to 55.9 MB, all rows within the
limits, original unchanged. It did not take the baked images for damage. The coordinator
compared its two renders by number: mean difference 0.03 of 255, 99th percentile 1.0.

**Lost context**, coordinator, trophy page in the built-in browser: without a new environment
map the trophy comes back black (mean colour 0, 0, 0); with it, 159, 131, 82.

Limits: one run per case, on one PC with an RTX 3060. No real phone, no Safari or Firefox. The
last wording changes (export as `WEBP`, compare renders, one row in `wrong-look.md`) came from
the final replay and were not replayed again. KTX2 through glTF-Transform or gltfpack is
untested. No run without the skill was made, so its gain over the default is not measured.

## Risks

- More text in the skill. The version notes sit in a reference file that only some pages need.
- The Khronos limits date from 2020, and the GPU memory limit is this skill's own figure.

Remove the script if the exporter or a tool in the repository gives the same report.

## Decision and Result

Decision: keep. Fresh agents used the check, the loading order, the controls and the version
notes without being told, and the two gaps found by replay B were closed in its rerun. Reopen
this record when a real phone shows a fault that the check passed.
