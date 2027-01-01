# Anatomy (wheresryan22/anatomy): maturity and health

Read 2026-12-26, commit `1482e84` (2026-10-18). Sources: [repo API][api], [releases][rel], [issues API][iss], [issues page][isw], [PRs][prs], [CI runs][ci], [advisories][adv], [README][rd], [publish.mjs][pub], [session.mjs][ses], [gallery][gal]. Commit counts come from the local clone. The GitHub API began answering 403 (rate limit) partway; later GitHub data is from web pages or a shallow `git clone`.

[api]: https://api.github.com/repos/wheresryan22/anatomy
[rel]: https://api.github.com/repos/wheresryan22/anatomy/releases
[iss]: https://api.github.com/repos/wheresryan22/anatomy/issues?state=all&per_page=100
[isw]: https://github.com/wheresryan22/anatomy/issues
[prs]: https://github.com/wheresryan22/anatomy/pulls
[ci]: https://github.com/wheresryan22/anatomy/actions/workflows/ci.yml?query=branch%3Amain
[adv]: https://api.github.com/repos/wheresryan22/anatomy/security-advisories
[rd]: https://github.com/wheresryan22/anatomy/blob/1482e84/README.md
[pub]: https://github.com/wheresryan22/anatomy/blob/1482e84/scripts/publish.mjs
[ses]: https://github.com/wheresryan22/anatomy/blob/1482e84/scripts/session.mjs
[gal]: https://github.com/wheresryan22/anatomy-community

## 1. Age, activity, maintainers, releases

### Takeaway
The project is very young (79 days) and had one short burst of work. The last commit on main is 2026-10-18, 69 days ago. It is in practice a one-maintainer project with a growing unmerged queue.

