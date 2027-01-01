# pstack 0.15.51 (cursor/plugins, folder pstack): what it ships and how it works

Read on 2026-12-26 at commit `3f7f415a493a0d5d42c8a178469f0146e8e7f6a1` (committed 2026-12-24), from source only: nothing was installed or run. Every figure below was read or counted on 2026-12-26 at that commit, at the linked file. Counts marked "script" come from a frontmatter-parsing script over the clone. "Build" means the generated Claude Code tree, [harness/pstack/claude-code](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code). "Source" means the Cursor tree, [pstack](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack). Statements about results (quality, trust, adoption) are the author's own and carry no published measurement in the repository.

## 1. What does pstack ship?

### Takeaway
pstack is a set of Markdown workflows, not an application: 60 skills (36 workflow skills and 24 principles), 2 subagents and 22 playbooks. `poteto-mode` is the router. It picks a playbook, copies its steps into a todo list and calls the other skills. Only two parts hold substantial code: `statechart` (a TLA+/Lean checker and chart compiler) and `watch-pr` (a GitHub PR watcher). There are no hooks, no MCP server and no commands folder in the build.

### Cited Findings
- **Version and license**: 0.15.51, MIT, author Lauren Tan. — [plugin.json](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/plugin.json), [LICENSE](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/LICENSE)
- **Counts (script)**: 60 skills = 24 `principle-*` + 36 others; 22 playbook files; 2 agents. The build holds the same 60, 22 and 2. The build has 629 files and about 6.2 MB; 498 files belong to `statechart`, mostly its test corpus. — [skills](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills), [playbooks](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks)
- **Router**: `poteto-mode` restates the goal, matches a playbook, copies its steps to the todo list, and sends work with no matching playbook to `figure-it-out`. It must name each principle that shaped a decision, and cite only principles whose file it read. — [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/poteto-mode/SKILL.md)
- **Autonomy rule**: "Just do it. Use any MCP tool", with team chat, ticket updates and starting evals allowed without asking. It always pauses for force-push to shared branches, deploys, data deletion and customer messages. — [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/poteto-mode/SKILL.md)
- **Models**: code, prose and judgment default to Opus 5.5 xhigh; trivial edits and swarm workers to Opus 5.5 high; panels to Fable 5.2, Opus 5.5 and Gemini 4 Neon. No role runs above xhigh. — [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/poteto-mode/SKILL.md)
- **Worker brief**: `worker.md` is the first thing every spawned agent must read. It says never to call a tool that asks a person a question, and to open every PR ready, never as a draft. — [worker.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/worker.md)

**The 22 playbooks** ([folder](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks)):

| Playbook | What it does | Ends in a commit, PR or merge? |
|---|---|---|
| [investigation](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) | Read-only cited answer or recommendation | No |
| [bug-fix](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md) | Reproduce, binary-search the cause, fix, re-run the repro | Failing test commit, fix commit, PR |
| [perf-issue](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/perf-issue.md) | Baseline trace, cheapest fix first, compare | PR |
| [hillclimb](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md) | One metric, frozen harness, keep or revert per attempt | One commit per win, PR |
| [runtime-forensics](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/runtime-forensics.md) | Diagnose a live process from profiles and heap snapshots | No |
| [trace-forensics](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/trace-forensics.md) | Diagnose an existing trace file, via sqlite | No |
| [feature](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/feature.md) | Trace, `architect`, throughput checkpoint, delegate, verify | Commits, PR |
| [refactoring](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md) | Pin behavior with a test or snapshot, then reshape | Commits, PR |
| [prototype](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/prototype.md) | Throwaway variants to settle one decision | No |
| [visual-parity](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/visual-parity.md) | Image diff to zero against a frozen baseline | PR |
| [authoring-a-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/authoring-a-skill.md) | Write a skill with Cursor's `create-skill`, validate | PR |
| [eval](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/eval.md) | Blinded, preregistered test of a skill or prompt change | No |
| [babysit](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md) | Threads then CI until merge-ready; reports conflicts | Commits, pushes, thread replies |
| [shipping](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/shipping.md) | Independent verdict per PR, then land bottom-up | Merges, `--force-with-lease` |
| [autonomous-run](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) | Loop to a checkable exit condition | A commit per advance |
| [autopilot-full](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) | One owner per PR, swarm verdict, hourly audit | PRs and merges |
| [autopilot-stack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-stack.md) | The same, stopping before the merge | PRs |
| [session-pickup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/session-pickup.md) | Resume from a transcript or branch | Depends on the next playbook |
| [pause-safely](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) | Stop at a safe point with a resume note | `wip:` commit |
| [multi-phase-plan](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/multi-phase-plan.md) | Plan file only, one PR per section | No |
| [worktree-cleanup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md) | Audit and delete worktrees and simulators | `git worktree remove --force`, `rm -rf` |
| [opening-a-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) | Worktree, small commits, ready PR under 40 lines | Commits, push, PR |

