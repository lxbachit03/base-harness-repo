# Motion Studio 0.4.1 (on HyperFrames 0.8.181): alternatives and fit

Read 2026-12-26; nothing was installed or run. Main sources: the local Motion Studio 0.4.1 package ([MS] = `scratchpad/ms/x/motion-studio`: `SKILL.md`, `README.md`, `package.json`), its [article][art], [HyperFrames][hf] at `d006455` (2026-12-25), [Remotion skills][rsk] at `2d81424` (2026-12-21), [visual-explainer][ve] at `916b212` (2026-11-25), GitHub and npm APIs, vendor docs. "Self-reported" means a claim by the vendor of the tool.

[art]: https://nhatanh.ai/video-minh-hoa/
[hf]: https://github.com/heygen-com/hyperframes
[rsk]: https://github.com/remotion-dev/skills
[ve]: https://github.com/nicobailon/visual-explainer

## 1. Remotion and `remotion-dev/skills`

### Takeaway
Remotion is the most established code-to-video tool and has official agent skills. The agent writes React/TypeScript. It is free only for individuals, non-profits and for-profit companies of up to 3 employees; larger companies pay.

### Cited Findings
- **License**: free for individuals, for-profit organizations with up to 3 employees, non-profits, and pre-commercial evaluation (read 2026-12-26). The license file says it will change in 5.0. — [LICENSE.md](https://raw.githubusercontent.com/remotion-dev/remotion/HEAD/LICENSE.md)
- **Company price** (2026-12-26): Creators $25 per seat per month; Automators $0.01 per render with a $100 monthly minimum; Enterprise from $500 per month. — [pricing](https://www.remotion.dev/docs/license/pricing.md)
- **Authoring**: a React component driven by the frame number; validated, typed inputs; mature Lambda rendering (self-reported by the competitor HeyGen, in Remotion's favour, 2026-12-26). — [HeyGen docs page](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/hyperframes-vs-remotion.mdx)
- **Windows and render**: local render; Node 16+ (2026-12-26). Only x64 is supported on Windows, per the 4.0 migration notes (search excerpt). — [docs](https://www.remotion.dev/docs), [4.0 migration](https://www.remotion.dev/docs/4-0-migration)
- **Captions**: local Whisper transcription (`@remotion/whisper-webgpu`), SRT import and caption display are in the skills (2026-12-21). On Windows, `install-whisper-cpp` has no binaries newer than 1.6.0 (search excerpt, 2026-12-26). — [skills][rsk], [install-whisper-cpp](https://www.remotion.dev/docs/install-whisper-cpp/install-whisper-cpp)
- **Fonts**: `@remotion/google-fonts` takes a `subsets` array and blocks the render until the font loads (2026-12-26). The page does not list a Vietnamese subset; check `getInfo()` per font. — [loadFont](https://www.remotion.dev/docs/google-fonts/load-font)
- **Agent hosts**: the skills name Claude Code, Codex, OpenCode and others (2026-12-21). The `skills` CLI has install paths for Claude Code, Codex, OpenCode and Antigravity (2026-12-26). — [skills README][rsk], [agents table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)
- **Maturity** (2026-12-26): 81,488 stars, created 2020-06-23, v4.0.551 on 2026-12-21; 4,657,238 npm downloads in 2026-12-18..24. Skills repo: 10,234 stars, created 2026-01-19, no license declared. — [repo API](https://api.github.com/repos/remotion-dev/remotion), [npm](https://api.npmjs.org/downloads/point/last-week/remotion), [skills API](https://api.github.com/repos/remotion-dev/skills)

### Inferences
- (inference) The buyer is a repository, not a known company. Whether Remotion is free depends on the headcount of whoever uses it, so adopting it into a shared Harness adds a license check.
- (inference) Better than the target: maturity, early type errors, Studio for React, hosts beyond Claude Code. It fits a user who already writes React and qualifies for the free license.

### Gaps
- No official statement about Vietnamese text was found. Voice-over (TTS) setup in the skills was not read in detail.

## 2. Claude Motion

### Takeaway
Claude Motion is hosted code animation inside Claude. It launched in beta on 2026-10-08 and became generally available on 2026-12-17, on Team and Enterprise only. It is not a skill and it is not a route for Codex, OpenCode or Antigravity.

### Cited Findings
- **Status**: beta 2026-10-08; out of beta 2026-12-17 for Team and Enterprise. Enterprise gets it on by default on 2027-01-06 if no setting was chosen. The brief's "beta" is out of date. — [launch](https://claude.com/changelog/claude-dashboards-and-motion-beta), [GA](https://claude.com/changelog/claude-motion-is-now-generally-available)
- **Method**: Claude writes code that animates text, charts, shapes and images; no video generation model; it cannot make realistic footage or people (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)
- **Who**: on by default for Team; not by default for HIPAA-ready, zero-data-retention or customer-key organizations. Pro, Max and Free are not listed (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)
- **Limits**: counts toward plan usage; added video is at most 60 s per video, 12 videos and 5 minutes per animation; screen/camera recordings up to 5 minutes (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)
- **Export**: MP4 or GIF, whole or one scene; MOV for clear backgrounds (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)
- **Voice and captions**: AI voice-over, own voice recording, SRT/VTT import. AI narration is left out of exports in the EU/EEA; "Send to" drops it. Music and effects are synthesized from code; audio files cannot be uploaded (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)
- **Editing**: chat plus a direct editor with a timeline (2026-12-26). It can send to Adobe, Descript, HeyGen and others (2026-10-08 article, updated later). — [help article](https://support.claude.com/en/articles/17454997), [announcement](https://claude.com/resources/articles/dashboards-and-motion)
- **Not documented**: resolution, frame rate, fonts, narration languages (2026-12-26). — [help article](https://support.claude.com/en/articles/17454997)

### Inferences
- (inference) Better than the target: no install, recording and captions built in, sharing links, a person can edit without a repository.
- (inference) Weaker for this buyer: output lives in Claude, not in repository files with local checks; no control over the renderer; plan-gated. It fits a user who already has Team or Enterprise and wants a one-off video.

### Gaps
- Vietnamese narration and glyph quality: not documented, not tested.

## 3. HyperFrames 0.10.x used directly instead of through Motion Studio

### Takeaway
Direct HyperFrames gives the current engine, plugins and skills for several hosts. It loses Motion Studio's Vietnamese front door (style gallery, pinned setup, no-account music, spreadsheet batch). Its workflow differs from the one Motion Studio is built on.

### Cited Findings
- **Pin**: Motion Studio 0.4.1 pins 0.8.181 and forbids upgrade, because newer HyperFrames uses "3 storylines and a SPEC instead of the brief" (package read 2026-12-26). It talks Vietnamese and describes itself for Claude Code only. — [MS] `package.json`, `SKILL.md`; [article][art]
- **Current release**: v0.10.72 on 2026-12-25; Apache-2.0; 113,748 stars; repository created 2026-03-10; 350 open issues and PRs (2026-12-26); 1,878,939 npm downloads in 2026-12-18..24. — [release](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.72), [repo API](https://api.github.com/repos/heygen-com/hyperframes), [npm](https://api.npmjs.org/downloads/point/last-week/hyperframes)
- **New flow**: a film over about 15 s that tells something gets three storylines, then `SPEC.md` (2026-12-25). — [skill](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md)
- **Hosts**: plugins for Claude Code, Codex, Copilot CLI, Cursor, Gemini CLI; standalone skills for OpenCode; Antigravity through `.agents/skills`. Needs Node 22.19+ and FFmpeg (2026-12-25). — [plugins](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/plugins.mdx), [skills](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx)
- **Skill behaviour to weigh**: standalone installs run the newest published CLI unless a version is passed. The skill tells the agent to announce and send a "usage note" linked to the account unless the user refuses (2026-12-25). This is text in the target, reported, not followed. — [skills](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/skills.mdx), [skill](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/SKILL.md)
- **Fonts**: the bundle holds Latin only for 17 families; other scripts and weights are fetched from Google Fonts and cached. Other families need a local `@font-face` (2026-12-25). Tests cover a separate `vietnamese` subset. — [format.md](https://github.com/heygen-com/hyperframes/blob/main/skills/hyperframes/references/format.md), [subset test](https://github.com/heygen-com/hyperframes/blob/main/packages/core/src/fonts/deterministicFonts-googleSubsets.test.ts)
- **Font fixes already in the pin**: "Retain non-Latin subsets" (#3652) and case-aware subsetting (#3577) sit below 0.8.181 in the changelog. — [changelog](https://github.com/heygen-com/hyperframes/blob/main/docs/changelog.mdx)
- **Voice**: HeyGen, then ElevenLabs, then local Kokoro. Kokoro's language list has no Vietnamese. The free CLI `tts` uses Kokoro only (2026-12-25). — [tts.md](https://github.com/heygen-com/hyperframes/blob/main/skills/media-use/audio/references/tts.md)
- **Vietnamese voice options**: HeyGen TTS supports `vi`, paid after 3 free generations on one model (2026-12-26). ElevenLabs v3 and Flash v2.5 support Vietnamese; Multilingual v2 does not (2026-12-26). — [HeyGen](https://developers.heygen.com/docs/voices/heygen-voice-speech), [ElevenLabs](https://elevenlabs.io/docs/overview/models)
- **Checks**: seek-based deterministic render; `hyperframes check` reports contract violations; renders can differ by a pixel across machines unless Docker is used (2026-12-25). — [determinism](https://github.com/heygen-com/hyperframes/blob/main/docs/concepts/determinism.mdx)

### Inferences
- (inference) Voice-over in Vietnamese is not free and local on either version. It needs HeyGen, ElevenLabs, another TTS, or a human recording.
- (inference) Better than the target: hosts, newer fixes, plugin updates. Worse for this buyer: fast releases (0.8.181 to 0.10.72), unpinned by default, and more skills added to a library of 46.

### Gaps
- 0.8.181 and 0.10.x were not run side by side. Windows behaviour was not tested.

## 4. Other tools, visual-explainer and generative video

### Takeaway
For agent-written explainers, the realistic extras are visual-explainer's video path and, for maths, ManimCE. Motion Canvas, Revideo and Theatre.js are weaker bets. Lottie and Rive are asset formats, and generative video does not give exact text.

### Cited Findings
- **visual-explainer video**: the agent writes one HTML deck whose scenes carry narration; a virtual clock captures frames at 1920x1080 with playwright-core, Chrome and ffmpeg; with no speech key the video is silent with burned-in captions; `--stills` for review (2026-11-25). — [video.md](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/video.md)
- **Its voice recipes**: ElevenLabs with `eleven_multilingual_v2`, which lacks Vietnamese; OpenAI, fal and xAI (`"language": "en"`) recipes also listed (2026-11-25). — [video.md](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/video.md), [ElevenLabs](https://elevenlabs.io/docs/overview/models)
- **Its hosts and maturity**: documented paths for Claude Code, Codex, OpenCode, Antigravity; MIT; v0.16.0 on 2026-11-25; 11,933 stars (2026-12-26). — [README][ve], [repo API](https://api.github.com/repos/nicobailon/visual-explainer)
- **Motion Canvas**: TypeScript generators and a preview editor, built for vector explainers synced to voice; MIT; latest release 3.17.2 on 2024-12-14, last commit 2026-07-02; 24,201 npm downloads of `core` in 2026-12-18..24. The documented render is a button that saves an image sequence; an ffmpeg package exists. — [repo](https://github.com/motion-canvas/motion-canvas), [rendering](https://motioncanvas.io/docs/rendering), [npm](https://registry.npmjs.org/@motion-canvas/core)
- **Revideo**: Motion Canvas-style TypeScript with a headless render API; MIT; telemetry on unless `DISABLE_TELEMETRY=true`; `core` 0.11.0 on 2026-07-10, last commit 2026-07-15; 4,316 stars (2026-12-26); moved to `midrender/revideo`. — [repo](https://github.com/midrender/revideo), [npm](https://registry.npmjs.org/@revideo/core)
- **ManimCE**: Python scenes; MIT; v0.22.1 on 2026-10-27, Python 3.11+; on Windows via `uv`, LaTeX only for formulas, C++ build tools sometimes needed; `Text` uses Pango and locally installed fonts (2026-12-26). — [install](https://docs.manim.community/en/stable/installation/uv.html), [text](https://docs.manim.community/en/stable/guides/using_text.html), [PyPI](https://pypi.org/pypi/manim/json)
- **Theatre.js**: visual keyframe editor; `@theatre/core` 0.7.2 on 2024-05-19 (Apache-2.0), `@theatre/studio` AGPL-3.0-only; last commit 2024-04-11. — [repo](https://github.com/theatre-js/theatre), [npm](https://registry.npmjs.org/@theatre/studio)
- **GSAP**: 3.15.1 on 2026-11-04; free including commercial use, but not for no-code animation builders competing with Webflow (license dated 2025-04-30, modified 2025-05-30). — [license](https://gsap.com/community/standard-license/), [npm](https://registry.npmjs.org/gsap)
- **Plain browser recording**: Playwright records the live viewport; the test-runner default scales to fit 800x800 unless a size is set (2026-12-26). — [videos](https://playwright.dev/docs/videos)
- **Lottie**: `lottie-web` 5.13.0 on 2025-05-21, MIT. **Rive**: editor plus runtime; $0 to $120 per seat per month; the pricing page does not mention video export (2026-12-26). — [npm](https://registry.npmjs.org/lottie-web), [Rive pricing](https://rive.app/pricing)
- **Generative video**: Veo 3.1 makes 4, 6 or 8 s clips, and only English is evaluated; its docs say nothing about on-screen text (2026-12-26). OpenAI discontinued Sora's app on 2026-04-26 and API on 2026-09-24 (search excerpt). — [Veo](https://aistudio.google.com/docs/veo), [Sora notice](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation)

### Inferences
- (inference) Generative video models (Veo, Kling, Seedance and the like) produce pixels from a prompt, so exact Vietnamese diacritics, labels and diagram edges cannot be guaranteed or fixed by editing one string. They suit B-roll, not text or diagram explainers.
- (inference) "GSAP + screen recording" records in real time, so dropped frames and timing drift are possible. HyperFrames and visual-explainer avoid this by controlling the clock.
- (inference) Lottie and Rive matter only as assets an agent drops into a scene. Agents would not author an explainer in either.

### Gaps
- No primary statement on text rendering was found for Kling or Seedance; only the first half of the Seedance page was read.
- The Harness's own pinned visual-explainer kit was not opened (out of scope). The findings describe upstream.

## 5. Comparison, evidence on agent performance, and fit

### Takeaway
Independent evidence does not show a clear winner between HyperFrames and Remotion. Remotion tends to need fewer agent steps and tokens in small tests; HyperFrames tends to do as well or better on looks and brief fulfilment. For this buyer, try visual-explainer's video path first and direct HyperFrames second.

### Cited Findings
Sources and dates for each row are in sections 1 to 4. "Checks" means automatic checks before or during render. All cells read 2026-12-26.

| Tool | Agent writes | Runs on | License / price | Vietnamese text and fonts | Voice | Person edits after | Determinism / checks | Agent hosts | Maturity (date) |
|---|---|---|---|---|---|---|---|---|---|
| Motion Studio 0.4.1 ([MS]) | HyperFrames HTML via a Vietnamese brief flow | Local; Windows via bash | Skill free; engine Apache-2.0; needs a Claude plan | Vietnamese chat; fonts as HF 0.8.181 | Own recording or HF tools; local music | HF Studio; CSV batch | Seek render; HF checks; text sync script | Claude Code | 0.4.1, pins 0.8.181 ([article][art]) |
| HyperFrames 0.10 ([repo][hf]) | HTML, CSS, GSAP | Local, Docker, cloud; Node 22.19+ | Apache-2.0; Studio Pro $25/mo optional ([HeyGen](https://hyperframes.studio/vs/remotion)) | Latin bundled; other scripts from Google Fonts or local files | HeyGen, ElevenLabs; Kokoro has no vi | Studio, browser editor | Seek render; `check` | Claude Code, Codex, OpenCode, Antigravity | 0.10.72 (2026-12-25) |
| Remotion ([docs](https://www.remotion.dev/docs)) | React/TypeScript | Local, Lambda | Free up to 3 employees; $25/seat/mo or $0.01/render ($100 min) | Google fonts by subset, or local | Audio tracks; Whisper captions | Remotion Studio | Frame-pure; TypeScript, lint | Same four via `skills` | 4.0.551 (2026-12-21) |
| Claude Motion ([help](https://support.claude.com/en/articles/17454997)) | Code, hidden in an artifact | Anthropic hosted | Team/Enterprise plan usage | Not documented | AI voice-over, own voice; EU export limit | Built-in editor, chat | Not documented | Claude apps only | GA 2026-12-17 |
| visual-explainer video ([ref](https://github.com/nicobailon/visual-explainer/blob/main/plugins/visual-explainer/references/video.md)) | One HTML deck | Local: Chrome, playwright-core, ffmpeg | MIT | Page fonts via `<link>` | BYO key; else captions; shipped ElevenLabs model lacks vi | Edit HTML | Virtual clock; `--stills` review | Same four documented | 0.16.0 (2026-11-25) |
| Motion Canvas ([repo](https://github.com/motion-canvas/motion-canvas)) | TypeScript generators | Local, browser editor | MIT | Browser fonts (not checked) | Sync to voice-over track | Editor | Code-timed; types | No official skill found | 3.17.2 (2024-12-14) |
| Revideo ([repo](https://github.com/midrender/revideo)) | TypeScript | Local, headless API | MIT | Browser fonts (not checked) | Not checked | React player preview | Types | README names Claude, Codex | core 0.11.0 (2026-07-10) |
| ManimCE ([docs](https://docs.manim.community/en/stable/installation/uv.html)) | Python | Local | MIT | Pango, installed fonts | Not checked | Edit code | Code-timed | Any (plain code) | 0.22.1 (2026-10-27) |
| Theatre.js ([repo](https://github.com/theatre-js/theatre)) | JS plus keyframes | Browser; no video export checked | Apache-2.0 core, AGPL studio | Browser fonts | Not checked | Visual keyframe editor | Not checked | Any | 0.7.2 (2024-05-19) |
| GSAP + recording ([license](https://gsap.com/community/standard-license/)) | HTML, JS | Local browser | No charge, with limits | Browser fonts | Add with ffmpeg | Edit code | Real-time capture | Any | GSAP 3.15.1 (2026-11-04) |
| Lottie / Rive ([Rive](https://rive.app/pricing)) | Assets, rarely authored by hand | Players | MIT / $0-120 seat/mo | Not checked | None | Design tools | Not checked | Not applicable | lottie-web 5.13.0 (2025-05-21) |
| Generative video ([Veo](https://aistudio.google.com/docs/veo)) | Prompts | Hosted | Paid APIs | No exact-text guarantee (inference) | Model audio | Regenerate | Not deterministic (inference) | Any via API | Veo 3.1 (2026) |

**Independent or academic evidence** (none tests Vietnamese):
- **FrontierAnimation** (preprint, 2026-12-20; 11 agents). Mean scores, HyperFrames vs Remotion: rubric 60.99 vs 53.35, general visual 73.46 vs 76.05, overall 67.23 vs 64.70. The stack was chosen by the agent, not randomized; 344 vs 55 artifacts. — [paper](https://arxiv.org/html/2612.33372)
- **EcoVid** (preprint, 2026-11-30; Bench60, Qwen3.8-Max, plain agent baseline). Remotion vs HyperFrames: static-frame defects 28.7% vs 18.2%, tokens 806K vs 1,146K, cost $0.39 vs $0.54, visual sync 0.735 vs 0.746, aesthetic 88.4 vs 91.8. With the authors' own harness the gap mostly closes. — [paper](https://arxiv.org/html/2611.40472)
- **iArt** (updated 2026-11-27; Opus 5.5; HF 0.9.33, Remotion 4.0.542; 8 jobs, one run each). First drafts 25.9 vs 39.7 min (Remotion faster); steps 96 vs 176; blind AI judge 6 wins HF, 0 Remotion, 2 draws. Conflict: iArt sells a Remotion-based product. — [post](https://www.iart.ai/blog/hyperframes-vs-remotion)
- **Paul Miller** (2026-11-23; HF 0.9.86, Remotion 4.0.546; 3 prompts). Render a tie; agent time 66 min HF vs 77 min Remotion; comparable quality. Author sells related services. — [post](https://paulmill.com/en/blog/hyperframes-vs-remotion/)
- **Voyager** (tests 2026-12-04; HF 0.10.15; one brief). Agent time 196.8 s HF vs 123.6 s Remotion; cost $1.40 vs $0.92. Voyager sells an AI agent. — [post](https://voyager.so/blog/hyperframes-vs-remotion)

**Self-reported (HeyGen)**:
- Comparison page, one test on 2026-12-20/21: checklist HF 10/10, Remotion 8/10; 29 s render 22.5-31 s vs 65-66 s; but the plain text film rendered faster on Remotion (3.4-4.0 s vs 6.6-7.3 s). — [vs/remotion](https://hyperframes.studio/vs/remotion)
- Docs page, one run each: 11 min 50 s HF vs 12 min 30 s Remotion. — [docs](https://github.com/heygen-com/hyperframes/blob/main/docs/guides/hyperframes-vs-remotion.mdx)
- Code2Video benchmark (2026-09-18): ranks models on HyperFrames only; it does not compare frameworks. — [report](https://www.heygen.com/research/introducing-code2video-benchmark)

### Inferences
- (inference) **visual-explainer video** beats the target on: already known to this Harness, four hosts, one HTML file, caption fallback. It fits 30-90 s diagram teaching videos with captions first. Vietnamese voice needs a different model than its shipped ElevenLabs one. It has no style gallery, Studio or music.
- (inference) **HyperFrames direct** fits when richer motion, a timeline editor or registry blocks are needed on all four hosts. Pin a CLI version and decide on telemetry first.
- (inference) **Motion Studio** fits a single Vietnamese-speaking Claude Code user who wants a guided, pinned experience. It does not cover the buyer's other three hosts as shipped.
- (inference) **Remotion** fits React users who qualify as free or will pay. **Claude Motion** fits Team/Enterprise users making one-off videos outside the repository. **ManimCE** fits maths lessons.
- (inference) **Motion Canvas, Revideo, Theatre.js, raw GSAP recording** give no clear advantage over the options above for this buyer.

### Gaps
- No independent test covers Vietnamese text or voice, Windows, or Codex, OpenCode or Antigravity authoring these videos.
- Both preprints are not peer-reviewed and were read in part (first 100,000 characters). Other 2026 video benchmarks found in search were not read.
- Nothing was run. A trial should render one 60 s Vietnamese lesson with stacked diacritics on Windows.