### Cited Findings
- **Age**: repo created 2026-10-08; last push 2026-10-18; not archived; default branch main. — [API][api]
- **Private history**: developed privately as `isometric-objects` before 2026-10-08, without releases. — [CHANGELOG](https://github.com/wheresryan22/anatomy/blob/1482e84/CHANGELOG.md)
- **Commits**: 153 up to 2026-10-18. Owner 91, rudycelekli 41, aakash-kharb 8, 9 others 1 to 3. — [contributors](https://api.github.com/repos/wheresryan22/anatomy/contributors) (2026-12-26)
- **Queue**: 19 open issues, 57 open PRs, 77 closed PRs (2026-12-26). Newest open items are from 2026-12-10. No commit on main since 2026-10-18. — [issues][isw], [PRs][prs]
- **v1.0.0**: 2026-10-10. First release: skill, kit, 8 references, headless Chrome checks, 8 examples. `anatomy.zip` 2.88 MB, 252 downloads (2026-12-26). — [releases][rel]
- **v1.1.0**: 2026-10-12. Gallery publishing, time and token recording, OpenCode and Codex support, 38 fixes. `anatomy.zip` 2.97 MB, 5,214 downloads (2026-12-26). — [releases][rel]
- **Unreleased on main**: PDF printing, Antigravity and MiniMax Code support, many audit and Windows fixes. A release install misses them. — [CHANGELOG](https://github.com/wheresryan22/anatomy/blob/1482e84/CHANGELOG.md)
- **Support policy**: "Only the latest commit on `main` is supported." — [SECURITY.md](https://github.com/wheresryan22/anatomy/blob/1482e84/SECURITY.md)

### Inferences
- Inference: pin a commit, not v1.1.0. Expect to carry local fixes, because open PRs are not being merged.

### Gaps
- Why work stopped is not known. No maintainer statement was found. Issue comments after 2026-10-18 were not all read.

## 2. Tests, CI, evals

### Takeaway
Script and audit code is well tested for its age, but CI runs on macOS only. The five evals are prose rubrics with no runner and no published result.

### Cited Findings
- **Tests**: 45 `scripts/*.test.mjs` files at 1482e84. — [scripts](https://github.com/wheresryan22/anatomy/tree/1482e84/scripts)
- **CI**: one job on `macos-latest`, Node 22: regression tests, rebuild of 7 examples, check that committed pages are unchanged. No Windows or Linux job. Test-only packages react, react-dom, typescript, esbuild are pinned. — [ci.yml](https://github.com/wheresryan22/anatomy/blob/1482e84/.github/workflows/ci.yml)
- **Status**: the run for 1482e84 passed (2026-10-18). Runs on main failed on 2026-10-12 and 2026-10-13. A PR run failed on 2026-10-26. — [CI runs][ci]
- **Evals**: 5 cases (token bucket, connection pool, CDN cache, Bunsen burner, espresso machine), each a long expected-output text. No graders, baseline or results file. — [evals.json](https://github.com/wheresryan22/anatomy/blob/1482e84/evals/evals.json)

### Inferences
- Inference: nothing shows that a figure made with the skill teaches better, or is made reliably across models.

### Gaps
- Tests were not run (read-only study). Windows pass rate is unknown; PR #152 says the startup test cannot run on Windows.

## 3. Problems reported: quality, tokens, time, Windows

### Takeaway
The main costs are time and tokens. Contributor records show a median of about 30 minutes and 360k tokens per figure, with a long tail. Windows works for builds but has open defects in the check and print scripts.

### Cited Findings
- **Instruction size**: `SKILL.md` is 33.6 KB; `SKILL.md` plus `references/*.md` is 344 KB (measured on the clone). A third party counted about 7,800 tokens for the entry file and 81,100 more for eight references, with an OpenAI tokenizer (2026-11-30). — [wavect](https://wavect.io/blog/anatomy-claude-code-interactive-svg/)
- **Recorded time and tokens (self-reported by gallery authors)**: from `figure.json` of 56 figures at gallery head 2026-10-20: minutes present in 16, range 3 to 187, median 29.5; tokens present in 13, range 44k to 896k, median 360k. Mixed agents and models. The tool excludes cache reads and idle gaps over 10 minutes, so billed usage is higher. — [gallery][gal], [session.mjs][ses]
- **README (self-reported)**: "It is slow on purpose." A figure takes a long session. The Raptor build takes a few minutes; a full 3D orbit audit takes 15 to 20 minutes for 30 parts. — [README][rd]
- **Sizing (self-reported)**: Figure "often well under an hour", Hero 2 to 4 hours, Epic 6 hours or more. — [SKILL.md](https://github.com/wheresryan22/anatomy/blob/1482e84/SKILL.md)
- **Estimate bug**: #41 (closed 2026-10-12): quoted 30 to 90 minutes, took under 10 (Sonnet 5.5, high). The maintainer warned that some renders can take "48+ hours" and burn tokens. — [#41](https://github.com/wheresryan22/anatomy/issues/41)
- **Audit can pass a wrong picture**: #128 (open, 2026-10-19): thin tubes get no depth order and `--audit` still says passed. The workaround costs about 6x time. — [#128](https://github.com/wheresryan22/anatomy/issues/128)
- **Other open quality bugs**: #133 line check verdict changes with figure size (2026-10-19); #142 reduced motion does not stop running animations (2026-10-23); #158 orbit audit fails long horizontal hinges (2026-12-10). — [issues][isw]
- **Instruction bloat**: #148 asks to condense SKILL.md sections that repeat the references (2026-11-05, open). — [#148](https://github.com/wheresryan22/anatomy/issues/148)
- **Windows, fixed**: #50 (elevated terminal) and #75 (Chrome, Playwright, Edge paths) merged 2026-10-12 to 10-15. — [PR search](https://github.com/wheresryan22/anatomy/pulls?q=is%3Apr+windows)
- **Windows, open**: #150 `print.mjs` misses the Windows Playwright cache (2026-11-11); #152 Chrome profile cleanup error and startup test (2026-11-14); #76 (2026-10-15). #147 leftover Chrome processes (2026-11-01, not Windows-only). No issue (as opposed to PR) matches "windows". — [PR search](https://github.com/wheresryan22/anatomy/pulls?q=is%3Apr+windows)
- **Codex**: its sandbox may stop Chrome; the figure builds but the checks fail. — [README][rd]
- **Requirements**: Node 20.10+, Chrome or Chromium for checks. No API keys, nothing to `npm install` (self-reported; matches the absence of package.json). — [README][rd]

### Inferences
- Inference: one Figure costs several hundred thousand non-cached tokens. It suits a deliberate request, not routine explanations.
- Inference: the description ("explanatory diagram or figure for docs ... even if they never say isometric") is broad and may trigger on ordinary diagram requests.

### Gaps
- No independent benchmark of quality, time or tokens. No dollar cost per figure was computed.
- Not all 134 PRs and their comments were read; issue bodies were sampled.

## 4. License, security, supply chain, publish.mjs

### Takeaway
MIT, no published advisories, no runtime dependencies. Only `publish.mjs --submit` sends data out. It also reads local Claude Code session logs and changes git setup.

### Cited Findings
- **License**: MIT, copyright 2026 Ryan. — [LICENSE](https://github.com/wheresryan22/anatomy/blob/1482e84/LICENSE)
- **Advisories**: none (2026-12-26). Private reporting is described in SECURITY.md. — [advisories][adv]
- **Script risk (self-declared)**: checkers run headless Chrome with `--allow-file-access-from-files`; `drive.mjs` runs JavaScript passed to it; use trusted pages only. Linux adds `--no-sandbox`. — [SECURITY.md](https://github.com/wheresryan22/anatomy/blob/1482e84/SECURITY.md), [drive.mjs](https://github.com/wheresryan22/anatomy/blob/1482e84/scripts/drive.mjs)
- **Network**: a grep of kit and scripts found `fetch`/`WebSocket` only to 127.0.0.1 (Chrome debugging), and only w3.org URLs in kit and built example pages (local grep, 2026-12-26). — [clone](https://github.com/wheresryan22/anatomy/tree/1482e84)
- **publish.mjs without --submit**: copies figure source into a local gallery clone, links the skill as `.skill` (junction on Windows), runs the figure's build script, takes a preview. Nothing is pushed. — [publish.mjs][pub]
- **publish.mjs --submit**: needs a signed-in `gh`; may fork `anatomy-community`; runs `gh auth setup-git` (edits the user's git credential config); commits one folder; force-pushes branch `figure/<id>`; opens a PR. It asks y/N unless `--yes`. — [publish.mjs][pub]
- **What leaves the machine**: source files of the figure folder (by extension, including .md, .txt, .json), the prompt (also the PR body), title, GitHub user name, agent, model, minutes, tokens, date, license, tags. The gallery is public. — [publish.mjs][pub]
- **Session logs**: in Claude Code, `session.mjs` reads `~/.claude/projects/**/<session id>.jsonl` to sum time and tokens. Only the two numbers go into `figure.json`. `--no-session` turns it off. — [session.mjs][ses]
- **Supply chain**: install is `npx skills add wheresryan22/anatomy` (third-party CLI, takes the repo head), a release zip, or a git clone. No signature or checksum was seen. A community PR proposes a plugin manifest (#143). — [README][rd]

### Inferences
- Inference: for this Harness, vendor a pinned commit and remove or block `publish.mjs` and `references/publish.md`, so no prompt can leave by accident.
- Inference: `npx skills add` can pull unreviewed later commits and many example files (about 41 MB clone with history; 12.3 MB install per wavect).

### Gaps
- No third-party security audit was found. #157 (2026-12-10) only proposes a scan.

## 5. Reception

### Takeaway
Attention is very high for a 79-day repo. Independent evidence of quality in use is thin.

### Cited Findings
- **GitHub**: 33,131 stars, 2,836 forks, 86 watchers (2026-12-26). — [API][api]
- **Gallery**: 120 stars, 56 figure.json files (head 2026-10-20). Three are the skill's own examples by name (dial-indicator, raptor-engine, ripple-tank). — [gallery][gal]
- **Derivatives**: `isometric-motion` is a copy (last commit 2026-12-24); `iso-explainer` bundles the kit (2026-12-03). — [dzhng](https://github.com/dzhng/skills/blob/main/skills/graphics/isometric-motion/SKILL.md), [iso-explainer](https://github.com/actus7/iso-explainer)
- **Press**: blog write-ups exist; the one read did not run the skill. — [wavect](https://wavect.io/blog/anatomy-claude-code-interactive-svg/)

### Inferences
- Inference: stars show interest, not fitness. The gallery's size is small beside them.

### Gaps
- No Hacker News or Reddit thread was found in one search. Star growth over time was not checked.