**The 24 principles** (group and rule from the [README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md), files under [skills](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills)):
- Core (10): laziness-protocol (smallest change), foundational-thinking (data structures first), redesign-from-first-principles, attack-the-premise (test the shared premise after two failed fixes), subtract-before-you-add, minimize-reader-load, outcome-oriented-execution, experience-first, exhaust-the-design-space (2-3 prototypes), build-the-lever (script the work or its proof).
- Architecture (6): model-the-domain, boundary-discipline, type-system-discipline, make-operations-idempotent, migrate-callers-then-delete-legacy-apis, separate-before-serializing-shared-state.
- Verification (5): prove-it-works, fix-root-causes, sequence-verifiable-units, test-behavior-not-implementation, explain-the-number.
- Delegation (2): guard-the-context-window, never-block-on-the-human.
- Meta (1): encode-lessons-in-structure.

**Subagents**:
- [poteto-agent](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/agents/poteto-agent.md): the delegate for playbook steps. It reads `poteto-mode` in full before work. Its `model:` field holds the Cursor slug `claude-opus-5-5-xhigh-fast`.
- [comment-sicko](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/agents/comment-sicko.md): a comment reviewer. It reports only and keeps five narrow exceptions. The README calls it read-only, but its frontmatter sets no tool limit.

**Every other skill in one line**:

| Skill | One line |
|---|---|
| [poteto-help](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help/SKILL.md) | Answers "which skill fits" and hands back one prompt. |
| [setup-pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/setup-pstack/SKILL.md) | Detects models, asks a budget, writes a per-role model rule loaded in every session. |
| [figure-it-out](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/figure-it-out/SKILL.md) | Designs an auditable workflow when no playbook fits. |
| [how](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) | One read-only subagent explains how a subsystem works. |
| [why](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/why/SKILL.md) | Answers from commits and PR discussions, with citations and marked inferences. |
| [teach](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/teach/SKILL.md) | Runs `how` and `why`, then explains with diagrams that grow one part at a time. |
| [recall](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md) | Rebuilds recent work from local transcripts, git and connected services. |
| [ketchup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) | Read-only catch-up since your last message, plus the calls waiting on you. |
| [ketchup-video](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup-video/SKILL.md) | The same as a silent subtitled video. |
| [bro](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/bro/SKILL.md) | Restates the last message in plain words. |
| [in-your-own-words](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/in-your-own-words/SKILL.md) | Restates your goal and problem. |
| [sharpen](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/sharpen/SKILL.md) | Rewrites a prompt to be deeper, not bigger. |
| [reframe](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reframe/SKILL.md) | Teaches the expert terms for what you build, with checked links. |
| [architect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/architect/SKILL.md) | Sketches two shapes (types, signatures, modules) and picks one before code. |
| [arena](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/arena/SKILL.md) | N attempts at one brief, a cross-vendor judge, then a base plus grafts. |
| [swarm](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/swarm/SKILL.md) | N workers over slices or races, one `PASS`/`ISSUES`/`BLOCKED` report. |
| [no-comments](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md) | Runs comment-sicko, deletes comments, fixes flagged code. |
| [reflect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md) | Proposes skill edits from this session and waits for approval. |
| [automate-me](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md) | Mines transcripts and drafts a personal `-mode` skill, then opens a PR. |
| [make-bot-ui](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md) | Local page whose buttons wake a Grok Bot by webhook, shared over Tailscale. |
| [technical-writing](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/technical-writing/SKILL.md) | Diátaxis, Google style, STE and Global English rules for documents. |
| [unslop](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/unslop/SKILL.md) | Removes AI writing patterns by numbered rule. |
| [typescript-best-practices](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/typescript-best-practices/SKILL.md) | TypeScript type rules; carries a `paths` field. |

