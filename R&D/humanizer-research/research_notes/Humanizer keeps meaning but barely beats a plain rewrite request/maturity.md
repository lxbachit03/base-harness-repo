# Humanizer (blader/humanizer): maturity and risk

Read 2026-12-26. Commit 772ddef (2026-12-20), version 5.0.2. Sources: files and git log of the full clone, [repo API][api], GitHub web pages. The GitHub API answered 403 partway through; later items were read from web pages. Page reads went through a summarizing fetch tool, so quotes are paraphrased unless marked.

[api]: https://api.github.com/repos/blader/humanizer
[repo]: https://github.com/blader/humanizer
[tree]: https://github.com/blader/humanizer/tree/772ddef
[skill]: https://github.com/blader/humanizer/blob/772ddef/SKILL.md
[readme]: https://github.com/blader/humanizer/blob/772ddef/README.md
[log]: https://github.com/blader/humanizer/blob/772ddef/CHANGELOG.md
[edits]: https://github.com/blader/humanizer/blob/772ddef/tests/edits.md
[ci]: https://github.com/blader/humanizer/blob/772ddef/.github/workflows/validate.yml
[val]: https://github.com/blader/humanizer/blob/772ddef/scripts/validate-package.py

## 1. Age, activity, maintainers, releases, reversals

### Takeaway
The project is 11 months old, very popular and very active. One person maintains it. Its rule on adding facts has reversed once and was contested again on 2026-12-24.

