# Build log: harness-intro (Motion Studio 0.4.1 / HyperFrames 0.8.181)

Human side SIMULATED throughout. Times are local (SEAST).

## 00:39 Start: session retrieval, SKILL.md, broadside FRAME.md, handoff.md
- Session retrieval run from the disposable copy (D:/repos not touched). harness_check: RESULT clean.
- `styles.mjs path broadside` -> .claude/skills/hyperframes-creative/frame-presets/broadside/FRAME.md. OK.
- Contradiction: hyperframes/SKILL.md section 4 orders `npx hyperframes@0.8.181 skills update <workflow>` before reading a workflow; motion-studio/SKILL.md section 0 says never run `skills update`. Followed Motion Studio (not run).
- Contradiction: hyperframes/SKILL.md "Keep the project's CLI current" (`upgrade --project .`) vs Motion Studio "never upgrade". Not run.

## 00:42 STYLE SWITCH: broadside -> cobalt-grid (decision of the real user, passed on by the coordinator; not simulated)
- State at the switch: skills read, nothing scaffolded, no brief, no scene. Cost: re-reading one FRAME.md, and throwing away a paper plan for orange/dark registers. Timings and motion ideas (caret-block as protagonist, gate per sentence, card sorter, filling report, loop) kept.
- Skill guidance for a switch before the build: only `styles.mjs path <name>` (step 1). SKILL.md says nothing about changing the look after picking it (section 6 covers saving a changed look only). hyperframes brief-contract "Revision is not confirmation" applies: summary shown again with the new look.
- cobalt-grid FRAME.md vs request: DM Mono has no Vietnamese; 13px chrome and 0.83cqw body are far below the 32px floor; uppercase labels not used. handoff.md only warns "accented text: HyperFrames swaps fonts that can't set it, check first stills".

## 00:42 Setup
- usage --json -> status unknown (unsupported_auth). Usage reported as unknown.
- prefs.mjs / recipe.mjs -> {} / [] (no memory).
- Route: hyperframes table, first match = row 9 /faceless-explainer (explain notes, invented visuals). Request is "formed"; no pitch round. "làm luôn" = autonomous signal: flow automation, storyboard no.
- `init videos/harness-intro --example=blank --skill=faceless-explainer` -> ok in 2 s. The printed "next steps" are English and suggest `skills update`.
- `auth status` -> not signed in, exit code 1.
  - QUESTION (sign in or offline?) -> SIMULATED answer: "tiếp tục, không đăng nhập".

(Entries below were written at 01:01 from command output and file times, not live. "~" marks a time that is approximate.)

## ~00:43 to ~00:51 Brief, design, build
- QUESTION (brief summary: OK to build?) -> SIMULATED answer: "đồng ý". Storyboard review skipped, as the request says.
- `build-frame.mjs --preset cobalt-grid` -> passed, frame.md identical to the preset.
- Fonts: the preset names Newsreader, Hanken Grotesk and DM Mono, but ships none. Downloaded 5 woff2 files from fonts.gstatic.com into assets/fonts. fontTools is not installed, so there was no glyph-table check; Vietnamese coverage rests on the declared unicode ranges plus viewing rendered frames.
- faceless-explainer wants one sub-agent per frame. Not allowed here, so the 7 scenes were built serially from one generator (logs/build).
- `assemble-index.mjs` -> 7 frames, 85 s. It writes no variables and no lang="vi", and loads GSAP from a CDN. Running it again wipes variables added by hand; finish.mjs (mine) puts them back each time.
- Transitions: the injector offers 5 stock ones and the frame-worker contract bans exits, so the match cuts are written inside the scenes with `transition_in: cut`.
- Lint 1: 17 errors, 7 warnings (tweens on left/top; hidden state set at t=0). determinism-rules.md does not warn that left/top tweens are errors. Fixed with x/y transforms and gsap.set. Lint 2: 0/0.
- `music.mjs --mood vibes` -> 85.0 s, 7 sections, -16.2 LUFS.
- Stills a to d, faults fixed: scene 1 line touching the window edge; title-bar line through page row 1; scene 2 heading past the margin, trail over label 1, crowded labels; scene 3 closing line cut, grille over the file name; scene 4 card over the question; scene 6 text near the panel edge.
- Check 1 (~00:51, no music placed yet): exit 0. 2 layout warnings, 29 infos, 1 contrast warning.

## ~00:51 to 00:55 Music, look rounds, checks
- Music placed: one clip, 0 to 85 s, volume 1 as the skill says (already levelled), volume lane fading to 0 over the last 1.5 s.
- Fixes: scene 1 lengthened 0.3 s and scene 7 shortened 0.3 s; several texts brought in earlier for reading time; step labels 32 -> 35 px; label 6 on two lines; scene 3 text enlarged and markers aligned.
- 00:53 sync-text --variables, then plain: 70 places match.
- Check 2: exit 1, "Check failed". Contrast 1:1 on README.md in gates 1 and 2 while the shutter covers it. The same kind of finding was only a warning in check 1. Fixed by hiding gate contents while a gate is closed. Marked intentional overflow (scene 4 wipe, scene 7 strips, gate contents, shutters) with data-layout-allow-overflow, which silences those findings.
- Check 3: exit 0, contrast 19/19, 1 info (scene 7 footer waiting below the frame).
- Variables test: draft render with other ink colour and two other strings -> both reach the scenes (logs/v.png, logs/test-vars.mp4). Only 3 of the variables were tried.
- `preview --background` started on port 3002. The Studio page was NOT opened or looked at.

## 00:55 to 01:01 Render, coordinator's faults, second render
- QUESTION (render now?) -> SIMULATED answer: "đồng ý".
- Render 1 (delivery): exit 0, 2 min 2.6 s, 8,125,626 bytes. Replaced by render 2.
- Coordinator listed 5 faults from the 00:49 stills. All five had been fixed after those stills; confirmed on frames of render 1. The same look found one more of that kind: the cell crossed the step labels when hopping (14.0 s). It now moves along the step top and then up, on both passes and on the way back.
- Check 4: exit 0, 0 errors, 0 warnings, 1 info, contrast 19/19. sync-text: 70 match.
- 00:59:18 to 01:01:19 Render 2 (delivery): exit 0, 1 min 56.8 s. ffprobe: h264 1920x1080 30 fps, 2550 frames, 85.000 s; aac stereo 85.000 s; 8,116,856 bytes. Full decode without errors. -16.3 LUFS; last 0.5 s mean -45.3 dB (fade works).
- Last sheets, from the MP4: logs/final/contact-sheet-final.jpg (every 2 s), logs/final/full-final.jpg (10 larger frames).
- Preview server (the one started here) stopped; `preview --list` shows none.

## Windows notes
- Snapshot prints "Fontconfig error ... SHGetFolderPathA failed" lines; no visible effect.
- music.mjs prints Node warning DEP0190; no visible effect.
- assemble-index.mjs calls ffprobe/ffmpeg from PATH, not from the configured paths (read in the code, not triggered).

## Not done
- No listening test: the music was checked only by measurement.
- No playback at normal speed: motion was judged from stills.
- Reading time was judged from the plan and stills, not measured per text by a script.
- Studio preview not viewed; no glyph-table check; animation-map.mjs not run; no sign-in, no publish, no commit.
- STORYBOARD.md still says `music: none`, while BRIEF.md and the film have music.

## Total: 00:39 to 01:02 (log written 01:01:53), about 23 min
