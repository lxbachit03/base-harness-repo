# Harness Improvement Resource

ID: #247_IMPROVE_HARNESS_1226
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add Motion Studio and its 21 HyperFrames skills
CREATED: 2026-12-26
STATUS: completed
REFERENCES:
- .agents/skills/hyperframes/UPSTREAM.md
- .claude/hooks/motion_studio_env.sh
- .claude/settings.json
- .agents/skills/harness-check/scripts/harness_check.py
- docs/tools/claude/README.md
- R&D/motion-studio-research/reports/Motion Studio makes good Vietnamese explainers here - adopt the whole set with three fixes.md
- harness-improvements/1226-rnd-install-and-run-in-full.md

## Objective

A Claude Code session in this repository can make a motion-graphics video with Motion Studio
0.4.1 on HyperFrames 0.8.181, with all 22 skills present and no feature removed.

## Purposes

- [x] Integrate the complete target instead of a trimmed one (User, 2026-12-26: "Tích hợp trọn
  bộ", after the study's report).
- [x] Make videos such as the Base Harness introduction from inside this repository.

## Current State

- Baseline: `main` at `8502630`, 46 skills per mirror; the study's files are uncommitted.
- The study installed and ran the whole set in a scratch copy. Its three required changes: both
  skill mirrors, the broken `SKILL.md` header, no machine paths in shared settings.
- `.claude/settings.local.json` is tracked here, so the place the report named for machine paths
  would still publish them.
- `harness-check` compares every file of the two mirrors, `node_modules` included. FFmpeg is
  installed in `.claude/skills/motion-studio/node_modules` only, so the mirror row would drift.
- Motion Studio has no licence and this repository is public.

## Proposed Improvement

- All 22 skills in `.agents/skills` and `.claude/skills`.
- `motion-studio/SKILL.md`: same description in single quotes, so its header parses.
- The 21 HyperFrames skills are listed by name only (`skillOverrides`), so Claude can call them
  while their descriptions, about 2,700 tokens (estimate), stay out of every session.
- Git ignores `motion-studio` in both mirrors until its author permits redistribution. The
  HyperFrames skills are tracked with their Apache-2.0 licence and a list of changes.
- A SessionStart hook finds the skill through `CLAUDE_PROJECT_DIR`, runs the skill's own session
  script and sets the FFmpeg paths. It does nothing on a computer without Motion Studio.
- `.claude/settings.json` sets three HyperFrames values: no skill installs, no update check, no
  telemetry.
- `harness-check` skips `node_modules` and `.tools` when it compares skills.

## Scope

The items above, the skill lists in `docs/tools`, this record and its list entry. No file of the
User's home folder, no HeyGen account, no other skill. The `usage` command stays as upstream wrote it.

## Progress

2026-12-26: record created; skills, hook, settings and lists added.

2026-12-26, revision after the first fresh session: the 21 skills were first made user-invoked,
as in the study's trial. The fresh session chose Motion Studio but could not load `hyperframes`
and asked the User to type it. Replaced with `"name-only"`; their `SKILL.md` files equal upstream
again, apart from the pinned version.

## Validation

- `harness_check.py` full: `RESULT: clean`; 68 skills, 1,490 files mirrored, with
  `node_modules` present on one side. `claude plugin validate .claude/skills`: passed.
- No registered formal check changed: `Changed since baseline: 0`, freshness current.
- Hook run by hand: 0.2 s, FFmpeg and FFprobe found; with no skill present it writes nothing.
  With that environment, `npx hyperframes` gave 0.8.181 and rendered a 6 s draft in 9.7 s.
- No untracked file that Git would add contains this computer's user folder.
- Fresh Claude Code session, asked in plain Vietnamese for a short video, no skill named: it
  chose Motion Studio, opened the gallery and asked for the style. It then stopped, because
  `hyperframes` was user-invoked.
- After the change to `"name-only"`, the same session loaded `hyperframes` with the Skill tool
  without error and wrote its brief. Its shell had the FFmpeg path, the pinned `npx` and
  telemetry off, so the SessionStart hook ran.
- The host lists `motion-studio` with its description and the other 21 by name only.

Not run: a video built to the end from this repository's install (that session waits for the
User to confirm its brief), a brand-new session after the revision, and Codex, OpenCode and
Antigravity. On Codex, `allow_implicit_invocation: false` may stop one skill from loading
another, as it did here.

## Risks

- The preview server of 0.8.181 accepts writes from other sites while it runs. Stop it after use.
- `hyperframes usage` reads the login of Claude Code or Codex to show the remaining quota.
- Running `setup.mjs` again writes absolute paths and a second hook into `.claude/settings.json`.
- A clone on another computer has the HyperFrames skills but not Motion Studio;
  `docs/tools/claude/README.md` gives the install steps.

## Decision and Result

Keep; completed 2026-12-26. Limits: see "Not run" above.