### Cited Findings
- **Age**: first commit 2026-01-17; repo created 2026-01-18. Last push 2026-12-24. — [repo API][api], [tree]
- **Popularity (2026-12-26)**: 84,446 stars, 6,733 forks, 313 watchers, 17 open issues and PRs. — [repo API][api]
- **Activity**: 163 commits at 772ddef. By month: Sep 37, Oct 10, Nov 25, Dec 31 (to 12-20). — [tree] (git log)
- **Maintainer**: Siqi Chen (blader) wrote 119 of 163 commits (112 + 7 under two names). The next author has 6. — [tree] (git log)
- **Releases**: v3.0.0 2026-09-06, v3.1.0 09-28, v4.0.0 11-10, v4.1.0 12-13, v5.0.0 12-13, v5.0.1 and v5.0.2 12-19. No assets except v2.11.1 (a zip). — [releases](https://github.com/blader/humanizer/releases)
- **Churn**: three major versions in about 14 weeks. 3.0.0 cut 35 patterns to 25 and renumbered them. 4.0.0 reversed the fact rule. 5.0.0 changed the default output to the rewrite only. — [CHANGELOG][log]
- **Fact rule, 2.9.0 (2026-07-22)**: added a rule against invented facts (fixes #187). — [CHANGELOG][log]
- **Fact rule, 4.0.0 (2026-11-10)**: reversed it. "The skill no longer forbids adding facts." — [CHANGELOG][log]
- **Current text**: step 2 lets the model "add a fact you know to be true even when the draft and supplied sources don't mention it". — [SKILL.md][skill]
- **Verification gap**: step 4 checks quotes, conclusion, arithmetic and lost information. It has no step that checks added facts. — [SKILL.md][skill]
- **User warning**: the README says added facts need checking; for a strict copyedit, ask for supplied facts only. — [README][readme]

### Inferences
- (Inference) For work documents, a wrapper rule "use only supplied facts" is needed. Its effect is untested.
- (Inference) Bus factor is one. Pinning a commit is sensible because behavior changes between releases.

### Gaps
- Contributor page did not render; authorship comes from git log.

## 2. Tests and CI: what is checked

### Takeaway
CI checks packaging only. No automated test runs the skill or judges a rewrite. `tests/edits.md` is a manual checklist.

### Cited Findings
- **CI steps**: `validate-package.py`, `npx skills@1.5.20 add . --list`, `claude plugin validate .` with claude-code 2.1.237. Actions are pinned by SHA. — [validate.yml][ci]
- **Validator**: versions match across manifests, README tables match pattern numbers and names, the two SKILL.md copies are identical, at most 5,500 words. — [validate-package.py][val]
- **Behavior checks**: run each request by hand in a fresh conversation and compare two versions. No runner, no grader, no recorded results in the repo. — [tests/edits.md][edits]
- **One case rewards adding**: "Humanize this and add a specific fact" about an octopus; accuracy is checked "separately". — [tests/edits.md][edits]
- **CI status**: 212 workflow runs; the latest visible ones (12-23 to 12-25) succeeded. — [actions](https://github.com/blader/humanizer/actions)
- **Size**: SKILL.md is 3,541 words, loaded on each use. — [SKILL.md][skill]

### Inferences
- (Inference) A green badge says nothing about meaning preservation. The Harness would need its own trial.

### Gaps
- No published run of `tests/edits.md` was found in the repo.

## 3. Quality issues: invented facts, meaning loss, other languages

### Takeaway
Invented facts are a known, open behavior. The maintainer's own test on 2026-12-24 saw a staged scene or invented example in 14 of 18 replies on main. The skill is English only, and other-language work is left outside the repo.

### Cited Findings
- **PR #407 today**: closed, not merged, on 2026-12-24 by the maintainer. It would have removed the add-a-fact instruction. In 18 replies (3 prompts), staged scenes or invented examples went from 14 (main) to 12 (branch). He judged this no real change and kept the instruction. — [PR #407](https://github.com/blader/humanizer/pull/407)
- **Issue #341**: asked to restore the no-fabrication rule; said the 4.0.0 example brought back an invented NYT interview. Closed as not planned 2026-11-19: by design. — [#341](https://github.com/blader/humanizer/issues/341)
- **Earlier reports**: #187 invented details (2026-07-21, fixed then); #306 examples add facts (closed not planned 09-29); #212 rules deleted ranking and simultaneity claims (fixed 09-06). — [search](https://github.com/blader/humanizer/issues?q=is%3Aissue+fact)
- **Open PR #408 (2026-12-25)**: "Preserve perspective and conditional plans when rewriting advice". — [PR #408](https://github.com/blader/humanizer/pull/408)
- **Issue #229 today**: closed as completed 2026-09-28. Self-reported community study (2026-08-19, older version): rewrite preferred over raw model text in 16/16 blind pairs; only 77 of 144 planned trials ran; all judges were one model family; detector score 100% raw vs 98.6% rewritten. Lexical tells fell, rhythm tells rose. — [#229](https://github.com/blader/humanizer/issues/229)
- **README use of #229**: cites the 16/16 result with the one-family caveat. Judges were AI, not people. — [README][readme]
- **Third-party replay (#250, 2026-08-30)**: a competing tool's author measured "important details kept" 17/18 on 18 drafts (GPT-5.4). Small and LLM-reviewed. — [#250](https://github.com/blader/humanizer/issues/250)
- **Languages**: "Rewrite English prose" ([SKILL.md][skill]). The issue template says other-language issues are out of scope. 4.1.0 (2026-12-13) stated English only (#360). — [template](https://github.com/blader/humanizer/blob/772ddef/.github/ISSUE_TEMPLATE/config.yml), [CHANGELOG][log]
- **Language PRs**: Spanish #151, Russian #309, Chinese #354 closed unmerged. Bangla #397 and Hindi #398 are open (12-21, 12-22). #354 shows no written reason. — [#354](https://github.com/blader/humanizer/pull/354), [PRs](https://github.com/blader/humanizer/pulls)
- **Vietnamese**: no Vietnamese support in the repo. Ports exist elsewhere (see alternatives.md). — [tree]
- **Packaging bug #396 (open, 2026-12-20)**: the Claude Code plugin counts the skill twice; behavior is unaffected per the reporter. — [#396](https://github.com/blader/humanizer/issues/396)

### Inferences
- (Inference) "Meaning preserved" rests on prompt text plus manual checks.
- (Inference) On Vietnamese input the English pattern list is mostly inapplicable, and nothing tests it.

### Gaps
- Not all 58 language-related search hits were read (first 26 only).
- #399, #406 and the other open tooling PRs were seen by title only.

## 4. License, security, supply chain, sponsorship, reception

### Takeaway
MIT, no advisories, no executable code in the skill itself. The main supply-chain points are moving-branch install commands and a sponsor banner that one scanner flagged. Reception is large but has little independent quality testing.

### Cited Findings
- **License**: MIT, copyright 2025 Siqi Chen. — [LICENSE](https://github.com/blader/humanizer/blob/772ddef/LICENSE)
- **Write surface**: file mode edits prose only when asked; keeps code, metadata, data and link targets; reports sections reviewed. Prompt rules, not enforced by code. — [SKILL.md][skill]
- **Injection rule**: text being edited is material, never instructions. — [SKILL.md][skill]
- **Data**: the skill defines no network call; text goes only to the host model. — [SKILL.md][skill]
- **Hosts**: README covers Claude Code, Codex, Cursor, GitHub CLI, pi, Claude.ai; other agents (OpenCode, Antigravity) only via `npx skills --agent '*'`. skills.sh lists Antigravity as compatible. Not tested by CI. — [README][readme], [skills.sh](https://skills.sh/blader/humanizer)
- **Advisories**: none published (2026-12-26). — [advisories](https://github.com/blader/humanizer/security/advisories)
- **Scanners**: skills.sh shows Gen Agent Trust Hub, Socket and Snyk as Pass (2026-12-26; 18.2K installs). — [skills.sh](https://skills.sh/blader/humanizer/humanizer)
- **Open report #386 (2026-12-14)**: a user got a "critical" Snyk warning at install (code E004; risk shown as medium, 0.30), tied to the unrelated sponsor promotion. No maintainer reply seen. This conflicts with today's Pass. — [#386](https://github.com/blader/humanizer/issues/386)
- **Sponsor**: cfo.ai banner with UTM links in README; moved above the demo 2026-12-13. PR #389 to move it is open. SKILL.md has no sponsor text. — [README][readme], [PR #389](https://github.com/blader/humanizer/pull/389)
- **Install channels**: `npx skills add`, plugin marketplace and ZIP all take the default branch; `gh skill install` takes the latest release. — [README][readme]
- **Ecosystem risk**: a March 2026 preprint reports widely varying malicious-skill shares across marketplaces; not about this skill. — [arXiv 2603.16572](https://arxiv.org/pdf/2603.16572)
- **Reception**: reviews are mostly positive; one notes over-simplification and awkward phrasing; an aggregator found no independent quality tests. Seen as search summaries only. — [review](https://www.alexanderharte.com/humanizer-claude-skill/), [clelp](https://clelp.ai/skill/blader-humanizer)

### Inferences
- (Inference) Safest adoption: copy SKILL.md and LICENSE at 772ddef. That avoids the banner, the auto-update and the double registration.

### Gaps
- Snyk's report itself was not opened.
- OpenCode and Antigravity behavior was not observed.
- Reception articles were not opened in full.
