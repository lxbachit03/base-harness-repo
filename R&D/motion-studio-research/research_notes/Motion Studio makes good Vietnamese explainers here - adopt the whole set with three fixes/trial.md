# Motion Studio 0.4.1 on HyperFrames 0.8.181: full install and run

Run on 2026-12-26, Windows 11, Node 24-class npx, system Chrome. Trial copy: a clone of this
repository at `8502630` in the scratch folder. The home folder was isolated and telemetry was
off, so nothing was written to the User's own Claude or HyperFrames folders. Nothing in the
target was modified. The coordinator ran every row unless the row says otherwise.

## Install

| Step | Result |
| --- | --- |
| `bash .claude/skills/motion-studio/scripts/install.sh` (project install) | Exit 0 in 53.7 s |
| Added skills | 21 HyperFrames skills beside Motion Studio: 46 to 68 skills in the copy, 965 files, 16.8 MB without `node_modules` |
| Motion Studio folder | 159 MB (FFmpeg 6.1.1, FFprobe build of 2023-02) |
| Home folder after all tests | 274 MB before the optional models |
| Chrome | Used the installed Chrome; the 700 MB named in the article did not occur here |
| Settings written | Project `.claude/settings.json`: `env` with absolute machine paths and one SessionStart hook. The existing PreToolUse gate stayed |
| Other files | `hyperframes init` and `capture` each write an `AGENTS.md` and a `CLAUDE.md` (8.6 KB each for `init`) into every video folder |

## Features

| Feature | Status | Evidence |
| --- | --- | --- |
| Style gallery (13 built-in looks) | Ran | `styles.mjs gallery`, 0.2 s; `list` and `path` work |
| Save a look | Ran | `styles.mjs save ... --name` made `styles/thu-luu-phong-cach`; it then shows under "Phong cách của bạn" |
| Look from a reference video | Ran | `styles.mjs frames renders/a.mp4 --count 6` made 6 stills and one contact sheet |
| Look from a website | Ran | `capture https://nhatanh.ai/video-minh-hoa/`: 20 screenshots, 18 assets, fonts and colours. 9 assets dropped by its cap, animation list timed out |
| Checks (`check`) | Ran | First run failed: Barlow has no `@font-face`; passed with Inter, contrast 8/8. A lint error leaves the later audits empty |
| Contact sheet (`snapshot`) | Ran | Stills at chosen times plus one grid picture |
| MP4, 1080p30 draft | Ran | 6 s of video in 13.2 s, 121 KB |
| 60 fps | Ran | 360 frames in 17.3 s |
| 4K | Ran | `--resolution 4k` gives 3840x2160 in 21.8 s. The value `3840x2160` is refused; the names are `landscape-4k`, `4k`, `uhd` |
| GIF, WebM | Ran | 971 KB in 14.4 s; 96 KB in 17.2 s |
| Transparent MOV | Ran | ProRes 4444 with alpha, 24.3 MB, 17.9 s; laid over a blue frame with FFmpeg and it shows through |
| One video per spreadsheet row | Ran | `batch.mjs` with a Vietnamese CSV (BOM, semicolons, 2 rows): 2 videos in 28.7 s, each with its own title, number and colour |
| Music without an account | Ran | `music.mjs` moods `vibes` and `pulse`: stereo 48 kHz WAV, -16.2 LUFS, peak -7.6 dBFS |
| Studio editor | Ran | Opened in the built-in browser. The title changed in Variables shows at once; "Set default" saves it to `index.html` |
| Text sync (`sync-text.mjs`) | Ran | Canvas edit goes to the variable, variable edit goes to the canvas, edits on both sides stop with exit 2 and change nothing |
| Ready-made blocks | Ran | `catalog` lists them; `add bar-chart-race` copied one scene file in |
| Local speech (Kokoro) | Ran, English only | `tts` made a 5.4 s WAV. Needs Python below 3.14, so a separate 3.13 was set up. No Vietnamese voice exists in Kokoro |
| Transcription (whisper) | Ran on English | 18 words with a time for each, SRT export, 8.6 s. Windows has no automatic install: `ensure` builds from source with cmake, so the official `whisper-bin-x64.zip` v1.9.2 was set through `HYPERFRAMES_WHISPER_PATH`. Vietnamese speech was not tried: this computer has no Vietnamese voice or recording |
| Graphics on a talking video | Ran | A text bar enters at 2.94 s, the time whisper gave for the second sentence; sound kept; 17.3 s to render. The clip was a still picture plus Kokoro speech, not a real recording |
| Background removal | Ran, quality not determined | 42.6 s with downloads, 1.0 s for the picture itself. The only sample person in the HyperFrames repository is a drawing, and most of it was erased. The model is for real people; no real footage was at hand |
| HeyGen voices, avatars, music catalogue, cloud render, `publish` | Not run | Missing: a HeyGen account, which only the User can sign in to |
| Local music AI (MusicGen), Parakeet | Not run | Missing: approval for a PyTorch install (several GB) that was not on the approved list. Parakeet has no Vietnamese |
| Codex image generation (`media-use`) | Not run | It would use the User's Codex login, which the isolated home hides |

