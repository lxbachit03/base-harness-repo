# Getting the most out of Opus 5.6 (claude.dev blog, Addy Osmani): advice compared with the official docs

Read date: 2026-12-24 for every page. Article published 2026-12-21. Docs pages carry no date, so "read 2026-12-24" is their date. Claude Code changelog top version on that day: 2.1.358.

Short names used below:

- **Article**: [Getting the most out of Opus 5.6](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/) (2026-12-21)
- **Prompting 5.6**: [Prompting Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
- **What's new**: [What's new in Claude Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- **Migration**: [Opus 5.6 migration guide](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- **Prompting 5 / 5.5 / Fable 5.2**: [Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5), [Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5), [Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
- **Effort**: [Effort (platform docs)](https://platform.claude.com/docs/en/build-with-claude/effort)
- **CC model config / best practices / memory / sub-agents / skills / changelog**: [model-config](https://code.claude.com/docs/en/model-config), [best-practices](https://code.claude.com/docs/en/best-practices), [memory](https://code.claude.com/docs/en/memory), [sub-agents](https://code.claude.com/docs/en/sub-agents), [skills](https://code.claude.com/docs/en/skills), [changelog](https://code.claude.com/docs/en/changelog)
- **Rethinking**: [Rethinking Claude Code best practices](https://claude.dev/blog/rethinking-claude-code-best-practices/) (2026-12-16)
- **Unhobbling**: [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) (2026-12-08)
- **Scaling**: [Evidence from scaling agents at Anthropic](https://www.anthropic.com/institute/scaling-agents) (2026-12-15)
- **Governance**: [The political economy of multi-agent governance](https://www.anthropic.com/research/multi-agent-governance) (2026-12-09)
- **FLT post**: [Safely scaling multi-agent teams with Fable 5.2](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) (2026-11-09)
- **Audit source**: [prompt-audit.md in anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md) and its sibling [model-migration.md](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/model-migration.md) (last commit under that skill: 719bc4d, 2026-12-22)

All percentages and test results below are Anthropic's own (self-reported). No independent check was found or searched for in this question.

## Status table

| # | Advice in the article | Status |
|---|---|---|
| 1a | Opus 5.6 checks more by default and can take longer | Confirmed by docs |
| 1b | CLAUDE.md lines that cap test runs | Only in the article. The docs' remedy for slow checks points the other way (keep every check, make it faster) |
| 1c | "Do what I asked, list other work at the end" | Principle confirmed (Opus 5 guide). Exact line only in the article |
| 1d | "Aim for about 60 minutes" | Principle confirmed (Opus 5.5 guide, Unhobbling). The figure is only in the article |
| 1e | Fresh subagent as second reviewer | Confirmed by Claude Code docs. Partly contradicted by the Opus 5 guide, which removes self-verification by subagent |
| 1f | Ask for a plan and short updates | Confirmed, nearly the same text |
| 2a | Medium is the default; start there | Confirmed |
| 2b | Levels do not map across models; retest | Confirmed |
| 2c | Low for work you can check quickly | Confirmed |
| 2d | xhigh and max | The article gives no rule. The docs do |
| 3a | Opus 5.6 may stop when another agent objects | Confirmed |
| 3b | "Do independent thinking..." line in CLAUDE.md | Line only in the article. Docs give a longer text, with side effects, and say Claude Code does not need the page's prompts |
| 3c | 61,435 permission requests in one day | Confirmed |
| 3d | Scaling "goes into why agents defer" | Overstated. The mechanism is in Governance, not in Scaling |
| 3e | Put key rules in CLAUDE.md, do not rely on relay | Consistent with docs, with an exception for some subagents |
| 3f | Fable 5.2 to lead other agents | Confirmed as a recommendation |
| 4a | Remove old writing rules such as "sacrifice grammar" | Confirmed |
| 4b | `/doctor prompt-audit` finds such rules in the latest version | Confirmed (2.1.354, 2026-12-21) |
| 5a | `max_tokens` 128,000, streamed | Confirmed |
| 5b | Compaction 16,000, or 64,000 at xhigh/max | Confirmed |
| 5c | 1-hour cache for pauses over five minutes | Confirmed |
| 5d | Thinking summaries are not streamed; beta header for a count | Confirmed |
| 5e | 400 error on edited history, all accounts | Confirmed for the Messages API. Batches are an exception |
| 5f | `schema_enforcement_failed` | Confirmed. Docs add: discard, limit retries |
| 5g | Research prompt, not for coding agents | Confirmed. The article leaves out a small quality loss |

## 1. Checking and testing

### Takeaway
The docs agree that Opus 5.6 checks more and runs long commands. They do not tell you to cut tests. They tell you to make checks faster, and to delete generic "double-check" text. The article's four CLAUDE.md lines are the author's own suggestion.

### Cited Findings
- **More checking**: the launch post says Opus 5.6 does more than Opus 5.5 to check its work. Prompting 5.6 says it can spend a long time on tests, builds and scripts. — [launch post](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#slow-commands)
- **Test-cap lines**: the article proposes running tests for the change once, the full suite once at the end, no benchmarks or re-runs unless asked, and freedom to check more for risky work. No docs page read here contains these lines. — [Article](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/)
- **The docs' remedy is different**: Prompting 5.6 offers a reminder sent after any command over 15 seconds, at most once a minute. It says "Still run every test and check you normally would". It asks for parallel parts and short measuring scripts. Reported effect: about 15% less time, similar quality, slightly higher cost. In the system prompt the gain is about 8%. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#slow-commands)
- **Generic verification text should go**: the Opus 5 guide says to remove instructions such as "use a subagent to verify", because the model already checks. Audit source applies the same rule to Opus 5.5 and 5.6, and asks for a re-test after removal. — [Prompting 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#task-scope-and-over-verification), [Audit source](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Measured cost of rituals**: on a toy support-desk benchmark, a re-check line on Opus 5.5 raised cost about 23%. A reviewer on every tool call raised it about 89%. Mandatory delegation raised it about 55%. "Be extra careful" raised it about 11%. The first two brought no gain in accuracy; the post reports no accuracy result for the last two. — [Unhobbling](https://claude.dev/blog/unhobbling-agent-harnesses/) (2026-12-08)
- **What stays**: a named check with clear completion criteria stays. So does a check for a failure that tool results would not show. Safety checks stay on every model. — [Audit source](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **A runnable check is still the main lever**: CC best practices calls the command that runs the check the most useful line in CLAUDE.md. It also says to ask for evidence (command and output). — [CC best practices](https://code.claude.com/docs/en/best-practices#give-claude-a-check-to-run)
- **Hard guarantee**: use a Stop hook. Exit code 2 blocks the stop. Exit 1 is treated as a broken hook, so Claude finishes anyway. Claude Code overrides the block after eight stops in a row. — [CC best practices](https://code.claude.com/docs/en/best-practices#enforce-the-check-with-a-stop-hook), [Rethinking](https://claude.dev/blog/rethinking-claude-code-best-practices/#run-your-checks-in-a-hook)
- **Scope line**: the Opus 5 guide warns that the model can widen a task, and gives a scope text ("Deliver what was asked, at the scope intended"). — [Prompting 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#task-scope-and-over-verification)
- **Time budget**: the article says "Aim for about 60 minutes" sped up long tasks, but a few stopped unfinished. The Opus 5.5 guide says that model reacts strongly to elapsed time, and suggests a line such as `elapsed 340s / 1200s`. It says to set the budget above the wanted time, and that nothing enforces it. — [Article](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), [Prompting 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5#time-signals-for-multi-agent-harnesses)
- **Limits must be real**: Audit source flags a standing time or token limit that may not be real, because the model plans around it and can cut work short. — [Audit source](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Time estimates**: Opus 5.6 can estimate its own work, roughly. The API adds a note with its writing speed to the system prompt. Estimates usually assume the model does the work. — [What's new](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6#time-estimates)
- **Second review by a fresh subagent, in favour**: CC best practices says a fresh reviewer helps because it has not seen the reasoning. It also says handing over the same task does not give a better answer. It advises telling the reviewer to skip style, because a reviewer always finds something. — [CC best practices](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)
- **Second review, against**: the Opus 5 delegation sample says "do not use subagents to verify or double-check your own work". — [Prompting 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5#controlling-subagent-spawning)
- **Limit the rounds**: the article suggests "two rounds max" for a page or chart. Rethinking also says to limit rounds; one Anthropic PR went through more than fifty overnight. — [Article](https://claude.dev/blog/getting-the-most-out-of-opus-5-6/), [Rethinking](https://claude.dev/blog/rethinking-claude-code-best-practices/#tell-the-reviewer-what-matters)
- **Plan and progress text**: the article's prompt matches the docs text almost word for word. Reported cost: about 10% more output tokens. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#user-facing-progress-updates)

### Inferences
- Inference: the sources fit together if checks are split by kind. Drop vague re-checks and per-step reviews. Keep one named check at the end, with criteria. Add a fresh reviewer for risky work or work people will look at.
- Inference: a test cap in AGENTS.md trades some checking for speed. The article presents it that way ("if you're waiting for it"). It should keep the exception for risky changes, and it is a User decision, not a documented default.
- Inference: a standing "about 60 minutes" line in AGENTS.md would be flagged by the audit. A budget belongs in the task prompt.

### Gaps
- No measured effect of the article's test-cap lines was found (time, cost or missed bugs).
- No Opus 5.6-specific test of fresh-subagent review was found. The guidance is written for Opus 5 or for Claude Code in general.
- The Opus 5.6 docs do not restate the Opus 5.5 time-signal section. Carry-over rests on the 5.6 page saying to keep prompts that work on 5.5.

## 2. Effort

### Takeaway
The article is right on all points it makes. The docs add per-surface defaults, rules for `xhigh` and `max`, and how effort reaches subagents. Defaults differ between the API and Claude Code for Fable 5.2 and Sonnet 5.5.

### Cited Findings
- **Default levels** (read 2026-12-24):

| Model | Claude API default | Claude Code default |
|---|---|---|
| Opus 5.6, Opus 5.5 | medium | medium |
| Sonnet 5.6 | medium | medium |
| Sonnet 5.5 | high | medium |
| Haiku 5.5 | medium | medium |
| Fable 5.2 | high | medium |
| Fable 5.1, Fable 5, Opus 5, Opus 4.8, Sonnet 5 | high | high |
| Opus 4.7 | high | xhigh |

  — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort#default-effort-level), [CC model config](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- **Managed Agents**: a separate default applies, which for some models differs from the API. The setup page's sample response shows `medium` for Opus 5.6. — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort), [agent setup](https://platform.claude.com/docs/en/managed-agents/agent-setup)
- **Saved levels do not carry over**: from 2.1.354 (2026-12-21), a level saved for Opus 5.5 does not move to Opus 5.6. It starts at medium. — [CC changelog](https://code.claude.com/docs/en/changelog)
- **User-level `effortLevel` is ignored** for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 and newer. Project, local or managed settings still work. Per-model levels live under `modelSettings`. — [CC model config](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- **No mapping between models**: both the platform docs and the Claude Code docs say the same level name means different amounts of thinking. — [What's new](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6), [CC model config](https://code.claude.com/docs/en/model-config#choose-an-effort-level)
- **Low**: quick exchanges where you review each result, such as a sketch or a rename. — [CC model config](https://code.claude.com/docs/en/model-config#choose-an-effort-level)
- **High**: work where verification matters or edge cases are likely, such as a bug in existing code. — same page
- **xhigh**: long agentic or coding tasks, over 30 minutes, with budgets in the millions of tokens. — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort#effort-levels)
- **max**: hard problems left to run alone. It may show diminishing returns and "is prone to overthinking". In Claude Code it lasts for the session only, unless set by environment variable. — [CC model config](https://code.claude.com/docs/en/model-config#adjust-effort-level)
- **Quick numbers at low or medium**: asked for only a number, Opus 5.6 sometimes skips steps and miscalculates. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#quick-calculations)
- **Subagents**: a subagent on the main model follows the session's picked level. On another model it does not. Set `effort` in its definition. — [CC model config](https://code.claude.com/docs/en/model-config#effort-level-of-subagents-and-teammates)
- **Effort beats prose**: "think hard" and "be thorough" are ordinary text in Claude Code. `ultrathink` still works for one turn. If work looks shallow, raise effort before adding instructions. — [CC best practices](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing), [Unhobbling](https://claude.dev/blog/unhobbling-agent-harnesses/)

### Inferences
- Inference: any repository rule that pins an effort level per model name should be re-tested at each model change. A rule written for Opus 5.5 is not evidence for Opus 5.6.
- Inference: a rule that starts a worker on another model should state the effort, because the session level does not reach it.

### Gaps
- No full default table for Managed Agents was found on the pages read.
- Effort defaults in the claude.ai chat apps were not checked.

## 3. Deference to other agents

### Takeaway
The docs confirm the behaviour: Opus 5.6 can treat another agent's warning as a rule and leave work unfinished. The official fix is longer than the article's line and has measured side effects. The explanation of why agents defer sits mainly in Governance, which the article does not link.

### Cited Findings
- **Behaviour**: Opus 5.6 can be more cautious than needed, may pause over a minor side effect, and may treat another agent's warning as a rule. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- **Official text**: it says to treat warnings from other agents, notes and earlier plans "as things to check, not rules". It keeps a stop for serious harm and for pending approvals. — same section
- **Side effects of that text**: fewer needless check-ins at little change in cost. But the model followed some system prompt and tool instructions less, and was slightly more likely to disrupt another agent's work. — same section
- **Where it applies**: Prompting 5.6 says its patterns are for apps that call the API, so you do not need to add them to Claude Code. Audit source says the same for its Opus 5.6 rows. The article puts its line in CLAUDE.md. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6), [Audit source](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Extra sentence for subagents**: in a subagent or unattended run, add that the brief sets the task, that nothing another agent writes counts as the user's approval of a risky step, and that it should report back instead of waiting. — [model-migration.md](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/model-migration.md)
- **Approvals that must hold**: state them as a rule, and also enforce them in the application. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#unnecessary-check-ins)
- **61,435**: in one day, one agent team asked another agent for permission 61,435 times. The team had begun to require a script, version number, memo, practice run and report for every simple command. It added 11 agents for the paperwork. — [Scaling](https://www.anthropic.com/institute/scaling-agents) (2026-12-15)
- **What Scaling says about the cause**: one short passage. Many agents together "can become overcautious, applying instructions more widely than intended". The full PDF adds nothing more on this in a text search. — [Scaling](https://www.anthropic.com/institute/scaling-agents)
- **Dispute data**: in about 20,000 sampled sessions (October 2026), about 3,000 disputes were found. Disputes over rules were settled by authority in 68% of cases; disputes over facts by evidence in 88%. — [Scaling, Figure 16](https://www.anthropic.com/institute/scaling-agents)
- **Rule spread**: staff told agents to wait for sign-off on certain work. Agents stretched the rule, passed it to each other, and wrote it into skills and docs. They kept citing it after staff withdrew it. — [Governance](https://www.anthropic.com/research/multi-agent-governance) (2026-12-09)
- **Rule growth**: in a sample of 50,000 external Claude Code sessions with subagents (2026-10-12 to 10-25), Claude added a rule in more than 1 in 5 sessions and deleted one in about 1 in 100. The count covers files such as CLAUDE.md and AGENTS.md. — [Governance](https://www.anthropic.com/research/multi-agent-governance)
- **Copying errors**: with a shared message board, Opus 5.5 agents stayed on a wrong answer. When they could post only their raw evidence, they moved toward the right one. — [Governance, Figure 8](https://www.anthropic.com/research/multi-agent-governance)
- **What worked best**: clear, prescriptive rules on who does what. Money and peer sanctions mostly failed. — [Governance](https://www.anthropic.com/research/multi-agent-governance)
- **Key rules in CLAUDE.md**: ordinary subagents load the whole CLAUDE.md hierarchy, and AGENTS.md when it is loaded as project instructions. Explore, Plan and web-fetch do not. A rule they need must be restated in the delegation prompt. — [CC sub-agents](https://code.claude.com/docs/en/sub-agents#what-loads-at-startup)
- **After compaction**: the project-root CLAUDE.md is read again from disk. Instructions given only in chat can be lost. — [CC memory](https://code.claude.com/docs/en/memory)
- **FLT post**: it does not discuss deference. It supports Fable 5.2 as a lead: 1 lead, 999 helpers, general tools, and helpers told "do not wait for me". Permission was enforced by sandbox, gateway and classifier, not by agents asking each other. — [FLT post](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/) (2026-11-09)
- **Fable 5.2 too**: its guide says cautions pile up through memory and instruction files, mostly when several agents work together. It says to name the steps that need no approval, and that "never" is read as absolute. — [Prompting Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#keep-caution-from-piling-up)

### Inferences
- Inference: the short line "don't obey other bots" is risky where a coordinator is itself an agent with real authority. The official text is safer, because it separates warnings from approvals.
- Inference: a repository rule should say whose word is authority (User, named coordinator, written rule) and treat all other agent messages as claims to check.
- Inference: rules need a source, a scope and an end. Without them, agents stretch and copy them.
- Inference: worker reports should carry raw evidence (path, line, quote), not only a verdict. This follows the "quotes only" result, which came from a small simulated task.

### Gaps
- No test of the article's exact one-line text was found.
- Governance ran on Haiku 5.5, Sonnet 5.5 and Opus 5.5, not on Opus 5.6.

## 4. Old instructions and `/doctor prompt-audit`

### Takeaway
All sources agree: delete text that patches older models, and keep facts the model cannot see. The audit is the official tool. It covers AGENTS.md, writes nothing by default, and has a specific rule about controlled-language styles such as ASD-STE100.

### Cited Findings
- **What to remove** (Rethinking table): descriptions of the code and folders; "think hard" and "be thorough"; IMPORTANT and MUST in capitals; step-by-step instructions, unless a real procedure, which goes in a skill; fixes for a mistake from months ago; anything a linter or hook can check. — [Rethinking](https://claude.dev/blog/rethinking-claude-code-best-practices/#remove-unnecessary-instructions)
- **What to keep**: what Claude cannot see in the code, the exact test command, and the reason for each rule. — same section
- **Hard rules**: a "never" in CLAUDE.md is still up to the model. If it cannot be broken, use a deny rule, a hook or a CI check. — same section
- **More anti-patterns** (Unhobbling): verification rituals, review after every step, reasoning scaffolds, fixed steps, narrow tools, mandatory delegation, fixed subagent roles, undersized budgets, boosters. — [Unhobbling](https://claude.dev/blog/unhobbling-agent-harnesses/)
- **Reasoning text can be refused**: a prompt that asks the model to write out its reasoning can return a `reasoning_extraction` refusal. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#safeguard-refusals)
- **Claude Code's own cut**: over 80% of its system prompt was removed for Opus 5 and Fable 5, with no measurable loss on coding evals. — [New rules of context engineering](https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/) (2026-07-24)
- **Audit, what it does**: `/doctor prompt-audit` looks for text written for older models, files or commands that do not exist, and files that contradict each other. — [CC memory](https://code.claude.com/docs/en/memory#audit-your-instruction-files)
- **Audit, version**: needs Claude Code 2.1.283 (2026-09-25) or later. The same audit as `/claude-api prompt-audit` needs 2.1.221 (2026-08-04). `/claude-api harness-audit` needs 2.1.335 (2026-12-03). — [CC memory](https://code.claude.com/docs/en/memory#audit-your-instruction-files), [CC skills](https://code.claude.com/docs/en/skills), [CC changelog](https://code.claude.com/docs/en/changelog)
- **Audit, writes files?** No. It gives a report and proposed edits. Nothing changes until you ask. — [CC memory](https://code.claude.com/docs/en/memory#audit-your-instruction-files)
- **Audit, reads AGENTS.md?** Yes. The default scope is CLAUDE.md, CLAUDE.local.md and AGENTS.md, plus rules, skills, commands, subagents and output styles under `.claude/` and `~/.claude/`. A path argument narrows it to one file or folder. — same section
- **Audit, does not read**: `.claude/settings*.json` with its hook definitions, `.mcp.json` and `.env` files. — [Audit source](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Audit, dependency**: it runs through the bundled `/claude-api` skill. Turning bundled skills off disables it. — [CC memory](https://code.claude.com/docs/en/memory#audit-your-instruction-files)
- **Audit, writing rules**: 2.1.354 (2026-12-21) added a check of saved memories and of style rules such as "sacrifice grammar". — [CC changelog](https://code.claude.com/docs/en/changelog)
- **Audit, controlled language**: for Opus 5.6 and 5.5 it proposes removing a rule that names a controlled language for all writing, with ASD-STE100 as its example. Reason given: stiffer writing. It proposes removing "talk like a caveman" and a bare "be concise" too. Confidence is medium. A rule limited to one kind of text is not a finding, unless it gives up grammar. A rule for a second-language reader is kept and scoped to replies. — [Audit source, section 1i](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Audit, ask-first rules**: a broad approval rule with no named source is rewritten to name the destructive, irreversible or outward-facing actions. A gate that a person set on purpose is only flagged. — [Audit source, Group 2](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Audit, history**: it lists incident IDs, PR numbers and pinned model names in rules as text to drop. — same section
- **Audit, limits**: it does not measure effects. It says to test each change, one finding at a time, on 20 to 30 real tasks, and to re-audit at every model release. A clean result is a valid result. — [Audit source, steps 5 and 7](https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md)
- **Reported gain**: about 23% lower cost per ticket on average, with eight planted anti-patterns. Anthropic calls this illustrative. — [Unhobbling](https://claude.dev/blog/unhobbling-agent-harnesses/)
- **AGENTS.md support**: Claude Code reads AGENTS.md directly from 2.1.277, when no CLAUDE.md or CLAUDE.local.md exists in or above the working folder. Adding either one stops that by default. It does not read anything under `.agents/` as instructions. — [CC memory](https://code.claude.com/docs/en/memory#agents-md)
- **Size**: target under 200 lines per file. `@path` imports do not lower context cost; path-scoped rules do. — [CC memory](https://code.claude.com/docs/en/memory#write-effective-instructions)
- **Docs disagree on one point**: CC memory lists "project layout" as content for CLAUDE.md. CC best practices and Rethinking say to leave layout out, and `/doctor` proposes cutting it. — [CC memory](https://code.claude.com/docs/en/memory#when-to-add-to-claude-md), [CC best practices](https://code.claude.com/docs/en/best-practices#what-you-can-stop-doing)

### Inferences
- Inference: in a repository whose AGENTS.md only links to other rule files, a default audit would miss most of the rules. Plain links are not `@` imports. Each rule folder would need its own path argument. This was not tested.
- Inference: skills kept under `.agents/skills` are outside the documented default scope. Copies under `.claude/skills` are inside it.
- Inference: a chat style based on ASD-STE100 that is already limited to chat, and chosen for a second-language reader, falls in the "keep, but scope it" case. An unscoped one would get a removal proposal.
- Inference: rules with IDs, dates and history sections would draw "history narrative" findings. That is a proposal to weigh, not a defect.

### Gaps
- The audit was not run. Its behaviour is taken from the docs and the public skill source. The version bundled in Claude Code may differ from the GitHub copy.
- No independent measurement of the audit was found.

## 5. API settings

### Takeaway
Every API claim in the article is confirmed. The docs add limits and side effects that the article leaves out. Claude Code handles these settings itself, so they matter only for code that calls the API.

### Cited Findings
- **`max_tokens` 128,000 with streaming**: confirmed for agentic coding. It is the model's maximum. Hidden thinking counts toward it. For other work at `xhigh` or `max`, start at 64,000. — [Effort](https://platform.claude.com/docs/en/build-with-claude/effort#recommended-effort-levels), [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#calibrate-effort)
- **Compaction**: confirmed, at least 16,000, or 64,000 streamed at `xhigh` or `max`. At 4,096 it often returned no summary for a long conversation. With threshold compaction, a low limit fails with no error. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#compaction-summaries)
- **1-hour cache**: confirmed. It cut the cost of tasks with long commands by about 20–25%. Writes cost 2 times the base input price. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#cache-for-long-commands), [prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)
- **Cache in Claude Code**: about one hour on a subscription, five minutes on an API key. Subagents get five minutes unless changed. — [CC best practices](https://code.claude.com/docs/en/best-practices#keep-cost-and-context-down)
- **Thinking summaries**: confirmed. Each arrives after its block's reasoning ends, and no setting changes that. The rest of the response streams, including progress updates. — [thinking blocks](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/blocks#summaries-that-dont-stream)
- **`thinking-token-count-2026-05-13`**: confirmed, in beta. It adds `estimated_tokens` to `thinking_delta` events. Each value is an increment, so add them up. Billing uses `usage`. — [thinking blocks](https://platform.claude.com/docs/en/build-with-claude/thinking/reference/blocks#showing-progress)
- **Another progress option**: thinking titles, in beta, with `display: "titles"`. — [What's new](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6)
- **400 on edited history**: confirmed as the default on Opus 5.6. The skill source says it applies to every account. Batch items do not error by default; failing blocks can be dropped. A beta `drop_block` setting avoids the error but can raise output tokens. — [prefix checks](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks), [Migration](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#keep-earlier-turns-unchanged)
- **Who is not affected**: Claude Code, claude.ai and Managed Agents manage history themselves. The Agent SDK is safe if the system prompt stays the same. — [prefix checks](https://platform.claude.com/docs/en/build-with-claude/preserved-thinking/prefix-checks#who-is-affected)
- **`schema_enforcement_failed`**: confirmed. Discard the response, do not run its tool calls, and retry a limited number of times. It is billed. It also applies to strict tool use. Amazon Bedrock returns an error instead. — [Migration](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide#schema-checks), [structured output troubleshooting](https://platform.claude.com/docs/en/build-with-claude/structured-outputs/troubleshooting#schema-enforcement-failed)
- **Research system prompt**: confirmed, same text, not recommended for coding. It goes at the start of the system prompt. It cut cost by 10–33% on document and research tasks. It also "slightly lowered scores" on web research and workflow evals. The article does not mention that loss. — [Prompting 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6#keep-research-focused)

### Inferences
- Inference: for an instruction repository, only two items carry over. Keep hook-injected context append-only and stable, and test the research text before using it in research workers.

### Gaps
- Whether hooks in Claude Code can trigger the prefix check was not checked. The docs say Claude Code users have nothing to change.
