# pstack (cursor/plugins, folder `pstack`): maturity, license, risk and reception

Read 2026-12-26 at version 0.15.51, commit `3f7f415a493a0d5d42c8a178469f0146e8e7f6a1`. Every figure below was read that day unless another date is given. Nothing was installed or run. Sources: a shallow clone, the full commit history from a bare clone, the public GitHub API, and web pages.

Short names: [pstack](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack), [repo API](https://api.github.com/repos/cursor/plugins), [history](https://github.com/cursor/plugins/commits/main/pstack), [Claude tree](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code).

## 1. Age, activity, maintainers, releases, tests and CI

### Takeaway
pstack is seven months old and is effectively one person's project inside a large shared repository. It moves fast: 0.1.0 to 0.15.51 with no tags or GitHub releases. It has real tests, mostly for `/statechart`. The formal verification skill is ten weeks old, and its author called it beta at launch.

### Cited Findings
- **Repository**: created 2026-01-23, 27,815 stars, 3,040 forks, 814 open issues and pull requests, 1,109 commits. These figures cover the whole plugin marketplace, not pstack alone. — [repo API](https://api.github.com/repos/cursor/plugins)
- **pstack activity**: 179 commits, of which 173 are by Lauren Tan. The first is dated 2026-05-22 and the last 2026-12-03. Three date from the last 30 days. — [history](https://github.com/cursor/plugins/commits/main/pstack)
- **Open work**: a search found 205 open issues and pull requests with "pstack" in the title. — [issue search](https://github.com/cursor/plugins/issues?q=is%3Aopen+pstack+in%3Atitle)
- **Releases**: no GitHub releases and no git tags. The version lives only in `plugin.json`. — [releases API](https://api.github.com/repos/cursor/plugins/releases)
- **Tests**: `/statechart` ships TypeScript tests and a corpus of TLA+ examples. The validation workflow runs every `pstack/skills/*/scripts/test` file and checks that the Claude Code copy is up to date. — [validate-plugins.yml](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/.github/workflows/validate-plugins.yml)
- **CI**: that workflow runs on pull requests and uses `ubuntu-latest` only. The pinned commit has 24 check runs: 23 skipped and 1 failed (`auto-merge`, the job for new third-party plugins). So the commit itself carries no passing test result. — [check runs](https://api.github.com/repos/cursor/plugins/commits/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/check-runs)

### Inferences
- Inference: the star count measures interest in Cursor's marketplace. It is not evidence about pstack or its formal verification skill.
- Inference: without tags, the only firm pin is a commit hash.

### Gaps
- Whether the pstack tests passed on the last pstack pull request (#1422) was not checked.

## 2. Release history: Claude Code support, formal verification, statechart

### Takeaway
Claude Code support, the formal verification skill and `/statechart` all arrived within six days, from 2026-10-16 to 2026-10-21. Lean support and native Windows support for `/statechart` followed in November.

### Cited Findings

| Date | Version in `plugin.json` | Change | Source |
|---|---|---|---|
| 2026-05-22 | 0.1.0 | First commit | [24bd6eb](https://github.com/cursor/plugins/commit/24bd6eb) |
| 2026-07-12 | 0.11.0 | `create-verification-skill` and `maintain-verification-skill` | [e42d29f](https://github.com/cursor/plugins/commit/e42d29f) |
| 2026-09-07 | 0.15.0 | Start of the 0.15 line | [history](https://github.com/cursor/plugins/commits/main/pstack/.cursor-plugin/plugin.json) |
| 2026-10-16 | 0.15.25 | Claude Code install from a generated tree | [182f2ce](https://github.com/cursor/plugins/commit/182f2ce) |
| 2026-10-17 | merged at 0.15.25; next bump 0.15.26 on 2026-10-18 | `create-formal-verification-skill` | [4382e68](https://github.com/cursor/plugins/commit/4382e68) |
| 2026-10-18 | 0.15.27 | `maintain-formal-verification-skill` | [7b353f7](https://github.com/cursor/plugins/commit/7b353f7) |
| 2026-10-21 | 0.15.30 | `/statechart` for TLA+ models | [eb4db2b](https://github.com/cursor/plugins/commit/eb4db2b) |
| 2026-11-19 | 0.15.46 | `/statechart` on native Windows | [PR #1292](https://github.com/cursor/plugins/pull/1292) |
| 2026-11-28 | 0.15.49 | Lean 4 proofs in `/statechart` | [4d5593e](https://github.com/cursor/plugins/commit/4d5593e) |
| 2026-12-03 | 0.15.51 | `/no-prose`, `/reframe` recipe | [PR #1422](https://github.com/cursor/plugins/pull/1422) |

- **Beta label**: the author's launch post ties the formal verification skill to v0.15.27 and calls it "still in beta". — [X post](https://x.com/poteto/status/2111926622278521253), read through a search result because the page returned 402
- **No newer pstack commit**: nothing changed under `pstack` or its Claude Code tree between 2026-12-20 and the pinned commit. — [history](https://github.com/cursor/plugins/commits/main/pstack)

### Inferences
- Inference: the post's v0.15.27 and the repository's 0.15.26 differ by one bump on the same day. The date is what matters.

### Gaps
- There is no changelog file, so the table comes from commit messages.

## 3. License, advisories, supply chain, network and telemetry

### Takeaway
pstack itself is MIT, with matching files. The wider repository has no root LICENSE file. No advisory is published. `/statechart` downloads pinned, checksum-verified tools at its first run. The pack also contains one `curl | sudo sh` step, in a skill unrelated to verification.

### Cited Findings
- **License**: `pstack/LICENSE` is MIT (2026 Lauren Tan) and `plugin.json` agrees. The root README says MIT, but the root has no LICENSE file and the GitHub API reports no license. — [pstack/LICENSE](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/LICENSE), [repo API](https://api.github.com/repos/cursor/plugins)
- **Advisories**: 0 published. — [advisories API](https://api.github.com/repos/cursor/plugins/security-advisories)
- **Static analysis**: a user who vendors the skills reported four CodeQL alerts. The ones read are medium severity and in test files. Open. — [#1459](https://github.com/cursor/plugins/issues/1459), opened 2026-12-07
- **Downloads by `/statechart`**: the first TLA+ run installs TLC 1.7.4 (pinned by SHA-256) and Java (`temurin-25`, no checksum in the script) through `mise`. The Lean mode installs Lean 4.34.1 with a SHA-256 for each platform. — [run.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/run.ts), [toolchain.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/lean/toolchain.ts)
- **`create-formal-verification-skill`**: one text file with no script and no pinned tool. The agent chooses the tool, and the skill only asks for "a reproducible tool version". — [SKILL.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md)
- **Risky command**: `make-bot-ui` tells the agent to run `curl -fsSL https://tailscale.com/install.sh | sudo sh`. — [SKILL.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md)
- **Telemetry**: a text search of pstack found no telemetry and no network request in its scripts outside the tool downloads above. pstack documents no telemetry statement. — [pstack](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack)
- **Claude Code tree**: no hooks file and no `.mcp.json`. It has 60 skills, 59 of them with `disable-model-invocation: true`. — [Claude tree](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code)
- **Write surface**: `/pstack:setup-pstack` writes `~/.claude/rules/pstack-models.md`, which Claude Code loads in every new session. Generated verification skills go into the project's `.claude/skills/`. — [Claude Code adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/docs/harness/claude-code.md)
- **Updates**: Claude Code leaves auto-update off for third-party marketplaces, so the installed version stays. — [README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md)

### Inferences
- Inference: with 59 of 60 skills closed to automatic use, the standing context cost should be small, but the user must type the commands.
- Inference: the marketplace lists only two plugins for Claude Code (`origin-apps` and `pstack`), so adding it exposes few other plugins.

### Gaps
- Network behavior was read from the code, not captured.

## 4. Open issues that matter on Windows or in Claude Code

### Takeaway
The main open problem on any platform is a `/statechart` crash on specifications that extend common TLA+ modules. In Claude Code, subagents get instructions written for Cursor, and the worktree cleanup script can call a worktree safe when it is in use. Native Windows support for `/statechart` was added on 2026-11-19, but CI does not test it.

### Cited Findings
- **`/statechart` crash (open)**: it fails on a specification that extends FiniteSets, Sequences or TLC, before it checks anything. Reported with a nine-line reproduction. — [#1434](https://github.com/cursor/plugins/issues/1434), opened 2026-12-05
- **Windows line endings (issue open, fix merged)**: `/statechart` exited silently on Windows. A fix merged on 2026-11-19, but the issue is still open. — [#1170](https://github.com/cursor/plugins/issues/1170), [PR #1292](https://github.com/cursor/plugins/pull/1292)
- **Lean mode has no Windows build**: the pinned list covers only macOS and Linux. — [toolchain.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/lean/toolchain.ts)
- **Worktree cleanup (open)**: `worktree-audit.sh` looks for chats only in Cursor's folder, so under Claude Code a worktree in use can be marked safe to delete. — [#1580](https://github.com/cursor/plugins/issues/1580), opened 2026-12-18
- **Subagents (open)**: the generated Claude Code copies of the agents lack the adapter and search `~/.cursor/plugins/`. — [#1557](https://github.com/cursor/plugins/issues/1557), opened 2026-12-16
- **Subagent model (open)**: `poteto-agent` names a Cursor model, so Claude Code falls back to another one. — [#1270](https://github.com/cursor/plugins/issues/1270), opened 2026-11-17
- **Delegates skip steps (open)**: one user measured eight Claude Code delegates that skipped principle reads and to-do lists. — [#864](https://github.com/cursor/plugins/issues/864), opened 2026-10-24
- **Name collisions (open)**: 17 skills have one-word names such as `why` and `tdd`. Claude Code adds the `pstack:` prefix; hosts that read plain skill folders do not. — [#1504](https://github.com/cursor/plugins/issues/1504), opened 2026-12-11

### Inferences
- Inference: #1434 affects most practical TLA+ models, because they nearly always extend Sequences or FiniteSets. The trial should test this first.
- Inference: copying single skills into a shared skills folder loses the `pstack:` prefix and brings back the collision problem.

### Gaps
- The file that #1434 blames is unchanged at the pinned commit (blob `3fbe34f1a6b3`), and the issue has no comments. The crash itself was not reproduced here.

## 5. What Lauren Tan published on verification or software factories since 2026-12-20

### Takeaway
Nothing dated 2026-12-20 or later was found. Her latest items found are from early to mid December. They present formal methods as one more layer of checks, not as a replacement for the others.

### Cited Findings
- **Since 2026-12-20**: three searches found no post, talk or article by her, and the repository has no pstack commit from that period. — [history](https://github.com/cursor/plugins/commits/main/pstack), [unofficial fan site, data to 2026-12-06](https://poteto.fyi/en/pstack/)
- **Syntax podcast 1064 (about 2026-12-16; the page says "10 days ago")**: she says that her team models parts of its systems in TLA+ and Lean, and that this is hard because the specification is written in a different language from the code. — [transcript](https://syntax.fm/show/1064/stop-writing-markdown-for-your-ai/transcript)
- **X posts on "software factory" (2026-12-07 and shortly after)**: she calls the term a "meaningless weasel word" and names concrete techniques instead, among them TLA+ model checking and proof assistants. — [TestMu AI article, 2026-12-10](https://www.testmuai.com/blog/software-factory/), [X post](https://x.com/poteto/status/2130046873268334977), read through a search result because the page returned 402
- **Talk "All Code Is Slop (Except Mine)" (AI Engineer, 2026-11-14)**: TLA+ on major user flows and Lean on an in-house virtualization library "found several bugs". She gave no count (self-reported). — [talk notes on the fan site](https://poteto.fyi/en/interviews/all-code-is-slop-except-mine-lauren-tan-spacexsi/)
- **Earlier position**: a review of her September talk says that she had not used Lean or TLA+ herself at that time. — [redreamality, 2026-10-05](https://redreamality.com/blog/lauren-tan-poteto-trust-before-parallel/)

### Inferences
- Inference: her own formal methods practice started between late September and mid November 2026, the same period in which the skills appeared. The skill therefore rests on about two to three months of experience.

### Gaps
- X could not be read directly, so a post after 2026-12-20 may exist.

## 6. Independent reception and measured benefit

### Takeaway
Reviews are mostly positive about the ideas and critical of cost and ceremony. No independent measurement of better code or more bugs found was located, and no review tested `create-formal-verification-skill`.

### Cited Findings
- **Flavio Copes (updated 2026-12-14)**: calls the habits solid but "more ceremony than plenty of tasks need", and warns about token use. No measurements. — [review](https://flaviocopes.com/pstack/)
- **Tenten field guide (pstack 0.15.50, data as of 2026-12-01)**: ran 19 commands in Claude Code 2.1.332 on synthetic inputs. `/statechart` returned a three-step counterexample and then a passing corrected model. It does not mention `create-formal-verification-skill`. The site also promotes its own pstack guide. — [field guide](https://developer.tenten.co/pstack-skills-field-guide)
- **Throughput claims (self-reported)**: 2,500 pull requests a month, then 3,000, then 11,000 for a team with a revert rate near 0.5%. Reviewers note that no independent audit exists. — [Tenten](https://developer.tenten.co/lauren-tan-ai-agent-prompt-playbook), [Syntax](https://syntax.fm/show/1064/stop-writing-markdown-for-your-ai/transcript), [TestMu AI](https://www.testmuai.com/blog/software-factory/)
- **Hacker News**: a search for "pstack" returned no thread about it. — [search API](https://hn.algolia.com/api)

### Inferences
- Inference: the best outside evidence for the approach comes from research on agents with model checkers, which does not test pstack. See the formal methods note on Specular (arXiv 2607.25333).

### Gaps
- No with/without comparison of any pstack skill was found.

## 7. Closest alternatives

### Takeaway
Superpowers is the closest general workflow pack, but it has no formal methods. No separately developed generator of project-level formal verification skills was found; the listings seen were copies of pstack.

### Cited Findings
- **[obra/superpowers](https://github.com/obra/superpowers)** (343,797 stars, MIT, v7.1.0 of 2026-12-12, [API](https://api.github.com/repos/obra/superpowers)): a fixed workflow around test-driven development with a `verification-before-completion` skill. It generates no project skill and mentions no formal methods.
- **[Anthropic: verification loops with skills](https://claude.com/blog/building-verification-loops-in-claude-code-with-skills)** (2026-07-22): use the built-in `/verify` first, then write a project skill by hand or with `skill-creator`. It covers no formal methods and gives no measurements.
- **[agent-formal-verify](https://github.com/michael-denyer/agent-formal-verify)** (74 stars, GPL-3.0-only, 0.5.5): brings its own tested helpers for TLC, Lean and Kani. pstack instead lets the agent choose the tool and write the check.
- **[younes-io/agent-skills](https://github.com/younes-io/agent-skills)** (23 stars, MIT): writes and runs TLA+ checks and proofs, and leaves no project skill behind.
- **[Specula, the Specular project](https://github.com/specula-org/specula)**: a full bug-finding pipeline for concurrent systems that checks the model against real execution traces. It is a tool to run, not a skill generator.
- **[PickleBoxer/pstack](https://github.com/PickleBoxer/pstack)** (78 stars, MIT): a third-party port of pstack to Claude Code. The official Claude Code tree now covers the same need.

### Inferences
- Inference: pstack's distinct contribution is the generated project skill with a coverage record and a sync commit. The checking tools themselves are available elsewhere.

### Gaps
- The skill catalogues list many copies with the same names. They were not opened one by one.