## Faults found

1. **The skill's own header is broken.** `claude plugin validate .claude/skills` reports: "YAML frontmatter failed to parse ... At runtime this skill loads with empty metadata". The cause is unescaped double quotes inside a double-quoted `description`. Claude Code then has no written description to match a request against.
2. **The preview server accepts writes from other sites.** On the test project, `POST /api/projects/thu-tinh-nang/files/...` with `Origin: https://example.com` and `Sec-Fetch-Site: cross-site` returned 201 and created the file; a foreign `Host` header returned 200. It was sent with curl on the same computer, not from a real web page. It matters only while the preview runs. HyperFrames 0.9.30 says it closes this.
3. **Two orders contradict each other.** The HyperFrames skill tells the agent to run `skills update` and `upgrade`; Motion Studio says never to. The builder followed Motion Studio.
4. **`usage` reads the login of the coding tool.** The skill tells the agent to run `hyperframes usage --json`. With the isolated home it answered `unsupported_auth`.
5. **Barlow and other fonts need their own `@font-face`.** `check` stops on it. Vietnamese is safe with Inter, Newsreader and Hanken Grotesk; DM Mono has no Vietnamese letters.

## Beside the existing Harness skills

- No name clash: none of the 22 names existed before.
- Descriptions: the 22 new skills add about 12,000 characters (about 3,000 tokens) to every session. The model-invoked skills of this repository add about 9,000 characters (about 2,260 tokens). Estimate: characters divided by 4.
- Session retrieval still worked: the builder ran it first in the trial copy and harness-check was clean.
- Not tried: whether a fresh Claude Code session picks the skill by itself, and any run on Codex, OpenCode or Antigravity.

## Full integration tried in a second scratch copy

| Step | Result |
| --- | --- |
| Plain install, then harness-check | `skill-mirror` drift: 1,195 differences, because the installer writes `.claude/skills` only |
| All 22 skills in `.claude/skills` and `.agents/skills`, without `node_modules` | 1,928 new files; `skill-mirror` clean |
| Header of `motion-studio/SKILL.md` put in single quotes (same words) | `claude plugin validate .claude/skills`: passed |
| 21 engine skills set to user-invoked (`disable-model-invocation: true` and `agents/openai.yaml`) | Validate passed, mirror clean. Always-loaded text falls from about 3,000 to about 270 tokens. No file is removed |
| Remaining drift | One old link into `R&D/jev-research`: the scratch path is over the Windows limit, so Git could not write that file. It exists in the real repository |

The hidden variant changes how Motion Studio reaches the engine: its text says "Load the
`hyperframes` skill", and the Skill tool refuses a user-invoked skill, so the agent must read the
`SKILL.md` by path. The builder of this trial worked that way.

`setup.mjs` puts two machine paths and one absolute hook path into the shared
`.claude/settings.json`. For a shared repository they belong in `.claude/settings.local.json`.

The repository's GitHub page answered 200 without a login on 2026-12-26, so it is public. Motion
Studio has no licence, so pushing its files there would publish them again without permission. The
21 HyperFrames skills are Apache-2.0.

## The real video

A fresh Opus subagent followed the skill; brief approval, sign-in choice and render approval were
SIMULATED. The User chose `cobalt-grid`.

- Result: 85.0 s, 1920x1080, 30 fps, H.264 and AAC, 8,116,856 bytes, -16.3 LUFS. Final render 1 min 56.8 s. Total about 23 min, two delivery renders included.
- Final `check`: 0 errors, 0 warnings, contrast 19/19. An earlier passing check still left layout faults that only the stills showed.
- The coordinator viewed a still every 2 s of the final file: no clipped or overlapping text and no wrong Vietnamese marks seen. Nobody watched it at normal speed or listened to the music.
- `assemble-index.mjs` writes no variables and no `lang="vi"`, and a second run wipes variables added by hand.
- `cobalt-grid` names three fonts it does not ship and uses text far too small for video. The builder fetched five font files from Google Fonts.
- The workflow wants one subagent per scene; the builder made the scenes one after another.
