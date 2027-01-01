# Harness Improvement Resource

ID: #248_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Merge the two Visual Explainer skills into one complete skill
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/visual-explainer/SKILL.md
- .agents/skills/lesson-path/scripts/render_lesson.mjs
- harness-improvements/1225-original-teach-anatomy-visual-explainer.md
- R&D/visual-explainer-research/reports/Keep the full Visual Explainer - the installed copy needs its packages.md

## Objective

One skill, `visual-explainer`, has every feature of the upstream skill and the working rules
this Harness needs. `visual-explainer-original` no longer exists.

## Purposes

- [x] Keep one Visual Explainer instead of two (User, 2026-12-26: "gộp cả hai skill chung lại
  thành một skill duy nhất là visualize explainer, còn visualize explainer original thì xóa đi").

## Current State

- Baseline: `main` at `223403c`, with uncommitted study files of 2026-12-26.
- `visual-explainer` is the adapted copy: models off, no Google Fonts, a short `SKILL.md`, no
  MCP, PPTX or video code. `visual-explainer-original` has them, is user-invoked only, and
  differs in the kit by those same two points.
- Measured in the 2026-12-26 study: in the original, MCP, PPTX and video stop on missing npm
  packages, and `mcp/server.mjs:18` reads a `package.json` two folders above the skill. In both,
  the visual check is skipped with exit 0. Two references point outside the skill.
- `lesson-path` imports `kit/render.mjs`. It turns models off itself, but its offline pages
  depend on the adapted kit adding no font links.
- No formal claim is affected.

## Proposed Improvement

Take the original as the base and keep the adapted copy's Harness rules.

| Point | Result |
| :--- | :--- |
| Code | Kit and plan renderer as upstream: Google Fonts, `<ve-flow>` models on. MCP, PPTX and video added |
| `mcp/server.mjs` | Reads `package.json` in the skill folder |
| Packages | Own `package.json` with five runtime packages and a lock file; `node_modules` ignored by Git |
| `SKILL.md` | Upstream text plus "In this Harness": output directory, read-only sources, evidence, commands, packages, border with `motion-studio`. Model-invoked. Upstream's rule that turns chat tables into pages is left out, as before |
| `references/setup.md` | New: packages, FFmpeg, how to run each command |
| `lesson-path` | Removes the font links itself, so lessons still open offline |

Left out, as in #245: the Pi extension, its packages (about 150 MB) and the plugin manifest.

## Scope

`visual-explainer` and `lesson-path/scripts/render_lesson.mjs` in both mirrors, removal of
`visual-explainer-original`, `.gitignore`, the three tool guides and the affected records.

## Progress

2026-12-26: record created, skills merged, packages installed in both mirrors from the local npm
cache (44 MB each), original removed (53 tracked files per mirror).

## Validation

Run from the repository copy on Windows 11:

- `lesson-path`: the Base Harness lesson rebuilt by both mirrors equals the page built before
  the change (SHA-256 `cdb408ec…`). No font link in it.
- Page and state machine: exit 0, visual check ran with no problems. A plan rendered in a clone
  that has the files it cites; here the renderer correctly refused three deleted files.
- PPTX: 6 slides, exit 0; the file was not opened again. MCP: 2 tools, 10 prompts, a page written,
  two path escapes refused.
- Video: 30.2 s, 1920x1080, exit 0 in 53 s, with the FFmpeg of `motion-studio`; one frame viewed.
- Fresh replay, one Sonnet 5.6 subagent: the skill was listed and loaded, a Vietnamese comparison
  page passed the visual check. It named the right route for PPTX, MP4 and a product ad.
  In the final sheet its first figure is still cut at the right edge at 390 px, and the visual check
  did not report it: look at the sheet.
  It reported mixed command names in `video.md` and `slides.md`; `setup.md` maps them.
- `harness_check.py` full: `RESULT: clean`.

Not run: Codex, OpenCode and Antigravity; voice narration.

## Risks

- Pages request Google Fonts when opened. Offline they fall back to local fonts.
- The renderer runs code that a `<ve-flow>` model imports; `SKILL.md` limits it to own sources.
  The MCP server keeps models off unless started with `VISUAL_EXPLAINER_RUN_MODELS=1`.
- Another computer needs `npm ci` before the visual check, PPTX, MCP and video work.
- The PPTX export drops drawings; upstream behaviour.
- `npm audit` (2026-12-26): `pptxgenjs` 4.0.1 uses `image-size` 1.2.1, which a crafted image can hang
  (GHSA-5p2g-fcmc-qvqq, GHSA-w3rx-r6r6-pgpr). Export only trusted decks.

## Decision and Result

Keep; completed 2026-12-26. Limits: see "Not run" above.
