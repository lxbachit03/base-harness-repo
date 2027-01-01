# Motion Studio 0.4.1 + HyperFrames 0.8.181 (heygen-com/hyperframes): product and architecture

Read 2026-12-26. Sources: the Motion Studio zip [MS zip] (sha256 `2c697e8a…647ee`, matched on the local copy), its [article], HyperFrames at tag v0.8.181 = commit `ae02e5ac` (2026-10-20), and v0.10.72 = `892602e4` (2026-12-25). Nothing was installed or run. "(MS: file)" means a file inside [MS zip], dated by its version 0.4.1 (article data: checked 2026-10-25). Unless noted, a HyperFrames link is a file at `ae02e5ac` (2026-10-20).

[MS zip]: https://nhatanh.ai/video-minh-hoa/downloads/motion-studio-0.4.1.zip
[article]: https://nhatanh.ai/video-minh-hoa/
[README]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/README.md
[core]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/hyperframes-core/SKILL.md
[types]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/parsers/src/types.ts#L217
[preview doc]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/hyperframes-cli/references/preview-render.md
[check doc]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/hyperframes-cli/references/lint-validate-inspect.md
[doctor doc]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/hyperframes-cli/references/doctor-browser.md
[preview.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/commands/preview.ts
[render.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/commands/render.ts
[publish.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/commands/publish.ts
[skills.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/commands/skills.ts
[agentDirs]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/utils/agentDirs.generated.ts
[skillsManifest]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/utils/skillsManifest.ts
[browser manager]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/browser/manager.ts
[config.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/telemetry/config.ts
[auto-update]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/utils/autoUpdate.ts
[globalAssets]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/studio-server/src/routes/globalAssets.ts
[media SKILL]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/SKILL.md
[media ops]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/references/operations.md
[requirements]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/audio/references/requirements.md
[tts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/audio/references/tts.md
[bgm]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/audio/references/bgm.md
[transcribe]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/audio/references/transcribe.md
[parakeet]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/whisper/parakeet.ts#L34
[bg removal]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/audio/references/remove-background.md
[Gemini TTS]: https://aistudio.google.com/docs/speech-generation
[HeyGen speech]: https://developers.heygen.com/docs/voices/speech
[hf SKILL]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/hyperframes/SKILL.md
[usage.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/commands/usage.ts
[harnessUsage]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/utils/harnessUsage.ts
[client.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/telemetry/client.ts
[transport]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/telemetry/transport.ts
[policy]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/telemetry/policy.ts
[events.ts]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/telemetry/events.ts
[media telemetry]: https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills/media-use/scripts/lib/telemetry.mjs
[compare]: https://github.com/heygen-com/hyperframes/compare/v0.8.181...v0.10.72
[npm]: https://registry.npmjs.org/hyperframes
[repo API]: https://api.github.com/repos/heygen-com/hyperframes
[advisories]: https://api.github.com/repos/heygen-com/hyperframes/security-advisories
[new README]: https://github.com/heygen-com/hyperframes/blob/892602e4f8257c95a00a553315ca3e09bec647e4/README.md
[new skills]: https://github.com/heygen-com/hyperframes/tree/892602e4f8257c95a00a553315ca3e09bec647e4/skills
[new hf SKILL]: https://github.com/heygen-com/hyperframes/blob/892602e4f8257c95a00a553315ca3e09bec647e4/skills/hyperframes/SKILL.md
[new usage.ts]: https://github.com/heygen-com/hyperframes/blob/892602e4f8257c95a00a553315ca3e09bec647e4/packages/cli/src/commands/usage.ts
[new policy]: https://github.com/heygen-com/hyperframes/blob/892602e4f8257c95a00a553315ca3e09bec647e4/packages/cli/src/telemetry/policy.ts
[r0.9.0]: https://github.com/heygen-com/hyperframes/releases/tag/v0.9.0
[r0.9.30]: https://github.com/heygen-com/hyperframes/releases/tag/v0.9.30
[r0.9.50]: https://github.com/heygen-com/hyperframes/releases/tag/v0.9.50
[r0.9.85]: https://github.com/heygen-com/hyperframes/releases/tag/v0.9.85
[r0.10.0]: https://github.com/heygen-com/hyperframes/releases/tag/v0.10.0
[r0.10.64]: https://github.com/heygen-com/hyperframes/releases/tag/v0.10.64
[r0.10.69]: https://github.com/heygen-com/hyperframes/releases/tag/v0.10.69

## 1. What the two do, and how a video is defined, previewed and rendered

### Takeaway
HyperFrames is the engine: a video is an HTML page, sought frame by frame in headless Chrome and encoded by FFmpeg. Motion Studio is a thin Vietnamese-language front end: install, style choice, a fixed hand-off prompt, a local music synthesizer, CSV batch and a fix for one Studio text-editing defect. HyperFrames' skills do the interview, brief, build, checks, preview and render.

### Cited Findings
- **Split of work**: Motion Studio runs style, describe, brief, build, review/export, then `/clear`. It says not to redo HyperFrames' interview, storyboard, build, checks, Studio or render. — [MS zip] (SKILL.md)
- **Motion Studio's own code**: `setup.mjs`, `styles.mjs` (gallery, save looks, stills from a reference video), `music.mjs`, `batch.mjs`, `sync-text.mjs`, `session-env.sh`. Runtime npm deps: `ffmpeg-static` 5.3.0 and `@ffprobe-installer/ffprobe` 2.1.2. — [MS zip] (package.json, scripts/)
- **Looks**: the gallery shows HyperFrames' 13 frame presets (at 2026-10-20) plus saved `FRAME.md` files. — [MS zip] (scripts/styles.mjs); [article]; [README]
- **Composition**: an HTML root with `data-composition-id`, `data-width`, `data-height`. Timed elements use `data-start`, `data-duration`, `data-track-index`. The page registers a paused timeline in `window.__timelines[id]`. Sub-compositions live in `compositions/`. — [core], [README]
- **Animation runtimes**: GSAP by default; also Lottie, Three.js, Anime.js, CSS keyframes, WAAPI, TypeGPU. All must be seekable. — [README]
- **Variables**: declared in `data-composition-variables`. Types: string, number, color, boolean, enum, font, image. Read with `getVariables()`, `data-var-text` or `var(--id)`. Overridden with `--variables`, `--variables-file` or `--batch`. — [types], [render.ts]
- **Preview and Studio**: `preview` starts a local server (default port 3002, host 127.0.0.1) with hot reload and the Studio timeline editor. In agent shells it stays running until `preview --stop`. `preview --context` gives the agent the user's Studio selection. — [preview.ts], [preview doc]
- **Lint and check**: `lint` is static. `check` runs lint, then runtime errors, layout, motion (`*.motion.json`) and WCAG contrast in one browser session. `validate`, `inspect` and `layout` are deprecated aliases. — [check doc]
- **Render**: Chrome seeks each frame, FFmpeg encodes. A pinned Chrome build is used; `doctor` checks Node ≥22, FFmpeg, FFprobe, Chrome, Docker. `render --docker` is optional. — [README], [doctor doc]
- **Studio defect (self-reported by Motion Studio)**: at 0.8.181, text retyped on the canvas is saved to the scene file only, so the render, which reads the variable, loses it. `sync-text.mjs` repairs this before each render. Studio also marks used variables "unused". — [MS zip] (SKILL.md, scripts/sync-text.mjs)
- **License and size**: Apache 2.0. 113,748 stars, 10,764 forks, 350 open issues and PRs (read 2026-12-26). — [README], [repo API]

### Inferences
- Inference: most of the product's behaviour and risk comes from HyperFrames. Motion Studio's value is the Vietnamese process, the Windows/Mac install and the version pin.
- Inference: Motion Studio's zip has no license file, so reuse terms for its code are not stated (the zip listing shows none).

### Gaps
- Render time, output quality and the Studio defect were not tested. The trial must do that.
- The article is a JavaScript app. Only its shell and bundled data strings were read, not the rendered page.

## 2. What is installed, and what is written where

### Takeaway
A default install is user-wide: it adds 21 HyperFrames skills beside the user's other skills, edits `~/.claude/settings.json` (env plus a SessionStart hook), and redefines `npx` for Claude Code's shell commands in every project. HyperFrames adds caches and state under the home folder. There is no uninstall script.

### Cited Findings
- **Skill folder**: `~/.claude/skills/motion-studio/` (or under `$CLAUDE_CONFIG_DIR`). Inside it: `node_modules/`, `styles/`, and `.tools/node` (a private Node 22 from nodejs.org, SHA-256 checked, only if Node ≥22 is missing). A project install uses `<folder>/.claude/`, plus `styles/` and `videos/`. — [MS zip] (INSTALL.md, scripts/install.sh, lib.mjs)
- **HyperFrames skills**: `npx -y skills@1.7.2 add …/tree/v0.8.181 --skill '*' --agent claude-code --copy` into a scratch folder. Each result folder then **replaces** any same-named folder in the target skills directory (`rmSync` then copy). `npx hyperframes` text in the skills is rewritten to `hyperframes@0.8.181`. — [MS zip] (scripts/setup.mjs)
- **Settings**: `env` gets `HYPERFRAMES_SKIP_SKILLS=1`, `HYPERFRAMES_NO_UPDATE_CHECK=1`, `HYPERFRAMES_FFMPEG_PATH`, `HYPERFRAMES_FFPROBE_PATH`. `hooks.SessionStart` gets `bash "<skill>/scripts/session-env.sh"`. A one-time backup `settings.json.before-motion-studio` is kept for user installs. — [MS zip] (scripts/setup.mjs)
- **Hook effect**: it appends to `$CLAUDE_ENV_FILE` a `PATH` export (private Node) and a shell function `npx` that pins `hyperframes`. All other `npx` calls pass through. — [MS zip] (scripts/session-env.sh)
- **Other writes by the skill**: `videos/<name>/` projects, `renders/batch/`, `.motion-studio/text-sync.json` and backups, `gallery.html` and `_refs/` in the style library. — [MS zip] (scripts/)
- **`~/.hyperframes`**: `config.json` (telemetry, anonymous id), `install-state.json`, registry cache, catalog and search models, running-process markers, `auto-update.log`. — [config.ts], [auto-update]
- **`~/.cache/hyperframes`**: Chrome, fonts, Kokoro TTS, Whisper, background-removal models, optional packages, Studio project history. — [browser manager], [requirements]
- **Elsewhere**: `~/.heygen/credentials` (only after `auth login`), `~/.media` (cross-project media cache shown in Studio), `~/.cache/huggingface` (MusicGen). — [requirements], [globalAssets]
- **`~/.agents`**: HyperFrames' own `skills update` installs globally to `~/.claude/skills` and `~/.agents/skills`, then mirrors to other installed agents. Its lock file is `~/.agents/.skill-lock.json`. `HYPERFRAMES_SKIP_SKILLS=1` makes it leave skills unchanged, and Motion Studio sets it. — [skills.ts], [skillsManifest], [MS zip]
- **Auto-update**: the CLI can install newer same-major versions in the background. It is skipped for `npx` runs and when `HYPERFRAMES_NO_UPDATE_CHECK` is set. — [auto-update]
- **Disk**: about 700 MB (self-reported, checked 2026-10-21). — [article], [MS zip] (README.md)

### Inferences
- Inference: a user's own skill named `figma`, `slideshow`, `media-use` or similar would be overwritten without warning.
- Inference: the hook and env apply to every project and session of that user, not only video work.
- Inference: `skills@1.7.2` and the two FFmpeg packages are version-pinned, but their transitive downloads and the Node "latest-v22.x" build are not fixed to one hash by Motion Studio. The zip has no lockfile.

### Gaps
- The exact tree written was not observed (no install). Whether `skills@1.7.2` also writes its own lock or telemetry under the home folder was not checked.
- Whether the `npx` function reaches the PowerShell tool on Windows was not determined. The hook writes Bash syntax.

## 3. Shipped skills, inputs and outputs, service and hardware needs, agent hosts

### Takeaway
HyperFrames 0.8.181 publishes 21 skills. Local rendering needs no account or GPU. HeyGen's music and voices need a sign-in, and the local TTS has no Vietnamese voice. Motion Studio supports Claude Code only, while HyperFrames supports many hosts.

### Cited Findings
The 21 skills at 2026-10-20 — [README], [skills folder](https://github.com/heygen-com/hyperframes/tree/ae02e5aceff4742e5d72c20f0859eb3e6b449035/skills):

| Skill | One line |
| --- | --- |
| hyperframes | Entry router and intent interview |
| hyperframes-core | Composition contract: HTML, `data-*`, variables, determinism |
| hyperframes-animation | Motion rules, blueprints, transitions, runtime adapters |
| hyperframes-keyframes | Seek-safe keyframes, camera moves, punch-ins |
| hyperframes-creative | Design spec, palette, type, narration, beats |
| hyperframes-audio | Mixing: fades, ducking, voiceover carve, effects |
| hyperframes-cli | CLI loop: init, check, preview, render, publish, cloud |
| hyperframes-registry | Search and install blocks and components |
| hyperframes-studio | Working with a person in Studio |
| media-use | Resolve or generate media, TTS, transcribe, cutout |
| product-launch-video | Product or website URL to promo |
| faceless-explainer | Text or topic to explainer |
| pr-to-video | GitHub PR to change explainer |
| embedded-captions | Captions on talking-head footage |
| talking-head-recut | Graphic overlays on interview footage |
| motion-graphics | Short unnarrated motion piece |
| music-to-video | Music track to beat-synced video |
| slideshow | Interactive deck, not an MP4 |
| general-video | Fallback for anything else |
| remotion-to-hyperframes | Port Remotion source |
| figma | Import Figma assets and frames |

- **Inputs**: website URL, GitHub PR, Figma, text or brief, existing footage, music. — [hf SKILL]. Motion Studio adds screenshots, a reference video, and a CSV. — [MS zip]
- **Formats**: mp4 (default), webm, mov, gif, png-sequence, hls. MOV is ProRes 4444 with alpha; WebM also keeps transparency. fps 1 to 240, default from the composition else 30. Quality draft, looks (default, CRF 16), delivery, or standard/high. — [render.ts]
- **Resolutions**: presets 1920x1080, 1080x1920, 3840x2160, 2160x3840, 1080x1080, 2160x2160. A preset must keep the aspect ratio at an integer scale. — [render.ts]
- **Aspects in Motion Studio**: 16:9, 9:16, 1:1, 4:5 (1080x1350, set in the composition; no 4:5 preset). — [MS zip] (references/handoff.md), [render.ts]
- **Batch CSV**: Motion Studio turns CSV (comma or semicolon) into `rows.json`; columns match variable id or label; `name` names files. HyperFrames renders with `--batch`. — [MS zip] (scripts/batch.mjs), [render.ts]
- **HeyGen account**: needed for HeyGen TTS, voice cloning, BGM catalog, avatar video and cloud render. OAuth gives a free TTS allowance of 10 min/month (self-reported); an API key bills credits. — [requirements], [media SKILL]
- **Music**: HeyGen catalog when signed in; else Google Lyria (`GEMINI_API_KEY`/`GOOGLE_API_KEY`) then local MusicGen (Python, about 300 MB). Motion Studio's `music.mjs` synthesizes a bed locally with no account. SFX: Openverse (network), then a bundled library. — [bgm], [MS zip], [media SKILL]
- **TTS providers**: HeyGen, then ElevenLabs (`ELEVENLABS_API_KEY`), then local Kokoro-82M (about 311 MB; Python `kokoro-onnx`; `espeak-ng` for non-English). Gemini is an explicit choice. — [tts], [requirements]
- **Kokoro languages**: American and British English, Spanish, French, Hindi, Italian, Japanese, Brazilian Portuguese, Mandarin. **No Vietnamese.** — [tts]
- **Vietnamese cloud TTS**: Gemini's table lists Vietnamese for the 3.8 Flash TTS models (page undated, read 2026-12-26). HeyGen's "HeyGen Voice" model page lists `vi` (undated, read 2026-12-26); it does not name the Starfish voices HyperFrames uses. — [Gemini TTS], [HeyGen speech]
- **Transcription**: local whisper.cpp (model 75 MB to 3.1 GB; Homebrew or a source build if absent). The CLI default `small.en` **translates non-English audio into English**; Vietnamese needs `--model small --language vi`. Parakeet's language list has no `vi`. — [transcribe], [requirements], [parakeet]
- **Background removal**: local `u2net_human_seg` (about 168 MB, about 1.5 GB RAM). CPU works; CoreML or CUDA optional. — [bg removal], [requirements]
- **Avatar**: `resolve --type video` uses the `heygen` CLI (network, account). Fallback is local LTX 2.3 on MLX (Apple hardware). — [media ops]
- **GPU**: not required. Browser GPU is auto with software fallback; `--gpu` encoding is opt-in. — [render.ts]
- **Publish**: `publish` uploads the whole project to a hosted URL, private by default, public with `--public`. — [publish.ts]
- **Hosts**: the README names Claude Code, Codex, Cursor, Gemini CLI, Copilot, OpenCode (standalone skills) and IBM Bob; the skills guide covers Antigravity. The CLI knows `~/.gemini/antigravity/skills` and `opencode/skills` folders. — [README], [agentDirs]
- **Motion Studio host**: Claude Code with a paid plan only (`--agent claude-code`, Claude settings and hooks). — [MS zip] (README.md, setup.mjs)

### Inferences
- Inference: a Vietnamese voiceover needs a cloud service (Gemini or HeyGen) or the user's own recording.
- Inference: Motion Studio's local music bed removes the need for a HeyGen account in the basic flow.

### Gaps
- Vietnamese support of HeyGen Starfish voices and quality of any Vietnamese voice are not verified.
- HeyGen's current free allowance could differ; the speech page states 3 free generations per direct API workspace, a different offer from the repo's 10 min/month.
- Running these skills on Codex, OpenCode or Gemini was not tested.

## 4. What `usage` reads, what telemetry sends, how to turn it off

### Takeaway
At 0.8.181 the skills tell the agent to run `hyperframes usage`, which reads the coding tool's OAuth token and calls the vendor's usage API, with no consent step. Telemetry is on by default, goes to PostHog US, and is linked to the HeyGen email when signed in. Motion Studio mentions telemetry but not the credential read.

### Cited Findings
- **Trigger**: the router skill says to run `npx hyperframes usage --json` at the start of creation and again at milestones. — [hf SKILL]. Motion Studio says only "HyperFrames checks remaining usage itself". — [MS zip] (SKILL.md)
- **Claude Code**: reads the macOS Keychain item `Claude Code-credentials` (via `/usr/bin/security`), then `$CLAUDE_CONFIG_DIR` or `~/.claude/.credentials.json`. Sends the bearer token to `https://api.anthropic.com/api/oauth/usage`. It stops if `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN`, `ANTHROPIC_BASE_URL` or custom OAuth variables are set. — [harnessUsage]
- **Codex**: `$CODEX_HOME` or `~/.codex/auth.json`, to `https://chatgpt.com/backend-api/wham/usage`. — [harnessUsage]
- **Grok**: `$GROK_AUTH_PATH` or `~/.grok/auth.json`, to `https://cli-chat-proxy.grok.com/v1/billing?format=credits` and `/v1/settings`. — [harnessUsage]
- **Guards**: 5 s timeout, redirects refused, no token in output. No consent prompt. — [harnessUsage], [usage.ts]
- **Other login read**: media-use's Codex image generation checks that `~/.codex/auth.json` exists, then runs `codex exec`. — [codex provider](https://github.com/heygen-com/hyperframes/blob/ae02e5aceff4742e5d72c20f0859eb3e6b449035/packages/cli/src/media-use/lib/codex-provider.mjs)
- **Telemetry destination**: `https://us.i.posthog.com/batch/`, with `$ip: null`. — [transport]
- **Sent with each event**: random install id, CLI version, OS and release, arch, Node version, CPU model/count/speed, memory, Docker/CI/WSL/TTY flags, sandbox and agent runtime, agent hints, terminal program. — [client.ts]
- **Events**: command name, render results with catalog item names, errors with redacted message and stack, skill beacons (`events --skill`), typed feedback comments with a doctor summary. — [events.ts]
- **Identity**: the first-run notice says a HeyGen sign-in links the account email or username. media-use and Studio send their own events. — [client.ts], [media telemetry]
- **Stated exclusion (self-reported)**: file paths and composition content are never collected. — [client.ts]
- **Off switch**: `npx hyperframes telemetry disable`, or `HYPERFRAMES_NO_TELEMETRY` / `DO_NOT_TRACK` (`1,true,yes,on` in the CLI; media-use scripts accept only `1`). — [policy], [media telemetry]
- **Motion Studio default**: telemetry stays on; setup prints the disable command. — [MS zip] (scripts/setup.mjs)

### Inferences
- Inference: this is a third-party tool reading the Claude subscription token. An adopter should deny it (a permission rule or an edited skill line) or move to 0.10.64 or later.
- Inference: `usage` itself sends no telemetry (its description says so), but the token goes to the vendor that issued it, not to HeyGen, as far as this source shows.

### Gaps
- Network traffic was not observed. Claims come from source only.
- Whether `telemetry disable` also stops Studio's browser-side events at 0.8.181 was not verified.

## 5. What changed from 0.8.181 to 0.10.72

### Takeaway
The pin is 9 weeks and 3,975 commits old. The newer release has a smaller, different skill set, asks before reading tool sign-ins, makes telemetry opt-in in some regions, and needs a newer Node. Moving up would break Motion Studio's process and some of its scripts' assumptions.

### Cited Findings
- **Distance**: 0.8.181 published 2026-10-20, 0.10.72 on 2026-12-25; 225 npm versions (incl. prereleases) in between; 3,975 commits. — [npm], [compare]
- **Skills**: 9 skill folders plus `community/`: figma, hyperframes-cli, hyperframes-registry, hyperframes, media-use, remotion-to-hyperframes, reverse-any-video, slideshow, style-sampling. The README counts 10 published. — [new skills], [new README]
- **Process**: for films over about 15 s the router now asks for three storylines, then `SPEC.md`, then `REVIEW.md`; it adds `memory` and pushes a desktop app. — [new hf SKILL]
- **Usage**: run only when the person asks. 0.10.64 (2026-12-23) asks once per tool before reading its sign-in; agents read nothing without a stored yes. — [new hf SKILL], [new usage.ts], [r0.10.64]
- **Telemetry**: 0.10.64 turns it off until enabled in the EU, EEA, UK and Switzerland (by time zone), sends nothing in CI or on the first run, and drops email from signed-in events. 0.10.69 (2026-12-24) treats UTC like Europe. — [r0.10.64], [r0.10.69], [new policy]
- **Skill usage notes**: 0.9.85 (2026-11-23) makes skills ask before usage notes and destroy, and keeps media downloads on public hosts. — [r0.9.85]
- **Security hardening absent from the pin**: 0.9.30 (2026-11-10) preview server refuses writes from other sites and unserved host names; 0.9.50 (2026-11-15) renders read only their own media and files. — [r0.9.30], [r0.9.50]
- **Advisories**: the repository lists no published GitHub security advisory (read 2026-12-26). — [advisories]
- **Breaking**: 0.9.0 (2026-11-02) removes the Plan v1 distributed transport; 0.10.0 (2026-11-30) requires Node 22.19. — [r0.9.0], [r0.10.0]
- **Product**: now pitched as an AI video editor with a hosted Studio, a desktop app and chat connectors; Pro is $25 a month (self-reported, 2026-12-25). — [new README]
- **Motion Studio's reason for pinning**: newer versions use 3 storylines and a SPEC instead of the brief. — [MS zip] (SKILL.md)

### Inferences
- Inference: the pinned preview server accepts cross-site writes that 0.9.30 later refused. While it runs, a visited web page might reach it. Not tested.
- Inference: Vietnam is outside the listed consent regions, but a computer set to UTC would be opt-in on 0.10.69+. This does not apply to the pinned version.
- Inference: `styles.mjs` expects presets in `hyperframes-creative/frame-presets` (or `hyperframes/assets/frame-presets`), and `batch.mjs`, `music.mjs`, `sync-text.mjs` depend on 0.8.181 CLI output and Studio behaviour. An upgrade needs retesting.

### Gaps
- Release notes were scanned by keyword and section, not read in full (216 stable releases).
- Whether 0.10.72 fixes the canvas-text defect was not checked.