The other 12 skills are the verification family in section 2 (the 13th member, prove-it-works, is a principle).

- **Also in the source only**: `benny`, a dormant pair of Cursor Automations that triage Slack issue reports and prepare draft fixes. — [benny](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/automations/benny/README.md)

### Inferences
- Inference: the value lies in the written procedures. Most of them need only a capable agent, git and subagents, so single ideas can be borrowed without the plugin.
- Inference: a non-trivial `poteto-mode` task costs many subagent runs, because `feature` always delegates code and a design with several valid shapes adds an `arena` panel.

### Gaps
- No benchmark or eval result for pstack was found in the folder. Quality claims stay self-reported.

## 2. How does the verification family work?

### Takeaway
The family shares four rules. Drive the real artifact. Show that each check can fail. Do not weaken a property to make it pass. Say what is unproven. Two generator and maintainer pairs write project-local skills: one drives the app, the other runs a formal checker. `statechart` is the only member that ships its own checker code.

### Cited Findings
- **[create-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md)**: reads the repository for five facts (surface, run, drive, observe, isolate). It writes `verify-<app>/SKILL.md` with Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections. It adds a feature map of about 3-5 features, each with four fixed H2s. It then runs launch, doctor, one feature, evidence and cleanup once, and confirms the evidence survived. An unrun skill is "a draft, not a deliverable".
- **[Feature-map example](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/references/feature-map-example/README.md)**: a worked index and feature files, with disposable data directories, and a rule to never drive an instance the run did not start.
- **[maintain-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md)**: index check, one read-only reader per feature in parallel, reconcile, one live pass that drives every feature, triage. The result is `clean`, `changed` (one PR) or `blocked`. It never edits product code. A feature counts as `verified-unreachable` only with the named prerequisite and the attempted route.
- **[create-formal-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md)**: picks the strongest promise in the code that tests rarely reach, then picks the tool by the question. Event order goes to a model checker (TLA+ by default). All inputs go to a code-level verifier, or generated inputs on the real code when none exists. Any size goes to a proof. Each property must fail on a broken variant. The generated skill records covered files and a sync commit, and is tested on a scratch change to the real code. It copies no `statechart` commands, because they change between releases.
- **[maintain-formal-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-formal-verification-skill/SKILL.md)**: runs the check unchanged first, reads every change to covered code since the sync commit, and sorts each into four classes (no effect, description stale, promise changed on purpose, promise maybe broken). It updates from the code before rerunning, breaks the new code to prove the check still fails, and reports `in sync`, `updated`, `bug` or `blocked`. A property may change only with cited evidence.
- **[statechart](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md), TLA+ mode**: runs TLC with one worker, drops each broken rule and reruns until none breaks, then writes `chart.mmd`, `report.md` with the shortest path per bug, and `tlc.out`. An optional view module gives plain labels. Above 500 states it draws only bug paths. Reruns after the first break stop at 100,000 distinct states, and `report.md` then lists rules not checked. Each bug path must be replayed on the real code.
- **statechart, Lean mode**: accepts only Lean `v4.34.1`. It writes `lemmas.mmd`, `proof.mmd`, `report.md` and `facts.json`. Exit 0 means a closed proof using at most three standard axioms; exit 1 means `sorry`, a failing step, native code or a custom axiom; exit 2 means bad input. A view cannot hide an unproven node. The skill says it does not replace a standalone build. — [statechart](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md)
- **statechart tools**: Node 22.18-22.x or 23.6+, Bun 1.1.5+ or Deno 2+. The first TLA+ run installs TLC 1.7.4 (SHA-256 pinned) and Temurin Java 25 through `mise`. Setting `TLA2TOOLS` and `JAVA` (Java 11+) skips `mise`. — [run.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/run.ts)
- **statechart on Windows**: documented through `node ... statechart.ts` directly. The pinned Lean download covers only macOS and Linux, so Windows needs Lean 4.34.1 on `PATH` or in `LEAN_SYSROOT`. — [statechart](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/SKILL.md), [toolchain.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/lean/toolchain.ts)
- **statechart images**: SVG output needs the npm package `pele@1.9.0`; Mermaid text needs nothing. — [render.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/references/render.md)
- **statechart tests**: the live Lean tests skip when `LEAN_SYSROOT` is unset, and the CI workflow does not set it. — [lean-live.test.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/statechart/scripts/test/lean-live.test.ts), [workflow](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/.github/workflows/validate-plugins.yml)
- **[blast-radius](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/blast-radius/SKILL.md)**: finds the one fact that makes a change safe, and pushes its proof down a five-step scale: said so, cited line, bad case ruled out, ran the real code, reproduced in the app. Output lists risks and cleared items apart, and says "unproven" when the fact is not proven.
- **[interrogate](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md)**: one adversary per panel model, each in its own worktree, using parts of `arena`. A finding needs a command, its output and the expected output. The parent reruns each command and drops the rest. It applies no fixes.
- **[prove-it-works](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-prove-it-works/SKILL.md)**: check the real thing, not file times, self-reports or "it compiles". When a check fails, suspect the observation method first. Script the check when possible.
- **[benchmark-checklist](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/benchmark-checklist/SKILL.md)**: seven questions (limiter, tuning, limits, errors, repeatability, relevance, did it happen). It wants at least 5 alternating runs per side, median and range. The verdict is inconclusive when the limiter is unknown or a side ran untuned.
- **[show-me-your-work](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/show-me-your-work/SKILL.md)**: append-only TSV with `ts, phase, decision, why, evidence, result`, written by [log.sh](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/show-me-your-work/scripts/log.sh). At the end the agent audits the log against its transcript, and a model from another vendor reviews it. Local by default, committed when a reviewer needs it.
- **[tdd](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md)**: failing test first, only when the user asks or a cheap local target is obvious. It prefers no test to a bad test.
- **[correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md)**: groups mistakes seen at least twice, then fixes each at the highest level that works: architecture, types or lint, tests, docs last. Each new check must fail on a real past mistake. It commits once per class and keeps a rule table in the agent instruction file.
- **[no-prose](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md)**: classifies each claim in agent-facing files, replaces enforceable ones with code or checks, then runs a blinded ablation (3 conditions, 3 replicates) and deletes text that misses a preregistered bar. It keeps security and operational rules until real enforcement exists.
- **Control skills are external**: many playbooks verify through `control-ui` or `control-cli`, which ship in `cursor-team-kit`, not in pstack. — [README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md)

