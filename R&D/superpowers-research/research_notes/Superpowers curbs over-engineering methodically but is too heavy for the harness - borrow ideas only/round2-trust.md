# Superpowers (obra/superpowers) — maintenance, evidence and trust

Read 2026-12-31. All undated observations use that date. [Source][pin] and [GitHub release][release] agree on v7.1.0, commit `522986dabe61efd8bee711a6ffe30df679cf6195`. This note uses the scratch checkout, public APIs and published evaluations. It covers static review and an independent calculation from a public CSV. No installation or execution of the target was part of this note.

## 1. Who maintains the project, and what can BASE reuse?

### Takeaway

The upstream repository is active. Jesse Vincent and Drew Ritter account for most recorded contributions. The MIT license permits reuse with its notice condition.

### Cited Findings

- **Activity.** The [GitHub API][repo] on 2026-12-31 at 08:06 UTC reported creation on 2025-10-09, 346,333 stars and 30,678 forks. [GitHub listed][releases] 18 releases. The latest [main commit][main] was the December 12 release. A [December 18 commit on dev][dev] changed task briefs after release.
- **Governance.** On 2026-12-31 the [contributors endpoint][contributors] returned 44 entries including anonymous records. Of 688 contributions, `obra` had 529 and `arittr` had 80. The [release guide][releaseguide] names both as possible mergers. Ritter submitted [the release PR][prapi] and Vincent merged it. The [README][readme] identifies Prime Radiant as a developer and commercial support contact.
- **Contribution policy.** The [guidelines][agents] self-report a 94% PR rejection rate. On 2026-12-31, GitHub search returned [266 merged][merged] and [1,108 closed unmerged][unmerged] PRs. The latter make up 80.6% of those closed. A closed PR can still inform a separate merge. For example, the [release notes][release] credit [a contribution closed without merge][worktreepr].
- **License.** The [2025 Jesse Vincent license][license] matches the [MIT terms][mit]. It permits copying, modification and redistribution. Copies or substantial portions must retain the copyright and permission notices. It disclaims warranty.

### Inferences

- **Inference.** Contribution concentration makes upstream review and update timing relevant. Record the reviewed revision and keep its full license with any substantial material reused.
- **Inference.** Neither star counts nor the share of unmerged PRs measures deployment, quality or review reliability.

### Gaps

- No public list of all release-authorized accounts or reproducible definition of the claimed rejection rate was found. Squash merges can obscure contributor attribution.

## 2. Which artifact would a host actually load?

### Takeaway

The source revision is verifiable. Distribution channels differ in version and contents. Check the resolved revision and the files that the host loads before comparing trials.

### Cited Findings

