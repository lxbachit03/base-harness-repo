# Visual Explainer: full trial

Run 2026-12-26 at `916b212`, unmodified, with its npm packages, on Windows 11. Pages were made by Claude Code subagents (`opus` alias); the coordinator viewed the outputs.

## Takeaway
All ten commands, the video renderer and the MCP server work. The PPTX export loses every drawing. The copy in this Harness cannot run PPTX, MCP, video or the visual check, because its packages and `package.json` are absent.

## Cited Findings

| Feature | State | Evidence |
| :--- | :--- | :--- |
| Install by `skills` CLI, four hosts | ran | exit 0, 1.3 MB, no packages included |
| Claude plugin | ran | isolated config; 11 skills, about 361 always-on tokens (host's own figure) |
| generate-web-diagram | ran | 3 renders, 1.2 min; first two stopped on real label faults |
| state-machine | ran | 10 states; 1 of 3 proposed rules breaks in 7 events; 2.8 min |
| diff-review | ran | commit 8502630; 0.4 min |
| fact-check | ran | 27 verified, 3 corrected, 1 unsupported (agent's count) |
| compare, project-recap | ran | exit 0; recap covers 43 commits |
| generate-visual-plan, plan-review | ran | 7 claims, 3 decisions; review verdict "revise" |
| Comments, `<ve-ask>` | ran | own script and `scripts/check-ask.mjs` exit 0; clipboard stubbed |
| Slides | ran | 6 slides; check missed a 24 px cut at 1280x600 |
| PPTX | ran, poor | opened in PowerPoint 16 read-only: 6 slides, no picture, dark theme, English panel on 3 slides, `<code>` tags visible |
| Video | ran after fix | 30.2 s, 1920x1080, 30 fps, 5.1 MB, silent, captions; needs `ffprobe`, undocumented |
| MCP | ran | 2 tools (schema 3,439 characters), 10 prompts, 22 resources; path escapes rejected |
| Glimpse viewer | ran after build | postinstall blocked by npm; built with `dotnet publish`; ready in 1,981 ms, closed |
| Voice | not run | needs a paid API key |
| Pi, live-app tutorial | not run | no Pi here; no sample app |
| Codex, OpenCode, Antigravity | not run | the User limited runs to Claude Code |

**Upstream checks on Windows.** kit, ask and figures pass. `check:versions` fails on the git symlink. `check:machine` fails 4 cases on an LF clone, all printed absolute Windows paths.

**Copy in this Harness** (`visual-explainer-original`, run from the repository root):
- `pptx/export.mjs`: `Cannot find package 'node-html-parser'`.
- `mcp/server.mjs`: `Cannot find package '@modelcontextprotocol/server'`; with packages present, `ENOENT ... .claude/package.json` (line 18 reads two folders up).
- `video/render.mjs`: `playwright-core is not installed`.
- `kit/render.mjs`: writes the page, prints `Visual check skipped`, exit 0. The adapted copy behaves the same.

**Fix tried in the trial clone.** Add upstream `package.json` to the skill folder, read it from `skillDir` on line 18, install packages. MCP then answers all calls. `npm install` with peers: 27 s, 195 MB. Runtime packages plus `playwright-core` only: 7 s, 45 MB; visual check and PPTX then work.

**Adapted copy, same two tasks.** Same layout family. No network request. Two dead references (`references/style-guide.md:42`, `commands/generate-web-diagram.md:8`). Fonts named in CSS are not bundled.

**Network.** Pages of the original request only `fonts.googleapis.com` and `fonts.gstatic.com`. Printing to PDF shows the full page; a plain full-page screenshot leaves unseen sections blank.

## Inferences
- One run per task cannot rank the content of the two copies.

## Gaps
- Offline display of the original, voice, real clipboard, other hosts.
