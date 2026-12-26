# teach (mattpocock/skills): maturity

Read 2026-12-26. Commit 688f28b (2026-12-23), plugin 1.3.2. Sources: local clone, [GitHub API][api], issue pages, [skills.sh][sh], [docs page][doc], [Claude Code docs][cc].

[api]: https://api.github.com/repos/mattpocock/skills
[sh]: https://skills.sh/mattpocock/skills/teach
[doc]: https://github.com/mattpocock/skills/blob/688f28b/docs/productivity/teach.md
[cc]: https://code.claude.com/docs/en/plugins/loading.md
[sk]: https://github.com/mattpocock/skills/blob/688f28b/skills/productivity/teach/SKILL.md
[log]: https://github.com/mattpocock/skills/commits/688f28b/skills/productivity/teach

## 1. Age, activity, maintainers, releases

### Takeaway
The skill is seven months old and still maintained. One person maintains it. The latest fix is merged but not released.

### Cited Findings
- **Age**: `/teach` was added 2026-05-27 (fadf11d), and was last changed 2026-12-14 (6227b3e). — [history][log]
- **Repo**: created 2026-02-03, pushed 2026-12-23, 357,531 stars, 30,261 forks, 238 open issues and PRs, not archived (read 2026-12-26). — [API][api]
- **Maintainer**: of the commits in the clone, 566 are by Matt Pocock; the API lists him 566, `claude` 15, bots and others under 10 each (2026-12-26). — [contributors](https://api.github.com/repos/mattpocock/skills/contributors)
- **Releases**: v1.0.1 (2026-06-17) to v1.3.2 (2026-10-29). 72 commits sit on main after the 1.3.2 version commit d1478fc. The teach citation fix is still a pending changeset. — [releases](https://github.com/mattpocock/skills/releases), [changeset](https://github.com/mattpocock/skills/blob/688f28b/.changeset/teach-cite-opened.md)
- **Change since 2026-10**: workspace paths and quiz position (ad5400b, 2026-10-07), orphan file removed (2026-12-06), "Only cite URLs you have opened this session" (2026-12-14). — [history][log]
- **Policy**: issues need an observed failure and must fit the philosophy; config options are rejected. Issue triage comments are marked AI-generated. — [SCOPE.md](https://github.com/mattpocock/skills/blob/688f28b/SCOPE.md), [#864](https://github.com/mattpocock/skills/issues/864)
- **Size**: one SKILL.md and three format files. No script, no shipped asset or quiz component. — [folder](https://github.com/mattpocock/skills/tree/688f28b/skills/productivity/teach)

### Inferences
- Inference: single-maintainer risk is real, but the skill is small plain Markdown and easy to fork.

### Gaps
- Stars and installs measure the whole repo or the installer, not teach quality.

## 2. Tests and evals

### Takeaway
No test or eval covers teach behavior. CI only checks SKILL.md frontmatter.

### Cited Findings
- **CI**: `check.yml` runs `npm run check-frontmatter` only. A search of the clone for test or eval files found only `skills/engineering/tdd/tests.md`, which is skill text. — [check.yml](https://github.com/mattpocock/skills/blob/688f28b/.github/workflows/check.yml)
- **Outside measurement**: the docs page says a contributor's instruction-only position fix still put the correct answer in slot A 33 of 33 times over nine lessons (#335). This was not re-run here. — [docs page][doc], [#985 comment](https://github.com/mattpocock/skills/issues/985)

### Inferences
- Inference: every wording rule in teach is unverified unless the User tests it.

### Gaps
- #335 itself did not load; the figure is read from the docs page and a #985 comment.

## 3. Real problems reported in use (issues and PRs)

### Takeaway
The main open problems are quiz bias and broken quiz scripts, few citations, unrendered layout, and abstract language. Several design gaps were closed as "not planned". The docs page also says there is no review scheduling.

### Cited Findings (state read 2026-12-26)
- **#985 open (2026-08-27)**: correct answer was option 1 in every quiz over 6 lessons (Claude Code, Sonnet 5). SKILL.md has asked for varied position since 2026-10-07; the issue stays open and the docs page still says "still unfixed". — [#985](https://github.com/mattpocock/skills/issues/985), [docs][doc]
- **#1058 open (2026-09-08)**: lessons omit the `quiz.js` script tag, so quizzes do not respond; triage cites 17 of 17 lessons. Fix PR #1223 open. — [#1058](https://github.com/mattpocock/skills/issues/1058), [#1223](https://github.com/mattpocock/skills/pull/1223)
- **#960 open (2026-08-26)**: a 16 KB lesson had two outbound links; three of four sections had none. — [#960](https://github.com/mattpocock/skills/issues/960)
- **#1109 open (2026-09-23)**: the agent never renders the lesson, so layout bugs reach the learner. — [#1109](https://github.com/mattpocock/skills/issues/1109)
- **#1634 open (2026-12-19)**: Safari 27.3 opening a lesson by `file://` could not load `../assets/` CSS (Pi host). — [#1634](https://github.com/mattpocock/skills/issues/1634)
- **#864 open (2026-08-14)**: lesson language is abstract or "agent-y". — [#864](https://github.com/mattpocock/skills/issues/864)
- **#1599 closed, fixed 2026-12-14**: dead or blocked URLs and invented anchors recalled from training. — [#1599](https://github.com/mattpocock/skills/issues/1599)
- **#1564 closed not planned (2026-12-07)**: learner scored 5/5 by elimination, then missed a typed answer. — [#1564](https://github.com/mattpocock/skills/issues/1564)
- **#1392 closed not planned**: score shown without saying which answer was wrong. — [#1392](https://github.com/mattpocock/skills/issues/1392)
- **#1449 closed not planned (2026-12-13)**: no graduation; one course reached 11 lessons, 21 learning records, 48 KB NOTES.md. — [#1449](https://github.com/mattpocock/skills/issues/1449)
- **#668 closed not planned**: a new session in the folder does not know earlier sessions unless teach is invoked again. — [#668](https://github.com/mattpocock/skills/issues/668)
- **No assessment, no review scheduling, no exit rule**: stated by the author's own docs. Docs also report one user getting made-up Rubik's cube sequences. — [docs][doc]
- **Fixed**: answer-length tell (#316), workspace written into the skill folder (#377). — [#316](https://github.com/mattpocock/skills/issues/316), [#377](https://github.com/mattpocock/skills/issues/377)
- **Invocation**: `disable-model-invocation: true` plus Codex `allow_implicit_invocation: false`, so only the User starts it. OpenCode documents support for `disable-model-invocation`. — [SKILL.md][sk], [openai.yaml](https://github.com/mattpocock/skills/blob/688f28b/skills/productivity/teach/agents/openai.yaml), [OpenCode docs](https://opencode.ai/docs/skills/)
- **Invocation reports**: #1055 (skill not visible to users in Claude Code) and #360 (Codex rejects frontmatter keys) are both closed not planned. Their bodies were not read. — [#1055](https://github.com/mattpocock/skills/issues/1055), [#360](https://github.com/mattpocock/skills/issues/360)

### Inferences
- Inference: the docs page lags SKILL.md on quiz position.
- Inference: teach has no language rule. Vietnamese output depends on the model and the User's prompt.

### Gaps
- Antigravity handling of `disable-model-invocation` not checked. No Vietnamese-use report searched in issue bodies.
- API rate limit stopped full reads of some issues.

## 4. License, security, supply chain

### Takeaway
MIT, and no published advisory. The risk is prompt injection from web pages the skill must read, plus two update channels that differ in freshness.

### Cited Findings
- **License**: MIT, Copyright 2026 Matt Pocock. — [LICENSE](https://github.com/mattpocock/skills/blob/688f28b/LICENSE)
- **Advisories**: the security-advisories API returned HTTP 200 with an empty list (2026-12-26). — [advisories](https://api.github.com/repos/mattpocock/skills/security-advisories)
- **Audits (2026-12-26 read)**: Gen Agent Trust Hub pass, Socket pass, Snyk warn. — [skills.sh][sh]
- **Snyk W011, medium, 2026-12-22**: the workflow fetches third-party pages, so indirect prompt injection is possible; risk score 0.10. — [Snyk audit](https://skills.sh/mattpocock/skills/teach/security/snyk)
- **Telemetry**: `skills` CLI sends anonymous telemetry; `DISABLE_TELEMETRY=1` or `DO_NOT_TRACK=1` turns it off. `skills update` moves to a newer commit. — [skills CLI README](https://github.com/vercel-labs/skills)
- **Claude official marketplace**: `claude-plugins-official` has auto-update on by default; `DISABLE_AUTOUPDATER=1` turns it off. — [discover plugins](https://code.claude.com/docs/en/discover-plugins), [loading][cc]
- **Pinned and stale**: that marketplace pins mattpocock-skills to sha 49dd158 (2026-10-09). Its teach lacks the "Only cite URLs" line. — [marketplace.json](https://github.com/anthropics/claude-plugins-official/blob/main/.claude-plugin/marketplace.json)
- **Other channels**: the README says a plugin updates itself, skills.sh copies editable files updated by hand, and VS Code updates daily. The `mattpocock/skills` marketplace is third-party, so auto-update is off by default in Claude Code. — [README](https://github.com/mattpocock/skills/blob/688f28b/README.md), [loading][cc]
- **Plugin scope**: the plugin installs 27 skills, not teach alone. — [plugin.json](https://github.com/mattpocock/skills/blob/688f28b/.claude-plugin/plugin.json)

### Inferences
- Inference: for this Harness, copying the pinned teach folder is safer than the plugin. It avoids 26 extra skills and silent updates.
- Inference: the skill tells the agent to open lessons with a CLI command and writes many files in the current directory. It should run in a dedicated folder.

### Gaps
- What the `skills` telemetry fields contain was not read.

## 5. User reception

### Takeaway
Adoption is high by installer counts. Independent hands-on evidence for teach is thin.

### Cited Findings
- **Installs**: 1.1M, first seen 2026-05-27 (read 2026-12-26). Installer telemetry, not verified use. — [skills.sh][sh]
- **Rough Works trial (2026-12-17)**: one lesson made seven files; slow start; suits multi-session topics; no prior-knowledge check or review schedule; verdict positive for such topics. It also built a shuffling quiz component and found a real publishing bug. — [Rough Works](https://roughworks.ca/blog/matt-pocock-teach-skill/)
- **Author (2026-06-11)**: self-reported positive use. — [X](https://x.com/mattpocockuk/status/2065068530387591319)
- **Article**: aihero page (updated 2026-08-24) lists the same limits as the docs. — [aihero](https://www.aihero.dev/skills-teach)
- **Wider repo review**: mixed, not teach-specific. — [Scott Logic, 2026-10-19](https://blog.scottlogic.com/2026/10/19/an-honest-review-of-matt-pococks-skills.html)

### Inferences
- Inference: no source measures learning gain from teach.

### Gaps
- One web search found no Reddit or Hacker News thread about teach itself.