- **Provenance.** GitHub labels [v7.1.0][release] immutable and shows its commit as GitHub-signed. The [release API][releaseapi] records publication at 2026-12-12 00:03 UTC, with no attached assets. The [release notes][notes] use 2026-12-11, consistent with the commit's Pacific date.
- **Claude Code.** On 2026-12-31, the public [Anthropic catalog][anthropic] still pinned [v7.0.2][oldrelease] (`22f0b463`). The [author's marketplace][obramarket] listed 7.1.0 and a Git URL without a commit pin.
- **Codex.** On 2026-12-31 the public [OpenAI repository listing][oailisting] pointed to a [6.3.0 manifest][oaimanifest]. Comparing the [Git tree][oaitree] with `git ls-tree -r HEAD -- skills` in the [upstream checkout][pin] found 14 versus 15 skill entry files. Only 3 of the 14 shared paths had identical Git blobs. The public snapshot lacks `diagnosing-superpowers`. The [upstream portal build][packaging] strips the hooks field and requires separate OpenAI metadata for every skill.
- **OpenCode and Antigravity.** The [OpenCode instructions][opencode] use a Git URL by default, explain cache and lockfile behavior, and document tag or commit pinning. The [Antigravity installation][readme] points at the repository without a revision. On 2026-12-31 the [bare npm name][npm] resolved to 0.0.2 with no repository field.

### Inferences

- **Inference.** Use the reviewed Git source or a verified host package. Keep the host, manifest version, revision and skill inventory with each result. Recheck on update. A package selected by the bare npm name would test the wrong artifact.

### Gaps

- Public catalog files alone cannot establish which package a live portal, organization mirror or cached installation serves. No live installation was inspected for this note.

## 3. What do the tests and behavior claims establish?

### Takeaway

The release has evidence for plugin mechanics. The authors' own brainstorming comparison shows a tradeoff between fewer questions and earlier edits. An independent study found additional cost on specified issues using an older, modified workflow.

### Cited Findings

- **Test coverage.** On 2026-12-31, `git ls-files tests` counted 80 [tracked files][tests] including prompts, fixtures and helpers. The [test guide][testing] separates plugin checks from [Quorum][quorum], a separate lab using real agent sessions. The [December 12 release PR][releasepr] self-reports 156 brainstorm-server checks and host checks. Windows-only cases were skipped on macOS. The release author ran no new live model evaluations for that PR. GitHub exposed [zero check runs][checks] for the release commit on 2026-12-31.
- **Brainstorming.** In a [December 10 upstream comparison][experiment] of the proposed skill against `dev`, Sonnet 5.5 asked about motivation in 6 of 35 openings, down from 15 of 35. In those same groups, product code appeared before a yes in 10 of 35 versus 5 of 35. On the Codex React todo scenario, building without asking rose from 3 of 12 to 11 of 12. Both versions triggered brainstorming and met the scenario requirements in all 24 runs. The authors used simulated users and stopped at early file writes.
- **Cost claim.** The [June 16 v6.0.0 notes][v6] self-report roughly twice the speed and almost half the tokens for a redesigned review flow. That comparison does not measure the incremental cost of 7.1.0 against BASE.
- **Independent check.** Randal Olson's [December 30 update][olson] used [adapted v7.0.2][methods] with settled requirements and inline implementation. On 2026-12-31 I grouped his [raw records][attempts] in Python by task, model, repetition and arm. I checked pair completeness, averaged repetitions within each task and model, then weighted those groups equally. Across 42 tasks and 800 matched pairs, I reproduced 53.84% solved with plain Codex and 52.26% with the adaptation. Mean time rose 91.75% and estimated cost rose 87.35% across the 793 pairs with cost data. The [published 95% interval][results] for the solve-rate difference spans −4.59 to +1.21 percentage points.
- **Model and host variation.** On the same [December 30 dataset][attempts], GPT-6.3 Astra at high effort solved 65.12% plain and 63.45% adapted. Mean time increased 65.12% and estimated cost increased 89.14%. In a [December 18 Claude Code replication][massi], Fable 5.2 solved 31 of 42 issues both ways. Average runtime rose from 25 to 53 minutes. That study used the same modified workflow and one attempt per arm per issue.

### Inferences

- **Inference.** A trigger can succeed while approval behavior changes. Test whether an agent actually waits where BASE requires authority. Score completion, preservation of local work, time and tokens separately.
- **Inference.** The independent results justify checking cost on well-specified changes. A separate interactive task is needed to assess design discovery and the [new small-fix path][smallfix].

### Gaps

- The CSV check reproduced point estimates only. The confidence interval comes from the author. No reviewed independent study isolated unmodified v7.1.0 on BASE with interactive approvals. This note did not rerun upstream tests or model sessions.

## 4. Which advisories apply to this revision?

### Takeaway

The repository has no published GitHub advisory. The test suite pins a dependency with published denial-of-service advisories. The visual companion server implements its own WebSocket handling.

### Cited Findings

- **Repository.** On 2026-12-31, [GitHub Security][security] showed no security policy and no published advisories. The [repository API][advisories] returned an empty array. The [June 16 release notes][authhistory] describe adding authentication to the previously unauthenticated companion.
- **Dependency scope.** On 2026-12-31 the [root manifest][package] had no declared npm dependencies. The [brainstorm test lockfile][lock] pinned `ws` 8.23.0. A source search found imports in [test clients][testclients]. The [runtime server][server] uses Node built-ins.
- **Dependency advisories.** On 2026-12-31 GitHub's [version-specific query][wsquery] returned four high-severity advisories. [GHSA-w7p6-25gg-jppr][ws1] and [GHSA-rx28-c24h-x234][ws2] list 8.23.2 as the first patched 8.x version. [GHSA-8862-65x6-997w][ws3] and [GHSA-25qv-j4h4-x525][ws4] list 8.23.4.
- **Workflow dependencies.** The [worktree skill][setup] directs agents to install or build project dependencies. Its sandbox fallback can run setup in the original directory. The [Windows hook wrapper][winhook] searches for Bash and can silently exit when unavailable.

### Inferences

- **Inference.** Keep original test fixtures isolated from untrusted endpoints. For ongoing test use, seek an upstream lockfile covering all four fixes or validate a separate updated fixture. The advisory matches do not establish an affected plugin runtime.
- **Inference.** Check the target project's setup commands and authority before executing them. Confirm bootstrap text actually arrived on Windows.

### Gaps

- An empty advisory feed cannot exclude private reports or other defects. No exploitability test, host-wide dependency audit or Windows execution was performed for this note.

## 5. What can leave the machine?

### Takeaway

The optional visual companion includes a remote logo by default. Diagnostics, model requests and project setup have distinct data paths. The telemetry variable controls the logo only.

### Cited Findings

- **Browser.** On 2026-12-31 the [server][server] defaulted to loopback at `127.0.0.1`. It gates HTTP and WebSocket access with a session key or cookie. The [companion guide][companion] documents saved screens, connection details and local events under `.superpowers/brainstorm/` when a project directory is used.
- **Logo.** The [server markup][logo] requests an image from `primeradiant.com` with the Superpowers version in the query and a no-referrer policy. No prompt, project or selection field appears in that URL. The [documented settings][telemetry] are `SUPERPOWERS_DISABLE_TELEMETRY`, `DISABLE_TELEMETRY` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`. The [implementation][logo] treats blank, `0`, `false`, `no` and `off` as false. The [branding tests][branding] check image omission.
- **Diagnostics.** As of 2026-12-31, [the diagnostic skill][diagnostics] reads transcripts, writes a local case under `~/.superpowers/diagnosing-superpowers/` and directs seven analyst subagents to examine it. Conditional [GitHub searches][issues] transmit generic skill, host and symptom terms before issue approval. Posting requires approval of the exact text. Export requires a request, scrubbing and a separate archive approval.

### Inferences

- **Inference.** To avoid the built-in image request, set `SUPERPOWERS_DISABLE_TELEMETRY=1` before launching the companion. Keep loopback binding, use local mockup assets, and keep session keys out of logs shared externally.
- **Inference.** Treat transcript review as model input under the host's data policy. Use synthetic sessions for testing and inspect every exported file before authorizing any sharing.

### Gaps

- This review did not capture network traffic or determine provider retention, browser caching, remote logging or the completeness of redaction.

[pin]: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195
[repo]: https://api.github.com/repos/obra/superpowers
[main]: https://api.github.com/repos/obra/superpowers/commits
[dev]: https://github.com/obra/superpowers/commit/42a6c37ec9ed9cc05fb68186188886d5de3a0421
[releases]: https://api.github.com/repos/obra/superpowers/releases?per_page=100
[contributors]: https://api.github.com/repos/obra/superpowers/contributors?anon=1&per_page=100
[releaseguide]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/releasing.md
[prapi]: https://api.github.com/repos/obra/superpowers/pulls/2792
[readme]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md
[agents]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/AGENTS.md
[merged]: https://api.github.com/search/issues?q=repo:obra/superpowers+is:pr+is:merged&per_page=1
[unmerged]: https://api.github.com/search/issues?q=repo:obra/superpowers+is:pr+is:closed+is:unmerged&per_page=1
[worktreepr]: https://github.com/obra/superpowers/pull/2707
[license]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/LICENSE
[mit]: https://opensource.org/license/mit
[release]: https://github.com/obra/superpowers/releases/tag/v7.1.0
[releaseapi]: https://api.github.com/repos/obra/superpowers/releases/tags/v7.1.0
[notes]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L3-L12
[anthropic]: https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/.claude-plugin/marketplace.json#L3798-L3807
[oldrelease]: https://github.com/obra/superpowers/releases/tag/v7.0.2
[obramarket]: https://github.com/obra/superpowers-marketplace/blob/1657301b81098a34999b00dd260c1f4cbd84c8c7/.claude-plugin/marketplace.json#L13-L25
[oailisting]: https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/.agents/plugins/marketplace.json#L179-L191
[oaimanifest]: https://github.com/openai/plugins/blob/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/superpowers/.codex-plugin/plugin.json
[oaitree]: https://api.github.com/repos/openai/plugins/git/trees/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3?recursive=1
[packaging]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/package-codex-plugin.sh#L234-L285
[opencode]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.opencode/INSTALL.md
[npm]: https://registry.npmjs.org/superpowers/latest
[tests]: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/tests
[testing]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/testing.md
[quorum]: https://github.com/prime-radiant-inc/superpowers-evals/blob/f993ea5561f801ba05c7382f56eed2c29d9732c4/README.md
[releasepr]: https://github.com/obra/superpowers/pull/2792
[checks]: https://api.github.com/repos/obra/superpowers/commits/522986dabe61efd8bee711a6ffe30df679cf6195/check-runs
[experiment]: https://github.com/obra/superpowers/pull/2756#issuecomment-7579751141
[v6]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L467-L473
[olson]: https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/
[methods]: https://github.com/rhiever/superpowers-benchmark/blob/e159797d8e0a47af845063de20b1163fdd610111/paired/README.md
[attempts]: https://github.com/rhiever/superpowers-benchmark/blob/e159797d8e0a47af845063de20b1163fdd610111/paired/attempts.csv
[results]: https://github.com/rhiever/superpowers-benchmark/blob/e159797d8e0a47af845063de20b1163fdd610111/paired/results.csv
[massi]: https://frictional.work/posts/superpowers-on-claude-code/
[smallfix]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md#L19-L51
[security]: https://github.com/obra/superpowers/security
[advisories]: https://api.github.com/repos/obra/superpowers/security-advisories
[authhistory]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L509-L515
[package]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/package.json
[lock]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/tests/brainstorm-server/package-lock.json
[testclients]: https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/tests/brainstorm-server
[server]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/server.cjs
[wsquery]: https://api.github.com/advisories?ecosystem=npm&affects=ws%408.23.0
[ws1]: https://github.com/advisories/GHSA-w7p6-25gg-jppr
[ws2]: https://github.com/advisories/GHSA-rx28-c24h-x234
[ws3]: https://github.com/advisories/GHSA-8862-65x6-997w
[ws4]: https://github.com/advisories/GHSA-25qv-j4h4-x525
[setup]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md#L122-L142
[winhook]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/run-hook.cmd#L23-L47
[companion]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md#L29-L58
[logo]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/server.cjs#L227-L252
[telemetry]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md#L398-L400
[branding]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/tests/brainstorm-server/branding.test.js#L293-L339
[diagnostics]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md#L29-L75
[issues]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/references/github-issues.md
