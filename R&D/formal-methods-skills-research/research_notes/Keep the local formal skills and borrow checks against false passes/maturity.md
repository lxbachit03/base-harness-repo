# Formal methods packages (10 repositories): maturity, license, risk and reception

Read 2026-12-26. Every figure below was read that day unless another date is given. Nothing was installed or run. Sources: shallow clones at the commits in the table, commit history from bare clones, the public GitHub API (`api.github.com/repos/<owner>/<repo>` and its `contributors`, `releases`, `security-advisories`, `issues` and `check-runs` endpoints), registry APIs and papers. The API returned 403 once during the read. Issue lists were then read on github.com, and the missing metadata came from the API after the limit reset.

Short names: [odin](https://github.com/OutlineDriven/odin-claude-plugin/tree/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal), [younes](https://github.com/younes-io/agent-skills/tree/928ac54d1dc16b3f55965fae640905f7f06a93a8), [tlaplus](https://github.com/tlaplus/AgentSkills/tree/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec), [z3](https://github.com/Z3Prover/z3/tree/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills), [leanprover](https://github.com/leanprover/skills/tree/7d3da0282e7b724b07620e45cf212f2e05e19334), [lean4-skills](https://github.com/cameronfreer/lean4-skills/tree/3f913c66251b8712bb58e6ce83a453fa96e3f94f), [rocq-skills](https://github.com/LLM4Rocq/rocq-skills/tree/11cbe8807e6e572530bd56905e65b6861ec47dd3), [afv](https://github.com/michael-denyer/agent-formal-verify/tree/983a55788baa4cd80336607409b256c4c90cfd30), [martinat](https://github.com/martinatgit/dev-skills/tree/f61269128b8caf49f3c3484d0b835ef718304769), [coqtail](https://github.com/park-sunho/Coqtail-mcp/tree/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb).

## 1. Age, activity, maintainers, releases, tests and CI

### Takeaway
Z3 is the only old, multi-maintainer project, but its skills are a side folder. lean4-skills and afv are the only skill packages with substantial automated tests and passing CI on the commit read. Four packages have had no commit for five months or more: tlaplus, leanprover, rocq-skills and younes. Nearly all depend on one person.

### Cited Findings

| Package | Created | Last commit (main) | Commits | Stars / forks | Open issues + PRs | Main author's share |
|---|---|---|---|---|---|---|
| [odin](https://api.github.com/repos/OutlineDriven/odin-claude-plugin) | 2025-11-17 | 2026-09-26 | 1,079 | 40 / 0 | 1 | metaphorics 671; "cognitive" and "cognitive-glitch" 381 |
| [younes](https://api.github.com/repos/younes-io/agent-skills) | 2026-02-08 | 2026-07-11 | 25 | 23 / 1 | 1 | 25 of 25 |
| [tlaplus](https://api.github.com/repos/tlaplus/AgentSkills) | 2026-01-29 | 2026-02-03 | 6 | 58 / 2 | 0 | Dmitry Kulagin 4, Markus Kuppe 2 |
| [z3](https://api.github.com/repos/Z3Prover/z3) (whole repo) | 2015-03-26 | 2026-12-23 | not counted | 13,202 / 1,775 | 159 | Nikolaj Bjorner 13,260 contributions |
| [leanprover](https://api.github.com/repos/leanprover/skills) | 2026-02-20 | 2026-02-21 | 13 | 103 / 6 | 3 | Kim Morrison 13 of 13 |
| [lean4-skills](https://api.github.com/repos/cameronfreer/lean4-skills) | 2025-10-17 | 2026-11-07 | 590 | 529 / 54 | 26 | Cameron Freer 556 |
| [rocq-skills](https://api.github.com/repos/LLM4Rocq/rocq-skills) | 2026-04-01 | 2026-04-02 | 5 | 14 / 2 | 1 | Marc Lelarge 5 of 5 |
| [afv](https://api.github.com/repos/michael-denyer/agent-formal-verify) | 2026-10-01 | 2026-12-26 | 2,377 | 74 / 14 | 0 | Michael Denyer 2,316 |
| [martinat](https://api.github.com/repos/martinatgit/dev-skills) | 2026-04-26 | 2026-12-16 | 146 | 0 / 0 | 0 | Martin Saerbeck, all |
| [coqtail](https://api.github.com/repos/park-sunho/Coqtail-mcp) | 2026-04-24 | 2026-12-10 | 24 | 10 / 3 | 1 | Sunho Park 22 |

Commit counts and dates come from each repository's main branch history (bare clone, 2026-12-26).

- **Releases, lean4-skills**: at least 30 GitHub releases (one API page); the latest is v4.12.0, 2026-11-08. — [releases API](https://api.github.com/repos/cameronfreer/lean4-skills/releases?per_page=30)
- **Releases, younes**: 9; the latest is v0.1.8, 2026-07-11. — [releases API](https://api.github.com/repos/younes-io/agent-skills/releases)
- **Releases, afv**: no GitHub release objects, but 45 git tags and 39 npm versions. The latest is 0.5.5, and its npm entry carries a provenance attestation. — [releases API](https://api.github.com/repos/michael-denyer/agent-formal-verify/releases), [npm registry](https://registry.npmjs.org/agent-formal-verify)
- **Releases, z3**: z3-5.5.0, 2026-12-05, plus a nightly build. — [releases API](https://api.github.com/repos/Z3Prover/z3/releases?per_page=30)
- **No releases**: odin, tlaplus, leanprover, rocq-skills, martinat (5 tags) and coqtail. — `releases` endpoint of each repository
- **CI passing at the commit read**: afv 24 of 24 checks, lean4-skills 15 of 15, younes 4 of 4. leanprover shows 0 check runs, although it has a validation workflow. — [afv](https://api.github.com/repos/michael-denyer/agent-formal-verify/commits/983a55788baa4cd80336607409b256c4c90cfd30/check-runs), [lean4-skills](https://api.github.com/repos/cameronfreer/lean4-skills/commits/3f913c66251b8712bb58e6ce83a453fa96e3f94f/check-runs), [younes](https://api.github.com/repos/younes-io/agent-skills/commits/928ac54d1dc16b3f55965fae640905f7f06a93a8/check-runs), [leanprover](https://api.github.com/repos/leanprover/skills/commits/7d3da0282e7b724b07620e45cf212f2e05e19334/check-runs)
- **No CI workflow in the clone**: odin, tlaplus, rocq-skills, martinat, coqtail. martinat still has a Python test suite, and coqtail has 52 test functions in two files. — [martinat tests](https://github.com/martinatgit/dev-skills/tree/f61269128b8caf49f3c3484d0b835ef718304769/tests), [coqtail tests](https://github.com/park-sunho/Coqtail-mcp/tree/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/tests)
- **Windows in CI**: lean4-skills has a `windows-latest` job for its run store. The workflow files of afv and younes name no Windows runner. — [lean4-skills workflows](https://github.com/cameronfreer/lean4-skills/tree/3f913c66251b8712bb58e6ce83a453fa96e3f94f/.github/workflows)
- **z3 skills are maintained**: `.github/skills` has 16 commits, the first on 2026-03-11 and the last on 2026-11-23. An open item asks to "Make agent skills work when installed on their own". — [commits API](https://api.github.com/repos/Z3Prover/z3/commits?path=.github/skills&per_page=100), [z3 #12231](https://github.com/Z3Prover/z3/issues/12231)

### Inferences
- Inference: afv averages about 27 commits a day over 87 days. Behavior can change between two installs a few days apart, so pin a version.
- Inference: tlaplus, leanprover and rocq-skills look like one-off publications rather than maintained products.
- Inference: stars do not separate these packages well. The most tested newcomer (afv) has fewer stars than the 13-commit leanprover repository.

### Gaps
- Install counts were not collected. Only third-party catalogues publish them, and they could not be checked.
- The clone of z3 is shallow, so its commit total was not counted.

## 2. License and conflicts

### Takeaway
There is one plain conflict: the rocq-skills README says MIT while its LICENSE file is Apache-2.0. coqtail adapts that Apache-2.0 content inside an MIT project and says so. afv is GPL-3.0-only, which matters if its scripts are copied into another repository.

### Cited Findings
- **rocq-skills, conflict**: the README says "MIT licensed. See LICENSE", but LICENSE is Apache License 2.0 with the copyright line left as a template. The GitHub API reports Apache-2.0. — [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md), [LICENSE](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/LICENSE)
- **coqtail, mixed**: MIT, with vendored Coqtail modules (MIT, 2017 whonore) and skills and subagents adapted from rocq-skills (Apache-2.0). The API reports NOASSERTION because of the added text. — [LICENSE](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/LICENSE)
- **afv**: GPL-3.0-only in LICENSE, README and package.json. Its setup guide says that a repository which vendors the scripts must keep their license headers. — [README](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md), [setup guide](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md)
- **odin**: Apache-2.0 (2025, cognitive-glitch) plus a NOTICE file that lists adapted third-party works with pinned sources. The plugin manifest says only "SEE LICENSE IN LICENSE". — [NOTICE](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/licenses/NOTICE)
- **leanprover**: Apache-2.0 in LICENSE and in the plugin manifest. — [plugin.json](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/.claude-plugin/plugin.json)
- **MIT without a conflict found**: younes, tlaplus, lean4-skills, martinat and z3. The API reports NOASSERTION for z3, but its LICENSE.txt is MIT and its README agrees. — [z3 LICENSE.txt](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/LICENSE.txt)

### Inferences
- Inference: treat rocq-skills as Apache-2.0, the stricter of the two statements, until the author fixes the README.
- Inference: running afv's helpers does not affect the license of the checked project. Copying them into a repository does bring GPL terms for those files. This is not legal advice.

### Gaps
- No issue in the open lists asks about the rocq-skills conflict, so the author's intent is unknown.

## 3. Security, supply chain, network and telemetry

### Takeaway
No repository has a published security advisory. None of the ten contains telemetry code that the search found. The largest supply-chain problem is in rocq-skills: it tells the user to run `uvx rocq-mcp`, and PyPI had no package of that name on the read date. afv has the strictest pinning.

### Cited Findings
- **Advisories**: 0 published for all ten repositories. — `https://api.github.com/repos/<owner>/<repo>/security-advisories`, for example [afv](https://api.github.com/repos/michael-denyer/agent-formal-verify/security-advisories)
- **rocq-skills, missing package**: the README and the `doctor` command use `uvx rocq-mcp` and `uvx rocq-mcp@latest`. The PyPI JSON and simple endpoints both returned 404. The README's link `github.com/rocq-mcp/rocq-mcp` also returned 404. — [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md), [doctor.md](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/doctor.md), [PyPI JSON](https://pypi.org/pypi/rocq-mcp/json), [PyPI simple](https://pypi.org/simple/rocq-mcp/)
- **The probable real server**: `LLM4Rocq/rocq-mcp` (54 stars, Apache-2.0, pushed 2026-12-18). Its README installs from a checkout with `uv pip install -e .`. — [repository API](https://api.github.com/repos/LLM4Rocq/rocq-mcp), [README](https://github.com/LLM4Rocq/rocq-mcp)
- **rocq-skills, hooks**: a SessionStart hook that writes environment variables, and a PreToolUse hook on every Bash call. The README's install command for the plugin is still marked TODO. — [hooks.json](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/hooks.json)
- **rocq-skills, unsound axiom check**: an open pull request says that `check_axioms.sh` can exit 0 on a file that contains only axioms. — [PR #1](https://github.com/LLM4Rocq/rocq-skills/pull/1), opened 2026-12-12
- **lean4-skills, hooks**: SessionStart, UserPromptSubmit and PreToolUse (Bash) hooks run in every session where the plugin is enabled. — [hooks.json](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/hooks.json)
- **lean4-skills, unpinned parts**: the optional MCP server is added with `uvx lean-lsp-mcp` without a version (PyPI had 0.33.0). CI pipes `elan-init.sh` from the master branch into a shell; this affects CI only. — [INSTALLATION.md](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md), [PyPI](https://pypi.org/pypi/lean-lsp-mcp/json)
- **afv, pins**: TLC 1.7.4 checked by SHA-256, Kani 0.68.0, and a Lean version per project. The helpers download neither TLC nor Kani. elan installs a missing Lean toolchain. CI actions are pinned by commit. — [setup guide](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md), [ci.yml](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/.github/workflows/ci.yml)
- **afv, what `setup` may install**: a JDK, Python, elan, Rust, Kani and the TLC jar, through the package manager or upstream installers. — [setup skill](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/setup/SKILL.md)
- **afv, data (self-reported)**: no MCP servers, hooks, credentials or telemetry. Source excerpts and results go to the model provider that the user configured. — [README](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md)
- **younes, data (self-reported)**: collects and transmits nothing. CI downloads TLC 1.7.4 and checks its SHA-256. The suggested installer, `npx -y skills add`, is an unpinned third-party tool. — [PRIVACY.md](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/PRIVACY.md), [skill-ci.yml](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/.github/workflows/skill-ci.yml)
- **odin-formal**: nine text skills with no scripts found. They tell the user to install tools, some pinned (`rocq-prover.9.2.0`) and some not (`pip install z3-solver`). Its Z3 pin is 5.1.0, while Z3 released 5.5.0 on 2026-12-05. — [odin](https://github.com/OutlineDriven/odin-claude-plugin/tree/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills)
- **tlaplus and leanprover**: text skills; no install or download command found in the skills themselves. — [tlaplus](https://github.com/tlaplus/AgentSkills/tree/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills), [leanprover](https://github.com/leanprover/skills/tree/7d3da0282e7b724b07620e45cf212f2e05e19334/skills)
- **z3 skills**: local Python scripts that call the `z3` binary and log runs, formulas and findings to a SQLite database. — [skills README](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/README.md)
- **coqtail**: one Python dependency, `mcp>=1.2,<2`, with no lock file for pip users. PyPI has no `coqtail-mcp` package, so installation is from the checkout. — [pyproject.toml](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/pyproject.toml), [PyPI](https://pypi.org/pypi/coqtail-mcp/json)
- **martinat**: the plugin ships 18 skills, most of them unrelated to formal methods, for example `chargebee`. Its Python installers use only the standard library. — [skills](https://github.com/martinatgit/dev-skills/tree/f61269128b8caf49f3c3484d0b835ef718304769/skills), [install.md](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/docs/install.md)

### Inferences
- Inference: an unclaimed PyPI name in install instructions is a squatting risk. Anyone could register `rocq-mcp`, and the documented command would then run their code. Do not run it; install `LLM4Rocq/rocq-mcp` from a pinned commit instead.
- Inference: the hook packages have the widest effect, because their code runs on every Bash call and not only in proof work.

### Gaps
- The telemetry result rests on a text search for network calls and telemetry words, not on a traffic capture.
- PyPI may have carried `rocq-mcp` earlier and removed it. The two endpoints do not say.

## 4. Open issues that matter on Windows or in Claude Code

### Takeaway
Native Windows is the weak point. afv's helpers import a Unix-only Python module, and Kani supports only Linux and macOS. lean4-skills had a serious Windows hook fault and closed it in September 2026. A Linux container or WSL avoids most of this.

### Cited Findings
- **lean4-skills, hook stall on Windows (closed)**: one user recorded 530 hook timeouts in 50 Claude Code sessions, about 5 s per Bash call, and the guard never ran. Opened 2026-07-29, closed 2026-09-28. — [#164](https://github.com/cameronfreer/lean4-skills/issues/164)
- **lean4-skills, guard fails open on long commands (closed)**: commands over about 4 KB passed the 5 s limit and then ran unchecked. Closed 2026-09-28. — [#208](https://github.com/cameronfreer/lean4-skills/issues/208)
- **lean4-skills, Windows needs**: the helper runtime needs a POSIX shell, so WSL or Git Bash. — [INSTALLATION.md](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md)
- **lean4-skills, wrong MCP command for generic hosts (open)**: the documented `npx ... --project` form is rejected by the server. The Claude Code command is a different one. — [PR #215](https://github.com/cameronfreer/lean4-skills/pull/215), opened 2026-10-30
- **afv, platform**: `processes.py`, `baseline.py` and `lean_records.py` import `fcntl`. The setup guide says that Kani supports Linux and macOS. — [processes.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/processes.py), [setup guide](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md)
- **afv, false passes found by its author (closed)**: for example, `lean-check.sh` reported "no added axiom" for a file with an unused axiom. The 0.5.3 and 0.5.4 notes list nine more false-pass cases. — [#551](https://github.com/michael-denyer/agent-formal-verify/issues/551), [CHANGES.md](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/CHANGES.md)
- **leanprover in Claude Code (open)**: a contributor says that the proof skill never explains how to read diagnostics without an editor. — [PR #1](https://github.com/leanprover/skills/pull/1), opened 2026-09-27
- **coqtail (open)**: library path variables must be passed to the server explicitly, or it does not see user libraries. — [#1](https://github.com/park-sunho/Coqtail-mcp/issues/1), opened 2026-06-26
- **younes (open)**: a request to merge with tlaplus/AgentSkills. — [#1](https://github.com/younes-io/agent-skills/issues/1)
- **odin, tlaplus, martinat**: no open Windows or Claude Code fault found in their issue lists. — [odin issues](https://github.com/OutlineDriven/odin-claude-plugin/issues), [tlaplus issues](https://github.com/tlaplus/AgentSkills/issues), [martinat issues](https://github.com/martinatgit/dev-skills/issues)

### Inferences
- Inference: afv's main helpers cannot start in native Windows Python, because `fcntl` does not exist there. The trial can confirm this.
- Inference: rocq-skills carries hooks of the same design as lean4-skills. It has had no commit since 2026-04-02, before the lean4-skills Windows fixes, so it may still have the same fault.

### Gaps
- An empty issue list can mean few users rather than few faults, above all for martinat (0 stars) and coqtail (10 stars).

## 5. Independent reception and measured benefit

### Takeaway
No independent benchmark of any of these ten packages was found, except one: the Specular paper used tlaplus/AgentSkills as a baseline. There, agents with those skills found fewer bugs (29) than the same agents without skills (46), and gave fewer false alarms. Other studies show that agents with formal tools do find real, confirmed bugs, but only with checks that tie the model to the code.

### Cited Findings
- **Specular (12 authors, among them Markus Kuppe; arXiv 2607.25333 v3, 2026-12-12)**, authors' own figures: 1,350 bugs in 89 open-source projects. Of these, 1,207 were new, 661 confirmed and 300 fixed. — [paper](https://arxiv.org/abs/2607.25333)
- **Specular against baselines, six projects, all on GPT-6 Astra**: Specular 194 bugs and no false positive; a plain agent 46 bugs and 19 false alarms (29%); an agent with the tlaplus/AgentSkills skills 29 bugs and 5 false alarms (15%). The authors say that those skills teach the language and tools but not how to find properties and model a system. — [paper, section 7.2 and reference 41](https://arxiv.org/pdf/2607.25333)
- **Specular ablation**: without formal modeling it found 106 bugs (54.6%), at almost the same cost per bug: $11.45 against $11.86. — [paper, Table 1](https://arxiv.org/pdf/2607.25333)
- **Agentic Model Checking (arXiv 2605.21434 v2, 2026-11-25, camera-ready for ICSE 2027)**: agents plus bounded model checking. The authors submitted 42 Linux fixes, of which maintainers merged 14, and confirmed 68 defects in 11 other projects by manual review. On one code base, 21 of 43 candidates were confirmed (49%), against 17% for a compared tool. — [abstract](https://arxiv.org/abs/2605.21434), [paper](https://arxiv.org/pdf/2605.21434)
- **Anthropic with Theorem (2026-10-22), vendor source**: Rocq proofs for 239 fuzz entry points in 123 libraries. Hundreds of bugs appeared during the proofs. It warns that "verified" is only as good as the specification, and that a proof can use hundreds of millions of tokens. — [article](https://www.anthropic.com/news/formal-verification)
- **Can LLMs Write Correct TLA+ Specifications? (ICSOFT 2026, 2026-06-04)**: 30 models on 205 specifications. The best reached 26.6% syntactic and 8.6% semantic correctness, and the authors ask for expert oversight. — [abstract](https://arxiv.org/abs/2606.05792)
- **Who Checks the Model Checkers (Igor Konnov, 2026-12-03)**: 110 issues in TLA+ tools. Four TLC defects gave incorrect verdicts, one of them a race condition between workers. — [paper](https://arxiv.org/abs/2612.06013)
- **Galois, "Claude Can (Sometimes) Prove It" (2025-09-16)**: Claude Code produced 2,535 lines of Lean for one paper, about half of the plan. The author judged it probably slower than working by hand and said that definitions still need an audit. — [article](https://www.galois.com/articles/claude-can-sometimes-prove-it)
- **lean4-skills reception**: positive but anecdotal comments on the Lean Zulip, partly by the author. No with/without figure was found. — [Zulip archive](https://leanprover-community.github.io/archive/stream/219941-Machine-Learning-for-Theorem-Proving/topic/Lean.20Skill.20for.20Claude.20Code.html), read through a search summary
- **younes reception**: a Show HN post on 2026-02-22 had 41 points and 4 comments. — [Hacker News](https://news.ycombinator.com/item?id=47110946)
- **afv evaluation**: the repository ships with/without-plugin evaluation cases that plant bugs. No result table was found in its evaluation README or docs. — [evals](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/evals/README.md)
- **No discussion found** for odin-formal, rocq-skills, martinat, coqtail or afv in the web search and the Hacker News search on 2026-12-26. — [Hacker News search API](https://hn.algolia.com/api)

### Inferences
- Inference: a skill that only teaches TLA+ syntax and tools is not evidence of better bug finding. The useful parts are finding properties, checking the model against the code, and replaying each counterexample on the real code.
- Inference: the 8.6% semantic result is for models that write a specification from prose in one step. It does not describe an agent that can run the checker repeatedly.
- Inference: a result that depends on multi-worker TLC deserves a second run with one worker.

### Gaps
- The bug counts of Specular and BMC-Agent are the authors' own. Developer confirmations and merged patches are the only outside check.
- Markus Kuppe is an author of Specular and also a contributor to tlaplus/AgentSkills. The negative baseline result therefore does not come from a rival, but it is still one study.
- No study was found that measures the benefit on ordinary application code rather than systems code.
