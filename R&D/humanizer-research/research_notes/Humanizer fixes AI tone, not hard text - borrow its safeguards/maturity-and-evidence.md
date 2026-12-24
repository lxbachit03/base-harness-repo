# Humanizer (blader/humanizer): maturity, trust and evidence

Read 2026-12-24 at commit `772ddef` (v5.0.2). Sources: [repo at commit](https://github.com/blader/humanizer/tree/772ddef05eaca885ea74a24eb3ff56c96a200a3b), [GitHub API](https://api.github.com/repos/blader/humanizer), [CHANGELOG](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md), [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md), issues and web reviews. All counts are as of 2026-12-24 unless dated otherwise. The API quota ran out late; #355 and #396 were read on the web page.

## 1. How mature is it?

### Takeaway
It is popular, active and 11 months old. One maintainer controls it. Behavior changes often: three major versions between 2026-09-06 and 2026-12-13. CI checks packaging only, so no automated test covers rewrite quality.

### Cited Findings
- **Age and activity**: first commit 2026-01-17; 163 commits, 31 of them in December 2026. — [commits](https://github.com/blader/humanizer/commits/772ddef05eaca885ea74a24eb3ff56c96a200a3b)
- **Popularity**: 84,035 stars, 6,702 forks, 312 watchers. — [API](https://api.github.com/repos/blader/humanizer). skills.sh lists 18.1K installs. — [skills.sh](https://skills.sh/blader/humanizer/humanizer)
- **Backlog**: 18 open items: 5 issues and 13 PRs. — [open issues API](https://api.github.com/repos/blader/humanizer/issues?state=open)
- **Bus factor of one**: Siqi Chen (`blader`) wrote 119 of 163 commits (two author names in the git log). The next contributor has 6. — [contributors API](https://api.github.com/repos/blader/humanizer/contributors)
- **Releases**: v2.9.0 and v2.9.1 (tagged 2026-07-21), v2.11.0 and v2.11.1 (08-17), v3.0.0 (09-06), v3.1.0 (09-27), v4.0.0 (11-09), v4.1.0 (12-12), v5.0.0 (12-13), v5.0.1 and v5.0.2 (12-20). Some changelog versions, such as 2.10.x and 2.11.3, have no tag. — [releases](https://github.com/blader/humanizer/releases)
- **What each major changed**: 3.0.0 cut 35 patterns to 25 and renumbered them. 4.0.0 reversed the no-invention rule. 5.0.0 returns only the finished rewrite by default. — [CHANGELOG](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/CHANGELOG.md)
- **Context load**: SKILL.md is 3,541 words (`wc -w`), down from 5,429 in v4.1.0. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Tests and CI**: CI validates package files, skill discovery and the Claude marketplace. Behavior checks are a manual table. — [validate.yml](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/.github/workflows/validate.yml), [tests/edits.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/tests/edits.md)
- **License and sponsor**: MIT. The README has carried a cfo.ai sponsor banner since 2026-10-16. — [commit 1fde9fa](https://github.com/blader/humanizer/commit/1fde9fa)
- **Known install defects**: Claude Code counts the skill twice, reported as cosmetic (2026-12-20, open). A copy error under `.agents\skills` is open since 2026-11-24. — [#396](https://github.com/blader/humanizer/issues/396), [#355](https://github.com/blader/humanizer/issues/355)

### Inferences
- Inference: an unpinned install can change editing behavior within weeks. Pin a commit or vendor the file.

### Gaps
- Branch protection was not checked (API quota).
- skills.sh does not say what period its install count covers.

## 2. Is it safe to install?

### Takeaway
The payload is one Markdown prompt. I found no hook, MCP server or install script in the repo. The remaining risks are upstream prompt changes, the third-party installer, and prompt-only injection defense.

### Cited Findings
- **Advisories**: the API returns none. — [advisories API](https://api.github.com/repos/blader/humanizer/security-advisories)
- **Executable content**: one Python script, `scripts/validate-package.py`, a maintainer and CI check. `package.json` has no scripts or dependencies. — [repo](https://github.com/blader/humanizer/tree/772ddef05eaca885ea74a24eb3ff56c96a200a3b)
- **`npx skills`**: the README command names no skill version. The CLI sends anonymous telemetry; `DISABLE_TELEMETRY=1` stops it and also stops audit requests. — [skills README](https://github.com/vercel-labs/skills#telemetry)
- **Plugin route**: the marketplace entry uses `source: "./"`, the whole repo, with no commit pin. — [marketplace.json](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/.claude-plugin/marketplace.json)
- **CI pins**: all three actions are pinned to full SHAs that match their upstream tags. The token is `contents: read`. Two npm tools are pinned by version. — [validate.yml](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/.github/workflows/validate.yml)
- **Scanner alert**: on 2026-12-14 a user reported a Snyk "CRITICAL E004" result, attributed to the cfo.ai promotion in the README. The issue is open. Snyk's page now says Pass, low risk (2026-12-21). — [#386](https://github.com/blader/humanizer/issues/386), [Snyk page](https://www.skills.sh/blader/humanizer/humanizer/security/snyk)
- **Other audits**: Socket passes this exact commit (2026-12-22). Gen passes it but notes that injection defense relies on prompt text. — [Socket](https://www.skills.sh/blader/humanizer/humanizer/security/socket), [Gen](https://www.skills.sh/blader/humanizer/humanizer/security/agent-trust-hub)
- **Injection handling**: SKILL.md treats drafts and files as material and tells the agent to ignore instructions inside them, including fake closing tags. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)
- **Write surface**: file mode edits requested files in place. It is told to leave code, commands, paths, YAML and link targets alone. — [SKILL.md](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/SKILL.md)

### Inferences
- Inference: copying the reviewed SKILL.md with its MIT notice avoids the installer, the telemetry and silent updates.

### Gaps
- No injection test was run. The defense is a claim in the prompt.

## 3. Does the evidence support the claims?

### Takeaway
Evidence for "reads better" is small and judged only by AI. Evidence for "keeps the meaning" is weak, and the current version permits added facts. Upstream supports English only. No source tested the goal of making hard text easier to understand.

### Cited Findings
- **Blind study (#229, 2026-08-19)**: AI judges preferred the rewrite pass over the raw draft in 16 of 16 trials. All judges came from one model family, and 77 of 144 planned trials ran. It predates 3.0.0. — [#229](https://github.com/blader/humanizer/issues/229)
- **Detection**: 98.6% of rewrites were still called machine-written. AI-vocabulary citations fell 70 to 0, but uniform rhythm rose 60 to 101 and aphoristic closers 38 to 61. — [#229](https://github.com/blader/humanizer/issues/229). The README reports the 16 of 16 result with its limits. — [README](https://github.com/blader/humanizer/blob/772ddef05eaca885ea74a24eb3ff56c96a200a3b/README.md#evidence-and-limits)
- **Costs in the same study**: for the full pipeline (this pass plus the author's checker), 10 of 22 trials named a referent, spec or audience the reader now had to infer. Costs concentrated in how-tos, spec-heavy reviews and similar skimmed text. Its rubric cannot tell invented detail from real detail. — [quality-benchmark.md](https://github.com/itsryanlenk/humanist/blob/main/docs/evals/quality-benchmark.md)
- **Added-fact rule, timeline**:
  - 2026-07-21: 2.9.0 banned invented facts after a user found invented details in the examples. — [#187](https://github.com/blader/humanizer/issues/187)
  - 2026-11-09: 4.0.0 reversed the ban. — [#331](https://github.com/blader/humanizer/pull/331)
  - 2026-11-18: a user objected, citing #331's own words: "This reverses a rule, with no model eval." He stayed on 3.0.0. Closed as by design. — [#341](https://github.com/blader/humanizer/issues/341)
  - 2026-12-13: the wording "you can add a fact you know to be true" entered SKILL.md. — [commit 73d6729](https://github.com/blader/humanizer/commit/73d6729)
  - 2026-12-24: the maintainer opened a PR to remove it, saying it pushed models to stage scenes and invent examples. It is not merged. — [#407](https://github.com/blader/humanizer/pull/407)
- **Removing the rule may not be enough**: in the maintainer's small test, added scenes or examples appeared in 14 of 18 runs before and 12 of 18 after (self-reported; the prompts asked for specifics). — [#407](https://github.com/blader/humanizer/pull/407)
- **Meaning loss on a technical document**: a user reported that ranking and "simultaneously" claims were dropped (2026-08-09). 2.11.3 added a check for both. — [#212](https://github.com/blader/humanizer/issues/212)
- **English only**: the maintainer declined multilingual rules on 2026-11-10. #363 documented the limit on 2026-12-13. — [#324](https://github.com/blader/humanizer/issues/324), [#360](https://github.com/blader/humanizer/issues/360), [#363](https://github.com/blader/humanizer/pull/363)
- **Vietnamese**: a GitHub search of the repo's issues and PRs for "Vietnamese" returned 0 results. — [search](https://github.com/blader/humanizer/issues?q=Vietnamese)
- **Independent blog test**: one post, one run per version. A detector-style panel scored the original 26.1, v4.0.0 34.2 and v5.0.0 39.9 out of 100. The author saw no changed facts (updated 2026-12-16). — [alexanderharte.com](https://www.alexanderharte.com/humanizer-claude-skill/)
- **Independent review**: calls fact preservation "a promise, not a guarantee" and advises diffing output (2026-09-21, on v3.0.0; no controlled test). — [andrew.ooo](https://andrew.ooo/posts/humanizer-claude-code-skill-remove-ai-writing-patterns-review/)

### Inferences
- Inference: for technical Markdown, require "use only facts in the source" and review a diff. The README itself suggests the source-only request.
- Inference: Vietnamese use is untested and unsupported upstream. The English word lists will not transfer directly.

### Gaps
- No human-reader study, comprehension test or v5 benchmark was found.
- Hacker News search showed mostly recommendations and small submissions. Web searches surfaced no Reddit thread; Reddit was not searched directly.
- The remio.ai critique did not load.
