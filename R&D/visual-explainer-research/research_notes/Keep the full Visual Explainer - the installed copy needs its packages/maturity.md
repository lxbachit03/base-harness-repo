# Visual Explainer (nicobailon/visual-explainer): maturity and risk

Read 2026-12-26. Commit [916b212](https://github.com/nicobailon/visual-explainer/tree/916b212) (2026-11-25), package 0.16.0. Sources: clone (static reading only, nothing run), [GitHub API](https://api.github.com/repos/nicobailon/visual-explainer) (answered 200, then rate-limited; later GitHub reads use web pages, Atom feeds and raw files), [npm registry](https://registry.npmjs.org/visual-explainer).

## 1. Is the project alive, who maintains it, how stable is it, what license?

### Takeaway
It is young (about ten months), popular and released often. One person writes almost all of it. It is pre-1.0 and removes features between minor versions. License is MIT.

### Cited Findings
- **Age**: repo created 2026-02-16. Last push 2026-11-25. Not archived. About one month without a commit on 2026-12-26. — [API](https://api.github.com/repos/nicobailon/visual-explainer), [commits feed](https://github.com/nicobailon/visual-explainer/commits/main.atom)
- **Pinned commit is ahead of the release**: 916b212 holds "Unreleased" changes. The default output folder moves from `~/.agent/diagrams/` to `~/.agents/diagrams/`, and an ffmpeg 9.1 narrated-video hang is fixed. npm 0.16.0 (2026-11-25) has neither. — [CHANGELOG](https://github.com/nicobailon/visual-explainer/blob/916b212/CHANGELOG.md), [npm](https://registry.npmjs.org/visual-explainer)
- **Maintainers**: nicobailon has 99 commits in the contributors API (2026-12-26). The next contributors have 2 or fewer. npm has one maintainer. — [contributors](https://api.github.com/repos/nicobailon/visual-explainer/contributors), [npm](https://registry.npmjs.org/visual-explainer)
- **Releases**: npm lists 22 versions from 0.2.0 (2026-02-26) to 0.16.0 (2026-11-25). Versions 0.12.0 to 0.16.0 all fall between 2026-10-02 and 2026-11-25. — [npm](https://registry.npmjs.org/visual-explainer)
- **Breaking changes**: 0.5.1 (2026-03-05) broke direct plugin and `pi install` URLs. 0.12.0 (2026-10-02) deleted the old reference files and templates. 0.13.0 (2026-10-17) removed `--quick`, `render_quick` and its MCP tool. 0.14.0 (2026-10-18 in CHANGELOG; npm 2026-10-20) removed `kit/check.mjs`. — [CHANGELOG](https://github.com/nicobailon/visual-explainer/blob/916b212/CHANGELOG.md)
- **License**: MIT, Copyright 2025 Nico Bailon. The vendored Mermaid renderer (`kit/vendor/pele.mjs`) ships with its own license file. — [LICENSE](https://github.com/nicobailon/visual-explainer/blob/916b212/LICENSE), [vendor](https://github.com/nicobailon/visual-explainer/tree/916b212/plugins/visual-explainer/kit/vendor)

### Inferences
- Inference: bus factor is one.
- Inference: an adapted copy will drift fast. A pin and a deliberate re-sync are needed.

### Gaps
- Release counts on GitHub were not paged to the end; npm versions are used instead.

## 2. How is quality checked, and what real problems are reported?

### Takeaway
There is no CI. The repo has local check scripts and a manual A/B eval method, with no published results. The open problems are Windows/host install paths, video dependency resolution, diagram layout and prompt injection.

### Cited Findings
- **No CI**: the clone has no `.github` folder; the workflows API returned `total_count: 0` (2026-12-26). — [API](https://api.github.com/repos/nicobailon/visual-explainer/actions/workflows)
- **Checks**: `package.json` defines `check:versions`, `check:kit`, `check:machine`, `check:ask`, `check:figures`. No test framework. Not run in this study. — [package.json](https://github.com/nicobailon/visual-explainer/blob/916b212/package.json)
- **Eval method**: two variants, fresh agents, a deterministic `score.mjs`, then a blind pairwise LLM/human judge on pictures, look, correctness, specificity. It says "record results in `docs/`". No `docs/` folder exists, and the eval is not shipped. — [eval/README.md](https://github.com/nicobailon/visual-explainer/blob/916b212/eval/README.md), [judge.md](https://github.com/nicobailon/visual-explainer/blob/916b212/eval/judge.md)
- **Self-reported figures, no independent check found**: "about 23% fewer turns" (0.14.0), "about 61% smaller" skill (0.12.0). — [CHANGELOG](https://github.com/nicobailon/visual-explainer/blob/916b212/CHANGELOG.md)
- **Automatic look check**: the render opens Chrome through `playwright-core` (optional) at 390 and 1280 px, reports overflow, labels under 12 px, overlaps and script errors, and writes a contact sheet. Without a browser it skips with one line and the render still succeeds. It checks layout, not factual correctness. — [look.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/look.mjs), [CHANGELOG](https://github.com/nicobailon/visual-explainer/blob/916b212/CHANGELOG.md)
- **Fonts**: the look check waits at most 5 s for fonts. PPTX export drops custom fonts, animation, live Mermaid/SVG/canvas and JavaScript. — [look.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/look.mjs), [README](https://github.com/nicobailon/visual-explainer/blob/916b212/README.md)
- **Open count**: 11 open items (6 issues, 5 PRs) and 156 closed on 2026-12-26. — [issues](https://github.com/nicobailon/visual-explainer/issues)
- **Windows, open #164** (2026-12-11): Copilot desktop install fails with `plugins/plugins/visual-explainer` (`pluginRoot` plus `source`). — [#164](https://github.com/nicobailon/visual-explainer/issues/164)
- **Windows symlink**: `skills/visual-explainer` is a git symlink. README says to clone with `core.symlinks=true`. The study clone on Windows 11 holds it as a 27-byte text file. — [README](https://github.com/nicobailon/visual-explainer/blob/916b212/README.md)
- **Video, open #158** (2026-12-04): the global `playwright-core` install hint cannot satisfy the ESM import; Pi installs omit the optional peer. — [#158](https://github.com/nicobailon/visual-explainer/issues/158)
- **Layout, open #148** (2026-11-30): a contributor reports that three unwritten `<ve-flow>` rules cause 83% of its visual-check failures (their own measurement); fix waits in #159. — [#148](https://github.com/nicobailon/visual-explainer/issues/148)
- **Tokens**: `SKILL.md` is 8,859 bytes; the ten reference files raise the total with it to about 66 KB, loaded on demand. Typography rules were cut from docs and the kit enforced only half (#130, closed 2026-10-30). — [SKILL.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/SKILL.md), [#130](https://github.com/nicobailon/visual-explainer/issues/130)
- **Security, open #157** (2026-12-04): `/diff-review`, `/project-recap`, `/plan-review` read third-party text with no "data, not instructions" guard. — [#157](https://github.com/nicobailon/visual-explainer/issues/157)

### Inferences
- Inference: nothing verifies that a page tells the truth about the diff. A human or a separate check must.
- Inference: Windows is not a tested platform (no CI; POSIX `mv` in the upgrade note; symlink).

### Gaps
- Token use per page was not measured, here or in any published result found.
- The check scripts and the look check were not run.

## 3. What can it execute, and where does data go?

### Takeaway
A state-machine model in a page is arbitrary Node code that runs with the user's full permissions. There is no sandbox. The CLI and Pi run it by default; MCP needs an opt-in. Pages call Google Fonts; narration sends text to a paid speech API.

### Cited Findings
- **Execution model**: `kit/machine.mjs` joins the `<script type="text/plain" model>` body and its imports into a `data:` module and runs it in a child `node` process (`spawnSync`, cwd = repo root, 10 s timeout, SIGKILL, 2000-state cap). No `env` option, so the child inherits the environment, API keys included. No `vm`, no permission flags. — [machine.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/machine.mjs)
- **The docs say so**: "the model script is your own code, run as Node with your permissions"; the import check "is not a sandbox". The model can reach the file system, network and processes. — [machines.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/machines.md)
- **Secret filter is narrow**: only static `import … from` lines and cited paths are checked (inside root, no secret-like names). Code in the body is not restricted. — [files.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/files.mjs)
- **Defaults**: `renderPage`/`renderPlan` default `models = true`. The MCP server passes true only with `VISUAL_EXPLAINER_RUN_MODELS=1`. — [render.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/render.mjs), [server.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/mcp/server.mjs)
- **Google Fonts**: every kit page, plan page and template links `fonts.googleapis.com`. Opening a page sends the reader's IP and user agent to Google. No inline-font option was found. — [render.mjs](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/kit/render.mjs)
- **Other hosts**: three.js from `cdn.jsdelivr.net` for 3D figures. Mermaid is drawn at build time by vendored code. — [motion.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/motion.md)
- **Remote instruction fetch**: `extras.md` tells the agent to fetch old reference files from `raw.githubusercontent.com/nicobailon/visual-explainer/v0.11.0/…`. — [extras.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/extras.md)
- **Speech APIs**: with a key set, the agent POSTs each narration line to ElevenLabs, fal, OpenAI or xAI, "else the first key that is set". Without a key the video is silent with captions. — [video.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/video.md)
- **MCP write jail**: stdio only, no LLM calls, writes confined to one output folder, symlink targets rejected (author's statement, matches the server's role). — [README](https://github.com/nicobailon/visual-explainer/blob/916b212/README.md)
- **Advisories**: the security-advisories API returned an empty list (2026-12-26). The community profile health is 42%. — [advisories](https://api.github.com/repos/nicobailon/visual-explainer/security-advisories), [profile](https://api.github.com/repos/nicobailon/visual-explainer/community/profile)
- **Third-party scan**: skills.sh shows Gen Agent Trust Hub Pass, Socket Pass, Snyk Warn (MEDIUM, W011 indirect prompt injection via PR commit messages; Snyk page dated 2026-12-22). — [skills.sh](https://skills.sh/nicobailon/visual-explainer/visual-explainer), [Snyk](https://skills.sh/nicobailon/visual-explainer/visual-explainer/security/snyk)
- **Dependencies**: `@modelcontextprotocol/server`, `node-html-parser`, `pptxgenjs`, `zod`, all caret ranges; `playwright-core` optional. PptxGenJS last commit 2025-06-26. — [package.json](https://github.com/nicobailon/visual-explainer/blob/916b212/package.json), [PptxGenJS feed](https://github.com/gitbrent/PptxGenJS/commits.atom)
- **npm package**: 0.16.0, 68 files, about 2.4 MB unpacked, no provenance attestation, no lifecycle install script seen (only `check:*`). 0.15.0 was about 16 MB and 184 files. The video fallback is an unpinned `npx -y -p visual-explainer -p playwright-core`. — [npm](https://registry.npmjs.org/visual-explainer), [video.md](https://github.com/nicobailon/visual-explainer/blob/916b212/plugins/visual-explainer/references/video.md)

### Inferences
- Inference: a prompt-injected diff can lead the agent to write a model script, and the CLI render then runs it. Host permission prompts see only `node render.mjs`, not the model body. Highest risk for review of untrusted PRs.
- Inference: an adapted copy should force `models: false` by default, strip or self-host fonts, and remove the remote fetch.
- Inference: a key present for other work (`OPENAI_API_KEY`) may be used for narration without a question.

### Gaps
- `extension.ts`, `plan/render.mjs` and `mcp/server.mjs` were not audited line by line.
- Transitive dependencies were not audited.

## 4. Host coverage, package use and reception

### Takeaway
README covers all four Harness hosts by copying the skill folder; only Claude Code and Pi have packaged installs. Reception is large by stars, with little independent review.

### Cited Findings
- **Hosts**: Claude Code (marketplace plugin), Codex (`~/.codex/skills/`), OpenCode (`~/.config/opencode/skill/`, labelled "observed"), Antigravity CLI (`~/.gemini/antigravity-cli/skills/` or `.agents/skills/`). — [README](https://github.com/nicobailon/visual-explainer/blob/916b212/README.md)
- **Write surface**: pages, `.src.html` and `.sheet.png` go to `~/.agents/diagrams/` (unreleased) or a chosen path; optional `.claude/visual-explainer.local.md` and `visual-explainer.config.md` hold preferences. — [README](https://github.com/nicobailon/visual-explainer/blob/916b212/README.md)
- **Adoption** (2026-12-26): 11,936 stars, 735 forks, 39 watchers ([API](https://api.github.com/repos/nicobailon/visual-explainer)); 3,815 npm downloads 2026-11-25 to 2026-12-24 ([npm downloads](https://api.npmjs.org/downloads/point/last-month/visual-explainer)); about 1.1K skills.sh installs ([skills.sh](https://skills.sh/nicobailon/visual-explainer/visual-explainer)).
- **Reception**: Hacker News submission of 2026-03-02 got 2 points and no comments. — [HN](https://news.ycombinator.com/item?id=47215023)

### Inferences
- Inference: stars show interest, not measured quality.

### Gaps
- No independent hands-on or critical review was found (one web search plus HN search).
- Session-start context load on each host was not measured.