### Inferences
- Inference: the strongest reusable ideas are the sync commit with covered files, the "show it failing" rule, the four-class change triage, the proof scale in `blast-radius`, and the rerun gate in `interrogate`. None needs pstack installed.
- Inference: on Claude Code without a Gemini seat, `interrogate`, `arena` and the `show-me-your-work` review lose the cross-vendor check. The adapter runs a Gemini slot on the session model.

### Gaps
- Real run time, token use and Windows behavior are unknown until the trial.
- The repository gives no measured defect-finding rate for any of these skills.

## 3. How does the Claude Code build differ, which hosts are covered, and what loads each session?

### Takeaway
The build is the Cursor source plus one adapter line in 23 skills and rewritten links. Skill text still uses Cursor names, and the agent translates them at run time from one adapter file. Only one skill, `setup-pstack`, can fire without being typed. Session metadata is small: 836 bytes for one skill and two agents. Claude Code is the only documented host besides Cursor.

### Cited Findings
- **Generation**: a script copies skills, agents, the guide, the adapter, the README, the license and the manifest, then adds one line to each skill that uses Cursor names: read the adapter once per session. It drops `automations/` (benny), `assets/`, `.cursor-plugin/` and `.gitignore`, and points links to them at GitHub `main`. CI fails when the copy is stale. — [generator](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/scripts/generate-pstack-harness-trees.mjs), [harness README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/README.md), [workflow](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/.github/workflows/validate-plugins.yml)
- **Invocation is identical in both trees (script)**: 59 of 60 skills set `disable-model-invocation: true`. Only `setup-pstack` does not. — [setup-pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/setup-pstack/SKILL.md)
- **Session load (script, UTF-8 bytes of `name` + `description`)**: 1 model-invocable skill, 287 bytes; 2 agents, 549 bytes; total **836 bytes for 3 entries**. With the `pstack:` prefix it is 857 bytes. The 59 hidden skills hold 12,891 bytes that stay out. — [skills](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills), [agents](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/agents)
- **Host rule**: Claude Code docs say a skill with `disable-model-invocation: true` has "Description not in context" and loads fully when the user invokes it. Read 2026-12-26. — [Claude Code skills docs](https://code.claude.com/docs/en/skills)
- **Extra load after setup**: `setup-pstack` writes `~/.claude/rules/pstack-models.md`, which enters every new session in every project. The default shape mapped by the adapter is about 644 bytes (computed from the template). — [adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/docs/harness/claude-code.md)
- **Load when used**: `poteto-mode` is 11,538 bytes and the adapter 6,088 bytes, before any playbook. — [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/poteto-mode/SKILL.md), [adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/docs/harness/claude-code.md)
- **What the [adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/docs/harness/claude-code.md) maps**:
  - Tools: `Task` to `Agent`, `AskQuestion` to `AskUserQuestion`, todo list to `TodoWrite`. Running another skill becomes reading its `SKILL.md`, because "the `Skill` tool refuses most pstack skills".
  - Subagent fields: `generalPurpose` to `general-purpose`; `readonly: true` to `Explore`; `environment: "cloud"` to `isolation: "worktree"`; `resume` to a new agent with the earlier result.
  - Models: Cursor slugs to `opus`, `sonnet`, `haiku` or `fable` plus `effort`. Non-Claude models run on the session model, and the agent says so.
  - Paths: `.cursor/skills` to `.claude/skills`; always-applied rules to `CLAUDE.md`, or `AGENTS.md` when no `CLAUDE.md` exists; transcripts to `~/.claude/projects/<slug>/`.
  - Cursor-only steps: write one line, `Skipped in Claude Code: ...`, and continue.
- **Install**: `/plugin marketplace add cursor/plugins`, then `/plugin install pstack@cursor-plugins`. Commands take the `pstack:` prefix. Auto-update is off by default for third-party marketplaces, per the README. — [README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md)
- **Companion plugin missing on Claude Code**: the repository's Claude marketplace lists only `origin-apps` and `pstack`. `cursor-team-kit` (`/deslop`, `control-ui`, `control-cli`) is not there. — [Claude marketplace](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/.claude-plugin/marketplace.json)
- **Hosts**: Cursor (native) and Claude Code (generated build) are documented. **Codex, OpenCode and Antigravity are not documented**: a text search of `pstack/` Markdown, JSON and script files found no mention. `poteto-help` says other tools can read the skills because of the Agent Skills format, but the parts that use Cursor subagents, Custom Modes and `/loop` may not work. — [poteto-help](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-help/SKILL.md)
- **Unadapted code**: the adapter maps text only. `worktree-audit.sh` still looks for chats in `~/.cursor/projects/`. When that folder is missing, its last-chat field stays empty, so it can label a merged, clean worktree `safe` without the recent-chat check. — [worktree-audit.sh](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/poteto-mode/scripts/worktree-audit.sh)
- **Agent fallback path**: `poteto-agent` with no path given searches `~/.cursor/plugins/`. The adapter's path table maps that to `~/.claude/plugins/`, but the agent file has no adapter line. — [poteto-agent](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/agents/poteto-agent.md)

### Inferences
- Inference: an ordinary Claude Code session is barely affected by installation. The effect starts when someone types a pstack command or runs setup.
- Inference: `setup-pstack` can start from ordinary words such as "configure pstack models" or "changing pstack's model choices", and it writes a user-wide rule. It is the one automatic entry point to watch.
- Inference: "worktree-audit `safe`" is unreliable on Claude Code. The playbook asks the user for the pinned-chat list, which partly covers this.

### Gaps
- Whether the Cursor slug in `poteto-agent`'s `model:` field fails or is ignored when the agent forgets to override it. A trial can show it.
- Whether agents read the adapter reliably once per session.
- Exact context cost, including the host's own wrapper text around each entry.

## 4. What does it write, what does it need, and which parts are Cursor-only?

### Takeaway
The write surface is wide once a skill runs: commits, pushes, ready PRs, thread replies, merges, deleted comments, new project skills, edits to agent instruction files and one user-wide rule. Most of it goes through `gh`. The PR playbooks need a GitHub (or Cursor Origin) login and `make-bot-ui` needs Grok Bot and Tailscale; the other skills need no extra account. The cloud, Bugbot and Automations parts are Cursor-only.

### Cited Findings

| Surface | Who writes it |
|---|---|
| User-wide rule | [setup-pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/skills/setup-pstack/SKILL.md): `~/.claude/rules/pstack-models.md`, whole file overwritten; never in `CLAUDE.md` or `AGENTS.md` |
| `CLAUDE.md` / `AGENTS.md` | [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) keeps a rule table there; [no-prose](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) shrinks them and deletes rules, docs and skills |
| Project skills | [create-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-verification-skill/SKILL.md), [create-formal-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/create-formal-verification-skill/SKILL.md), [automate-me](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md), and [reflect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md) after approval; under `.claude/skills/` by the adapter's mapping |
| Commits | Most code playbooks, [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md), [pause-safely](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) (`wip:`) |
| Pushes and PRs | [opening-a-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) at the end of most code playbooks; [maintain-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md); [automate-me](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md) |
| PR thread replies, CI fixes | [babysit](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/babysit.md): never merges, rebases or force-pushes |
| Merges, own-branch force-push | [shipping](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/shipping.md), [autopilot-full](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) |
| Comment removal | [no-comments](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md): deletes comments and some lint suppressions, and edits code. When a comment's status is unclear, it is not restored |
| Tests | [bug-fix](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md), [refactoring](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md), [tdd](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md), [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md), [no-prose](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) |
| Deletion outside the repo | [worktree-cleanup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/worktree-cleanup.md): worktrees, simulators, caches, with a pause for uncommitted edits |
| Dependency install | [bootstrap.ts](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/scripts/bootstrap.ts) runs `bun install` inside the plugin folder; `statechart` runs `mise install` |
| Reads private history | [recall](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md), [automate-me](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/automate-me/SKILL.md), [reflect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md), limited to the active workspace |

| Need | Skills |
|---|---|
| Nothing beyond the agent | bro, in-your-own-words, sharpen, unslop, technical-writing, typescript-best-practices, ketchup, how, architect, tdd, blast-radius, principles |
| Web access | reframe (opens every link) |
| `gh` login or Cursor's `origin` CLI | [opening-a-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md), babysit, shipping, autopilots; useful for `why` and `recall` |
| `bun`, `gh`, network | [watch-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/scripts/watch-pr/watch-pr), GitHub only |
| Bash, `jq`, `rg`, `du` | [worktree-audit.sh](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/scripts/worktree-audit.sh); `log.sh` needs a POSIX shell |
| Node, plus `mise` or Java and TLC, or Lean 4.34.1 | statechart |
| A video renderer (none named) | [ketchup-video](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup-video/SKILL.md) |
| Several model families | arena, interrogate, eval, show-me-your-work review |
| Issue tracker, chat, error-tracker connectors (optional) | [recall](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/recall/SKILL.md). It names no product; Linear and Slack are examples of what fits |
| Grok Bot, Cursor webhook key, Tailscale login | [make-bot-ui](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md) |
| Slack, a tracker, Cursor Automations | [benny](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/automations/benny/FOR_AGENTS.md), source tree only |

- **Cursor-only**: Automations, Bugbot, cloud agents, the built-in PR tool, routine wakes. The adapter skips them or maps cloud workers to local worktrees. — [adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/docs/harness/claude-code.md)
- **Also Cursor features**: Custom Modes, `/create-skill` and `/deslop`. The adapter has no row for these. `/loop` is described as a Cursor built-in; Claude Code has its own `/loop`. — [README](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/README.md), [adapter](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/harness/pstack/claude-code/docs/harness/claude-code.md)
- **make-bot-ui risk**: it binds the page to `0.0.0.0`, serves HTTP, and may run `curl ... | sudo sh` to install Tailscale. — [make-bot-ui](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/make-bot-ui/SKILL.md)
- **Telemetry**: no telemetry code was found by a text search of the folder. That is not a proof of absence.

### Inferences
- Inference: on a repository without a remote, the PR endings cannot complete, so a trial needs a disposable GitHub repository or a stop rule.
- Inference: on Claude Code, `make-bot-ui` cannot finish. The routine creation and secret request are skipped, so no real URL or key exists.

### Gaps
- `ketchup-video` names no renderer, so its dependency is open.
- This reading did not inspect the statechart compiler line by line for correctness.

## 5. What clashes with a strict-authority repository, and what should a trial cover?

### Takeaway
pstack assumes a trusted agent that acts first and reports later. A repository that requires consent for commits, tests and instruction-file edits conflicts with its main router. The read-only and proof-focused skills conflict little. A trial should run in a disposable repository.

### Cited Findings

| Repository rule | pstack behaviour that clashes |
|---|---|
| Commit or push only when the user asks | [opening-a-pr](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/opening-a-pr.md) runs at the end of most code playbooks, with commit, push and a ready PR. [feature](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/feature.md) says "Commit liberally". [autonomous-run](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) and [hillclimb](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/hillclimb.md) commit each gain. [pause-safely](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/pause-safely.md) makes a `wip:` commit. [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) makes one commit per class. [maintain-verification-skill](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/maintain-verification-skill/SKILL.md) opens a PR when it finds changes. |
| No merge without authority | [autopilot-full](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) lets owner agents merge after a swarm verdict. It does start from the operator's grant. |
| No unit tests without explicit authority | [bug-fix](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/bug-fix.md) commits a failing repro before the fix. [refactoring](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/refactoring.md) writes a characterization test, snapshot or harness first. [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) and [no-prose](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) turn rules into tests. [tdd](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/tdd/SKILL.md) also applies without a request when a cheap target is obvious. |
| No edits to `AGENTS.md`, `CLAUDE.md`, settings or hooks without authority | [correct](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/correct/SKILL.md) keeps its table in the agent instruction file. [no-prose](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-prose/SKILL.md) defaults to the whole repository, shrinks those files and deletes rules. [setup-pstack](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/setup-pstack/SKILL.md) writes a user-wide rule, after confirming the roles with the user. |
| Ask the user when scope is ambiguous | [never-block-on-the-human](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/principle-never-block-on-the-human/SKILL.md) says do not ask "should I do X?" on reversible work. [how](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/how/SKILL.md) states an interpretation and goes on. [worker.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/worker.md) forbids question tools. [autonomous-run](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autonomous-run.md) widens scope to related bugs and tooling. |
| External messages need authority | [poteto-mode](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/SKILL.md) lets team chat and ticket updates go out without asking. |
| Keep unrelated code and comments | [no-comments](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/no-comments/SKILL.md) runs before review and deletes comments when their status is unclear. |
| A delegated worker does not spawn agents | [worker.md](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/worker.md) and [autopilot-full](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/autopilot-full.md) expect nested agents. |

- **Low-conflict skills**: [interrogate](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/interrogate/SKILL.md) applies no fixes, [reflect](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/reflect/SKILL.md) waits for approval and never pushes, [ketchup](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/ketchup/SKILL.md) is read-only, and [investigation](https://github.com/cursor/plugins/blob/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack/skills/poteto-mode/playbooks/investigation.md) makes no change. The two formal-verification skills leave product code alone unless asked, but they do write skill files. — linked files

What happened to each feature in the trial is in [trial.md](trial.md).

### Inferences
- Inference: a repository with its own authority rules should not adopt `poteto-mode` as it stands. Single skills, or their ideas, are a better fit.
- Inference: whether repository rules win over a typed pstack command is a behaviour question. The trial should place such rules in the test repository and check that no commit, test or instruction edit happens.
- Risk and proposal: installing also adds the marketplace and one automatic skill to the user's configuration. Use a container or a disposable home, and leave auto-update off.

### Gaps
- No text in pstack states how it ranks against a host repository's own rules. `worker.md` lets only the kickoff override its rules.
