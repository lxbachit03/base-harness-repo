# Motion Studio 0.4.1 on HyperFrames 0.8.181 (heygen-com/hyperframes): maturity, license and risk

Read on 2026-12-26. Versions: Motion Studio 0.4.1 (local unzip), HyperFrames tag `v0.8.181` (commit `ae02e5a`, 2026-10-20). Sources: [GH API][gh], [npm][npm], [tag][tag], [article][art], [OSV][osv]. A figure with no date of its own was read on 2026-12-26. One GitHub API call (ffmpeg-static release) returned 403 (rate limit), so the web page was read. "npm audit" means `npm audit --package-lock-only` (npm 11.16.0) on lock files resolved with `--ignore-scripts`; nothing was installed or run. Nothing here is legal advice.

## 1. HyperFrames: maturity

### Takeaway
HyperFrames is young (about 9.5 months), very active and widely downloaded, with broad CI. It is still on 0.x and changes very fast. The pinned 0.8.181 is 67 days old and 215 stable releases behind.

### Cited Findings
- **Age**: repo created 2026-03-10; first npm publish 2026-03-23; last push 2026-12-25; not archived. — [GH API][gh], [npm][npm]
- **Popularity** (2026-12-26): 113,748 stars, 10,764 forks, 253 watchers. — [GH API][gh]
- **Downloads**: 1,878,939 in 2026-12-18..24; about 22.8 million from 2026-03-23 to 2026-12-25. — [npm downloads](https://api.npmjs.org/downloads/range/2026-03-23:2026-12-25/hyperframes)
- **Contributors**: 190 non-anonymous accounts, 9,707 contributions. The top account has 5,414 (56%). The next two have 1,245 and 1,238. — [contributors](https://api.github.com/repos/heygen-com/hyperframes/contributors?per_page=100)
- **npm publishers**: 2 maintainers. 0.8.181 and 0.10.72 were published by GitHub Actions with provenance attestations. — [npm][npm]
- **Issues** (2026-12-26): 115 open, 766 closed. Pull requests: 234 open, 9,717 closed. — [issue search](https://github.com/heygen-com/hyperframes/issues), [PRs](https://github.com/heygen-com/hyperframes/pulls)
- **Cadence**: 759 versions (706 without a pre-release suffix). Per month: Mar 16, Apr 74, May 92, Jun 82, Jul 66, Aug 44, Sep 79, Oct 124, Nov 117, Dec 65 (to 12-25). Latest 0.10.72 (2026-12-25). — [npm][npm]
- **Minor lines**: 0.8.0 on 2026-08-18, 0.9.0 on 2026-11-02, 0.10.0 on 2026-11-30. — [npm][npm]
- **Tests and CI**: 1,932 files named `*.test.*` or `*.spec.*` at the tag. 17 workflow entries, including CI, CodeQL, regression and Windows render. The Windows render job runs on PRs and pushes to main. CI also has Windows jobs for skill bootstrap and the npx shim. — [workflows](https://github.com/heygen-com/hyperframes/tree/v0.8.181/.github/workflows)
- **Breaking changes**: 0.10.0 (2026-11-30) raised the Node floor from 22 to 22.19. 0.10.31 (2026-12-10) moved a `@hyperframes/parsers` export to `core`. — [v0.10.0](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.0), [v0.10.31](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.31)
- **Behaviour change seen by Motion Studio**: its SKILL.md says newer HyperFrames uses "3 storylines and a SPEC instead of the brief". Its script says the built-in looks moved in 0.8.195. This is the skill's own claim. — local `SKILL.md`, `scripts/styles.mjs:36`

### Inferences
- Inference: the pin protects the workflow but freezes out all later fixes, including those in sections 2 and 3.
- Inference: an upgrade needs a full retest. Patch releases ship several times a day, and 0.x gives no stability promise.
- Inference: one account writes over half of the commits, but HeyGen staff accounts give some depth.

### Gaps
- Test pass rate and coverage were not measured.
- Release notes were scanned for the latest 100 releases only (0.9.75 to 0.10.72). Breaks between 0.8.181 and 0.9.75 were not read.

## 2. HyperFrames: licence and security

### Takeaway
The code is Apache-2.0. GSAP and some assets carry other terms. No advisory is published and npm audit is clean for the tree. The pinned version lacks later path and server hardening, and it renders with an older Chrome without a sandbox.

### Cited Findings
- **Licence**: Apache-2.0. — [LICENSE](https://github.com/heygen-com/hyperframes/blob/v0.8.181/LICENSE)
- **GSAP**: not an open-source licence. Owned by Webflow; free including commercial use; effective 2025-04-30, modified 2025-05-30. It prohibits use in no-code animation tools that compete with Webflow. Its FAQ says AI-generated code is not a Prohibited Use. Webflow may amend it, and may terminate it on breach. — [GSAP licence](https://gsap.com/community/standard-license/), [CREDITS](https://github.com/heygen-com/hyperframes/blob/v0.8.181/CREDITS.md)
- **Sound effects**: the bundled skill SFX come from Pixabay, under the Pixabay Content License, no attribution needed. The online SFX search accepts CC0 and CC BY, and CC BY sounds need credit. — [SFX CREDITS](https://github.com/heygen-com/hyperframes/blob/v0.8.181/skills/media-use/audio/assets/sfx/CREDITS.md), [openverse.mjs](https://github.com/heygen-com/hyperframes/blob/v0.8.181/packages/cli/src/media-use/lib/openverse.mjs)
- **Fonts and assets**: several catalog blocks ship OFL licence texts. CREDITS lists six catalog image files as "Origin to be confirmed". No licence or OFL file was found beside the fonts in `embedded-captions/modes/standard/fonts` (44 files) or `talking-head-recut/assets/fonts` (6). Fonts are also fetched from Google Fonts. — [CREDITS](https://github.com/heygen-com/hyperframes/blob/v0.8.181/CREDITS.md), [tag][tag]
- **Other third-party**: the Studio uses mediabunny (MPL-2.0). The optional Parakeet model is CC-BY-4.0. — [CREDITS](https://github.com/heygen-com/hyperframes/blob/v0.8.181/CREDITS.md)
- **Security policy**: SECURITY.md exists; 0.x supported; promises acknowledgement in 48 hours and a plan in 7 days (self-reported). — [SECURITY](https://github.com/heygen-com/hyperframes/blob/v0.8.181/SECURITY.md)
- **Advisories**: none published on GitHub; OSV returns none for `hyperframes`. — [security page](https://github.com/heygen-com/hyperframes/security), [OSV][osv]
- **npm audit** (2026-12-26): 0 findings for `hyperframes@0.8.181` (125 packages) and `@0.10.72` (129). — [npm][npm]
- **Supply chain**: one web search found no compromise or typosquat report for HyperFrames. An OX scan page shows low risk. — [OX radar](https://www.ox.security/ox-radar/npm/hyperframes/)
- **Fixes after the pin, without advisories** (from release notes):
  - 0.9.75 (11-21): CLI writes never follow a link already in a project. — [v0.9.75](https://github.com/heygen-com/hyperframes/releases/tag/v0.9.75)
  - 0.9.92 (11-25): the producer server never listens without a token; Studio file edits refuse targets outside the project. — [v0.9.92](https://github.com/heygen-com/hyperframes/releases/tag/v0.9.92)
  - 0.10.29 and 0.10.31 (12-09, 12-10): limits on what other sites and media readers can load. — [releases](https://github.com/heygen-com/hyperframes/releases)
  - 0.10.50 and 0.10.51 (12-19): renders take files from outside the project folder only for your own projects. — [v0.10.51](https://github.com/heygen-com/hyperframes/releases/tag/v0.10.51)
- **Chrome pin**: 0.8.181 uses chrome-headless-shell 152.0.7977.30; 0.10.72 uses 158.0.8127.107. Windows stable Chrome was 159.0.8154.113. — [pin at tag](https://github.com/heygen-com/hyperframes/blob/v0.8.181/packages/engine/src/services/chromeHostCeiling.ts), [pin 0.10.72](https://github.com/heygen-com/hyperframes/blob/v0.10.72/packages/engine/src/services/chromeHostCeiling.ts), [ChromiumDash](https://chromiumdash.appspot.com/fetch_releases?channel=Stable&platform=Windows&num=3)
- **Sandbox**: the render engine passes `--no-sandbox` on every platform. Website capture passes it on Linux only. — [browserManager.ts](https://github.com/heygen-com/hyperframes/blob/v0.8.181/packages/engine/src/services/browserManager.ts), [browserLaunchArgs.ts](https://github.com/heygen-com/hyperframes/blob/v0.8.181/packages/cli/src/capture/browserLaunchArgs.ts)
- **Data**: anonymous usage telemetry is on by default; `DO_NOT_TRACK`, `HYPERFRAMES_NO_TELEMETRY` or `hyperframes telemetry disable` turn it off. — [telemetry](https://github.com/heygen-com/hyperframes/tree/v0.8.181/packages/cli/src/telemetry)

### Inferences
- Inference: treat a third-party project folder or captured website as untrusted. Rendering it runs its scripts in an unsandboxed, older Chrome. The capture path keeps the sandbox on Windows but uses the older browser too.
- Inference: "no advisories" does not mean no past weaknesses. The hardening above was shipped without any.
- Inference: GSAP risk is low for making your own videos. It needs a check before offering this as a hosted no-code animation product.

### Gaps
- The fixes were read from release-note titles. Exploitability on 0.8.181 was not tested.
- Chrome CVEs between 152 and 159 were not listed.
- Licences of every catalog asset and embedded font were not audited.

## 3. HyperFrames: Windows issues and independent reception

### Takeaway
Windows is supported and tested in CI, but the tracker shows a steady run of Windows-only faults, mostly console windows, process handling and FFmpeg. Several fixes landed after 0.8.181. Independent reception is thin and mixed.

### Cited Findings
- **Volume**: issue search for "windows" returns 127 issues, 14 open. These are keyword matches, not all Windows bugs. — [search](https://github.com/heygen-com/hyperframes/issues?q=is%3Aissue+windows)
- **Open**: [#9143](https://github.com/heygen-com/hyperframes/issues/9143) (11-30) console windows flash and steal focus, on 0.9.106/desktop; [#8840](https://github.com/heygen-com/hyperframes/issues/8840) (11-25) Studio desktop startup crash, CLI 0.9.92; [#9033](https://github.com/heygen-com/hyperframes/issues/9033) (11-28) render aborts on a reused parent process id; [#4060](https://github.com/heygen-com/hyperframes/issues/4060) (09-18) disk headroom gate rejects ordinary renders.
- **Closed after 0.8.181 shipped (10-20)**: [#5653](https://github.com/heygen-com/hyperframes/issues/5653) visible console for the whole render (10-15 to 10-30); [#4058](https://github.com/heygen-com/hyperframes/issues/4058) ffmpeg `spawn EBUSY` fails a render (to 12-06); [#5775](https://github.com/heygen-com/hyperframes/issues/5775) no WebGPU in headless shell (to 10-25); [#6610](https://github.com/heygen-com/hyperframes/issues/6610) long paths break Studio save (10-28 to 10-30); [#7113](https://github.com/heygen-com/hyperframes/issues/7113) processes linger (11-03 to 11-04); [#7661](https://github.com/heygen-com/hyperframes/issues/7661) ClearType fringes on text (to 12-03).
- **FFmpeg**: [#9747](https://github.com/heygen-com/hyperframes/issues/9747) every ffprobe call failed on Windows 11 with 0.10.26 and ffprobe 9.1. Closed 12-12; the thread names no fix.
- **Fonts**: [#7406](https://github.com/heygen-com/hyperframes/issues/7406) (open, 11-08) render exits 0 with no text when Chromium finds no fonts. It is filed for Linux.
- **Keyframes test** (vendor of paid Claude Code video packs, a Remotion user; checked 12-14; test of 11-01, Mac mini M4): warm render 8.2 s vs Remotion 4.8 s; CSS animation frames wrong 0 vs about 60 of 90 in Remotion (test of 12-14, Linux). Friction: 1920x1080 default, false layout errors, global skill install, several releases a day. — [Keyframes](https://getkeyframes.com/blogs/guides/hyperframes-vs-remotion)
- **ToolRevealed** (tested 07-26): 3 renders via the hosted MCP connector, none publishable. It blames the agent layer, not the engine. The local route was not tested. — [ToolRevealed](https://toolrevealed.com/hyperframes-mcp-claude/)
- **Hacker News**: the launch "Show HN" (04-16) got 6 points and no comments. — [HN](https://news.ycombinator.com/item?id=47797513)
- **HeyGen's own comparison** (self-reported): agent run 11 min 50 s vs 12 min 30 s for Remotion, one test. — [HeyGen guide](https://hyperframes.heygen.com/guides/hyperframes-vs-remotion)

### Inferences
- Inference: on Windows, 0.8.181 probably still has the faults fixed after 10-20 (console windows, EBUSY, long paths, lingering processes).
- Inference: stars and downloads show attention. They do not show quality, and little neutral review backs them.

### Gaps
- Reddit could not be searched (the search tool refuses reddit.com).
- No neutral benchmark was found.
- Which Windows issues reproduce on 0.8.181 was not tested.

## 4. Motion Studio: provenance, licence, distribution

### Takeaway
Motion Studio is a free zip from the author's site, with no licence, changelog, official repository, checksum or signature. It talks Vietnamese by default. No English original was found; "Nathan" is most likely the author himself.

### Cited Findings
- **Author**: the article names "Nhật Anh AI" and uses an avatar file `nathan-avatar.jpg`. — [article script](https://nhatanh.ai/video-minh-hoa/app-HD6IV4DX.js)
- **Video**: channel Nhật Anh AI, published 2026-10-27, 94,959 views (12-26). The description says Claude Code or Codex, and no sponsorship from Anthropic or HeyGen. — [YouTube](https://www.youtube.com/watch?v=j7ZrXo_bwBA)
- **Distribution**: `downloads/motion-studio-0.4.1.zip` on Netlify, 56,606 bytes (HEAD request, 12-26), "55 KB" on the page. The URL is replaced in place by design: the page notes say to rebuild the zip after any skill change. — [zip][zip], [article script](https://nhatanh.ai/video-minh-hoa/app-HD6IV4DX.js)
- **Checksum/signature**: none found in the page or script. The local copy's SHA-256 is `2c697e8a4a22d960dfdcb3faec19aa40ec4c47e2ab62b93d905d4a86dec647ee` (same size as the server's). — [zip][zip]
- **Licence and changelog**: the zip has no LICENSE, no licence field and no CHANGELOG. `package.json` is `private`, version 0.4.1. No licence means no granted rights by default. — local zip, [choosealicense](https://choosealicense.com/no-permission/)
- **Language**: SKILL.md says to speak Vietnamese unless the user asks otherwise. Install messages, README and article are Vietnamese. On-screen text follows the brief. — local `SKILL.md`
- **"Nathan, 25 Oct" / "V4"**: a code comment pins HyperFrames to "what V4 shows". The article uses `v4-thumbnail.jpg` and marks the skill checked 2026-10-25. — local `scripts/lib.mjs:10`, [article script](https://nhatanh.ai/video-minh-hoa/app-HD6IV4DX.js)
- **Stated basis**: the article says the skill is built on HyperFrames. It names no other source skill. — [article][art]
- **Unofficial republish**: `KhangDaoz/motion-studio` (created 2026-12-13, 0 stars) first commits "baseline import of motion-studio 0.4.1", then releases 1.0.0/1.0.1 as a plugin and on npm as `@khangda01808/motion-studio`. It adds an MIT licence with its own copyright line. Its tracked files do not credit Nhật Anh. — [repo](https://github.com/KhangDaoz/motion-studio), [npm](https://www.npmjs.com/package/@khangda01808/motion-studio)
- **Frontmatter defect**: `description:` is a double-quoted YAML string with unescaped double quotes inside. The republisher reports that this loses the skill metadata (its own claim). — local `SKILL.md`, [CHANGELOG](https://github.com/KhangDaoz/motion-studio/blob/main/CHANGELOG.md)
- **Name clashes**: GitHub search shows many unrelated "motion-studio" skills built on HyperFrames. — [search](https://github.com/search?q=motion-studio+hyperframes&type=repositories)
- **Nate Herk**: his kit is Herk Edit Kit, for editing footage. No style-first "motion studio" of his was found. — [herk-edit-kit](https://github.com/nateherkai/herk-edit-kit)
- **Independent reviews**: none found.

### Inferences
- Inference: "Nathan" is the author's English name, and "V4" is this video. It is not Nate Herk.
- Inference: do not use the KhangDaoz package as a source. It is a third-party copy, and its MIT grant is unlikely to be valid without the author's permission.
- Inference: adopting or vendoring the skill into another repo needs the author's permission. Pin the SHA-256 above.

### Gaps
- Earlier versions (0.1 to 0.4.0) were not found publicly. Old URLs were not probed.
- The author's real identity and any private permission given to the republisher are unknown.
- The YAML defect's effect in Claude Code was not tested here (check in the trial).

## 5. Dependencies the installer brings

### Takeaway
The two FFmpeg packages are stale and ship old GPL binaries. `skills@1.7.2` pulls a `tar` with many high-severity advisories that its version range cannot fix. GPL does not reach the videos; it matters when binaries are redistributed.

### Cited Findings
| Package | Pinned (published) | Latest, activity | Weekly downloads (12-18..24) | Licence | Advisories |
| --- | --- | --- | --- | --- | --- |
| [ffmpeg-static](https://www.npmjs.com/package/ffmpeg-static) | 5.3.0 (2025-11-14) | same; repo pushed 2026-03-21; package since 2015 | 4,281,365 | GPL-3.0-or-later | none in OSV for the npm package |
| [@ffprobe-installer/ffprobe](https://www.npmjs.com/package/@ffprobe-installer/ffprobe) | 2.1.2 (2023-08-25) | same; repo pushed 2025-01-09; since 2016 | 641,922 | wrapper LGPL-2.1; `win32-x64` 5.1.0 is GPL-3.0 | none in OSV |
| [skills](https://www.npmjs.com/package/skills) | 1.7.2 (2026-10-09, provenance) | 1.12.2 (2026-12-22); repo pushed 12-23; 45,055 stars | 4,128,895 | MIT | own package none; `tar` below |
| [@puppeteer/browsers](https://www.npmjs.com/package/@puppeteer/browsers) | range `^3.2.2` (floor 2026-09-03) | 3.3.3 (2026-12-15) | 40,641,551 | Apache-2.0 | none in OSV |

- **Binaries**: Windows ffmpeg is gyan.dev 6.1.1 essentials, GPL v3. ffprobe win64 is a gyan.dev git snapshot `20230213-2296078`, built with `--enable-gpl --enable-version3`. — [ffmpeg-static README](https://github.com/eugeneware/ffmpeg-static#sources-of-the-binaries), [ffprobe README](https://github.com/SavageCore/node-ffprobe-installer#readme), local installed files
- **FFmpeg CVEs**: FFmpeg lists at least 19 CVEs fixed in 6.1.2 and 6.1.3, after 6.1.1. — [ffmpeg security](https://ffmpeg.org/security.html)
- **Install script**: ffmpeg-static downloads a `.gz` from GitHub release `b6.1.1`; no checksum check was seen in `install.js`. `FFMPEG_BINARIES_URL` can redirect the download. The npm version has no provenance attestation. — [install.js](https://github.com/eugeneware/ffmpeg-static/blob/master/install.js), [release](https://github.com/eugeneware/ffmpeg-static/releases/tag/b6.1.1)
- **Motion Studio's own deps**: npm audit on its lock file, 29 packages, 0 findings. npm advisories do not cover the downloaded binaries.
- **`skills@1.7.2`**: depends on `tar ^7.5.20`, which resolves to 7.5.24. npm audit reports 1 high package; OSV lists 22 advisories (21 high, 1 moderate), published 2026-12-01..07, fixed in 8.0.0 or 8.0.2. `skills@1.12.2` requires `tar ^8.1.5`. — [OSV tar 7.5.24][osv], [example GHSA](https://github.com/advisories/GHSA-mpg7-vg3p-wc3m)
- **GPL and output**: output of a GPL program is covered only if the output itself is a covered work. — [GPL-3.0 §2](https://www.gnu.org/licenses/gpl-3.0.html#section2)
- **GPL and redistribution**: conveying a binary requires offering the corresponding source. A mere aggregate does not extend GPL to the other parts. — [GPL-3.0 §5-6](https://www.gnu.org/licenses/gpl-3.0.html#section5)
- **Patents**: FFmpeg warns that commercial products using patented codecs may face licence fees. — [ffmpeg legal](https://ffmpeg.org/legal.html)

### Inferences
- Inference: rendered videos are not GPL because of FFmpeg. H.264 patent terms are a separate question.
- Inference: the zip contains no binaries, so sharing it conveys no GPL code. Copying an installed skill folder (with `node_modules`) to others does, and triggers the source duty.
- Inference: the `tar` exposure is limited to the install step, on an archive from a pinned HyperFrames tag. Moving to a newer `skills` removes it, after a retest.
- Inference: decoding untrusted media (reference videos) with 2023 builds is the main FFmpeg risk.

### Gaps
- Whether `skills` uses `tar` to unpack on this GitHub-URL path was not traced.
- Which of the FFmpeg CVEs affect these builds was not determined.
- chrome-headless-shell is a downloaded binary; no advisory database query covers it by package name.

[gh]: https://api.github.com/repos/heygen-com/hyperframes
[npm]: https://registry.npmjs.org/hyperframes
[tag]: https://github.com/heygen-com/hyperframes/tree/v0.8.181
[art]: https://nhatanh.ai/video-minh-hoa/
[zip]: https://nhatanh.ai/video-minh-hoa/downloads/motion-studio-0.4.1.zip
[osv]: https://api.osv.dev/v1/query
