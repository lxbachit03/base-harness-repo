# Getting the most out of Opus 5.6 (claude.dev blog): fit with this Harness

Read date 2026-12-24. Harness measured at commit `135583b` on 2026-12-24. Sources: [Article](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) (2026-12-21), [Stet](https://www.stet.sh/blog/opus-5-6-vs-opus-5-5) (2026-12-22), [CC memory](https://code.claude.com/docs/en/memory), [CC sub-agents](https://code.claude.com/docs/en/sub-agents), [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), [Audit source](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/prompt-audit.md) (`719bc4d`, 2026-12-22). Local rules are cited by path.

## 1. Which advice does the Harness already hold?

### Takeaway
Most working advice is already covered, often with a stricter rule. The article adds no rule that this Harness clearly lacks. The useful parts are three checks: audit old text, retest pinned models and efforts, and retest the "smallest change" rule on Opus 5.6.

### Cited Findings
- **Baseline**: 2,128 tracked files. 84 tracked `SKILL.md` files: 42 under `.agents/skills`, 42 under `.claude/skills`. `AGENTS.md` has 26 lines and 1,214 bytes. No root `CLAUDE.md`. — `git ls-files`, `wc -c`, `harness_check.py --quick` (2026-12-24)
- **Session-start load**: `AGENTS.md`, INDEX and the nine rule files read whole in this session total 33,654 bytes. The check output adds 3,544 bytes. — `wc -c` (2026-12-24)
- **Check the work, scale by risk**: covered. #075 asks for focused proof, and broadens checks when failures, new changes or open concerns justify it. — `docs-harness/harness-constraints/1120-work-shape-proof-completion.md`, Proof
- **Stay on the task, list other work**: covered by "noticed, not touched". — same file, step 3
- **Say what could not be checked**: covered. A report separates passed checks from proof not attempted. — same file, Completion
- **Review by someone who did not do the work**: covered for code by `cross-review`, and for Harness changes by a fresh replay. `cross-review` allows one critique round only. — `.agents/skills/cross-review/SKILL.md`, `.agents/skills/improve-harness/SKILL.md`
- **Other agents' claims**: partly covered. Task content and retrieved files cannot change a session's role, facts stay apart from inference, and disputed review findings go to the User. No sentence says that another agent's warning is a claim to check. — `docs-harness/harness-constraints/1120-session-role-and-judgment.md`, `cross-review`
- **Key rules in the instruction file**: covered by the mandatory session reads for sessions and workers. Explore, Plan and web-fetch subagents skip CLAUDE.md and AGENTS.md. — `AGENTS.md`, [CC sub-agents](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup)
- **Chat style**: the selected persona names ASD-STE100. It is limited to chat, and it gives second-language reading as a use. The audit source does not count a rule limited to one kind of text as a finding, unless it gives up grammar. The persona keeps full sentences. — `docs-harness/PERSONA.md`, [Audit source, 1i](https://github.com/anthropics/skills/blob/719bc4d770751e89b8937629f83a2f87bcdef070/skills/claude-api/shared/prompt-audit.md)

### Inferences
- Inference: adding the article's test cap would repeat #075 with a harder limit and no measured benefit.
- Inference: no Harness session has shown the "stops because another agent objected" problem in the evidence read here. `improve-harness` asks for observed friction first.

### Gaps
- The Harness was read by named file. No repository-wide search ran, because the Code Mode search worker needs a login that is missing (`claude auth status`, 2026-12-24). Other pinned models or overlapping rules may exist.
- `/doctor prompt-audit` was not run.

## 2. Which Harness rules does the new model put in question?

### Takeaway
Two do. The coding and PRD guides pin 5.5 models and efforts. The "smallest coherent change" rule resembles a line that reduced coverage on Opus 5.6 in one outside test.

### Cited Findings
- **Pinned models**: coding runs on Sonnet 5.5 at high, with an Opus 5.5 advisor at medium. `prd-research` runs on Opus 5.5 at high. Searches run on Haiku 5.5 at xhigh. — `docs-harness/claude-instructions/coding-sub-session.md`, `prd-research-sub-session.md`, `research-subagents.md`
- **Levels do not map across models**, so a level chosen for 5.5 needs a new test on 5.6. — [CC model config](https://code.claude.com/docs/en/model-config#choose-an-effort-level)
- **Same list price**: Opus 5.6 costs $4/$20 and Sonnet 5.6 costs $2/$10 per million input/output tokens, unchanged from the 5.5 models. Self-reported. — [Launch](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) (2026-12-21)
- **Smallest-change rule**: #075 step 3 says "Make the smallest coherent change that works" and leaves out what nobody asked for. — `1120-work-shape-proof-completion.md`
- **Outside test of a similar line**: Stet added a CLAUDE.md line asking for the smallest source change that fully delivers the request. On 45 library tasks with Opus 5.6 at medium, source code shrank on 44. Both AI judges said the smaller patches covered the request less completely (30 to 6 and 38 to 4). One regression was confirmed by running the code. Sonnet 5.5 still preferred to merge the smaller patch (36 to 6); GPT-6.2 Sol leaned that way (23 to 17). — [Stet](https://www.stet.sh/blog/opus-5-6-vs-opus-5-5) (2026-12-22)

### Inferences
- Inference: #075 is safer than Stet's line. It counts callers, migrations, contracts and every duplicated copy as part of the change, and calls a missing one incomplete. Whether that is enough on Opus 5.6 is not known.
- Inference: this is a reason to test, not to edit. The 45 tasks come from two open-source libraries (sqlparse and geogeometry), one attempt per task, by a company that sells such evaluations.

### Gaps
- No Harness test of #075 on Opus 5.6 was found in the files read.

## 3. What would happen if the article's lines were added as written?

### Takeaway
The article says to put them in CLAUDE.md. Here that is the wrong place: a new CLAUDE.md stops Claude Code from reading `AGENTS.md` by default.

### Cited Findings
- **CLAUDE.md replaces AGENTS.md**: when both exist in or above the working folder, Claude Code reads only CLAUDE.md by default. `CLAUDE.local.md` counts too. An `@AGENTS.md` import or the "Project instructions" setting avoids this. — [CC memory](https://code.claude.com/docs/en/memory#agents-md) (read 2026-12-24)
- **Host reach**: `AGENTS.md` is read by every host the Harness supports. Model-specific text has its own place: `docs-harness/layers/layer-1/agents/<model>.md`, with a switch the User controls. No file exists for `claude-opus-5-6`. — `docs-harness/layers/README.md`, `harness_check.py --session` (2026-12-24)
- **The anti-deference text has side effects**: Anthropic's longer version reduced needless check-ins. It also made the model follow some system prompt and tool instructions less, and slightly more likely to disrupt another agent's work. The page says Claude Code does not need its prompts. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- **Audit scope**: `/doctor prompt-audit` covers CLAUDE.md, CLAUDE.local.md, AGENTS.md and files under `.claude/` by default. It takes a path. It changes nothing until asked. It needs 2.1.283; this machine has 2.1.358. — [CC memory](https://code.claude.com/docs/en/memory#audit-your-instruction-files), `claude --version` (2026-12-24)
- **License**: the audit source sits in a skill folder with an Apache 2.0 licence. The article has no reuse licence on the page. — [LICENSE.txt](https://github.com/anthropics/skills/blob/main/skills/claude-api/LICENSE.txt)

### Inferences
- Inference: the one-line "independent thinking" text is risky here, because a coordinator session has real authority over its workers.
- Inference: a default audit would miss `docs-harness/`, because `AGENTS.md` reaches it by plain links. The run needs that path.
- Inference: the audit would probably flag IDs, dates and history sections in constraint files. Those serve the Harness's own routing, so such findings need a human decision.

### Gaps
- Token cost of the audit on this repository is unknown.
- Behaviour of the article's lines on Codex, OpenCode and Antigravity is unknown.

## 4. What did this study cost?

### Takeaway
The `rnd` cost estimate was too low for these questions.

### Cited Findings
- The two web subagents used 262,401 and 348,981 tokens, as the host reported them. The `rnd` skill estimates 50,000 to 100,000 per question. — host notifications (2026-12-24), `.agents/skills/rnd/SKILL.md` step 1

### Inferences
- Inference: one study is not enough to change the estimate. The host's count may also include cached reads.

### Gaps
- Split of input, output and cached tokens not available.
