# Superpowers (obra/superpowers) architecture and workflow

Read and measured 2026-12-31. Compared [v7.1.0][release] (`522986d`) with [v7.0.2][old tree] (`22f0b463`) against [BASE][BASE startup] (`5a72397`). Static source review only.

## 1. What changed in the workflow?

### Takeaway

The new release shortens some requests without reducing the skill inventory. The full workflow still expects an approved design, a plan and a reviewed branch.

### Cited Findings

- GitHub tree metadata and `git ls-tree -rl HEAD` show 236 → 239 files. The same 15 `SKILL.md` files grew from 143,103 to 152,442 bytes combined. The 3,192-byte startup skill has the same Git blob ID. [Old tree][old tree] · [New tree][new tree]
- The [old workflow] listed worktrees before plans. The [current workflow][workflow] puts planning first and isolation at execution. The user reviews the [plan][planning] and chooses an executor.
- [Earlier brainstorming] already allowed clear, trivial requests. The [new skill][brainstorming] adds immediate delivery of a standalone single-file tool with obvious defaults. A fix shown in full needs approval, then skips the spec and plan. Other small changes get a short spec. Projects add a builder review. [Release notes][changes]
- [Delegated execution][delegated execution] pairs an implementer with a reviewer per task. [Inline execution][inline execution] skips per-task reviewers. Both check closing requirements and review the branch. Inline permits disclosed self-review when delegation is unavailable. The [review skill][reviews] removes duplicate reviews.

### Inferences

- Measure a complete small edit and a planned feature separately. The source byte count says little about how much each request loads.

### Gaps

- The early instruction to build clear requests overlaps the later approval requirement. Only a live session can show which path the model follows.

## 2. What reaches the host?

### Takeaway

The README lists 16 [installation entries][hosts], counting Codex App and CLI separately. The BASE hosts use different mechanisms to load the same skill library.

### Cited Findings

| Host | Source behavior and installation surface |
| --- | --- |
| Claude Code | The [plugin hook][events] runs synchronously on startup, clear and compaction. It reads the full skill and emits [additional context][session hook]. The [launcher] adds a Unix `sh` fallback. Its Windows batch path silently exits if no suitable Bash is found. |
| Codex | The [source manifest][Codex manifest] exposes skills with empty hooks. The [portal packager][packager] omits the hooks directory, removes the hooks field and adds per-skill metadata from a prior package. The [guide][Codex guide] suggests the user set defaults in `~/.codex/config.toml` and warns that manual worktrees can leave App controls on the original checkout. |
| Antigravity | The [manifest][Antigravity manifest] has no hook declaration. The [README][hosts] relies on skill descriptions for activation. The [guide][Antigravity guide] directs agents to write a task checklist as a host artifact. |
| OpenCode | [Setup][OpenCode setup] uses `plugin` for V1 or `plugins` for V2 (2.0.4+). The Git URL can be pinned. The [adapter][OpenCode adapter] registers bare skill names and inserts the bootstrap plus tool mapping into user context. V1 transforms messages. V2 hooks context, compaction and generation. Both skip known child sessions and inject if lookup fails. |

- The [bootstrap] asks for skill invocation before file inspection, exempts dispatched workers and prioritizes user instructions including `AGENTS.md`. These entry points contain no Read/Grep interception, automatic project instruction rewrite or MCP configuration.

### Inferences

- Check [BASE startup] order in fresh sessions and after compaction. A prompt can change which action an agent takes first, even with no tool interception.

### Gaps

- Package versions served by marketplaces, host-managed caches, activation rates and actual token usage require separate observation.

## 3. What can change in a checkout?

### Takeaway

The agent decides when to follow the instructions. Once invoked, the Bash helpers also write working files directly.

### Cited Findings

- [Brainstorming][brainstorming] stages and commits the design by path under `docs/superpowers/specs/`. [Planning][planning] saves under `docs/superpowers/plans/`. Both locations can be overridden. Only later do the [branch guard] and [inline executor][inline execution] direct branching from `main` or `master` unless the user requested work there.
- The [worktree skill][worktrees] checks consent and existing isolation. Its Git fallback can add and commit an ignore rule. Setup can install dependencies even in place. [TDD] calls for failing tests first and discarding premature implementation.
- The [workspace helper][workspace] creates `.superpowers/sdd/<plan>/`, an ownership marker and an ignore file in the parent if missing. The [brief] parser needs English `Task` headings with IDs containing a digit and carries global constraints forward. [Task completion][completion] logs command output and records success only on exit zero. The [review file] contains commit messages, statistics and diffs.
- [Finishing][finish] offers merge, PR or keep on a named branch. Discard needs an explicit request and confirmation. Cleanup checks uncommitted files and remaining plan or mockup directories. Silence keeps the worktree.

### Inferences

- The branch guard starts too late to cover the design commit. Retain [BASE permissions] for staging, commits and installs, and require permission for [unit tests] before applying the workflow.

### Gaps

- The controls on Git operations are instructions. This review did not test whether a host enforces them.

## 4. What do optional features add?

### Takeaway

The root [package] declares no runtime dependencies. Optional features rely on local tools, host services and separate storage.

### Cited Findings

- The [visual companion][companion] uses a [Bash launcher][start] and a [Node server][server]. It defaults to loopback and temporary storage. The recommended `--project-dir` persists mockups, connection details and `.last-token` under `.superpowers/brainstorm/`. The default page requests a versioned logo from Prime Radiant.
- [Finishing][finish] describes brainstorm sessions as self-ignoring. The [companion guide][companion] asks the user to add an ignore rule. The launcher and server do not create it. On BASE, `git check-ignore -q --no-index` returned 1 separately for `.superpowers/brainstorm/.last-token` and `.superpowers/brainstorm/example/state/server-info`. Both paths are visible under [BASE ignore rules].
- [Diagnosis][diagnosis] reads local transcripts, uses seven analysts and writes under `~/.superpowers/diagnosing-superpowers/<session-id>/`. [Issue searches][issues] can send generic terms to GitHub before draft approval. Export is on request. Archiving and posting require separate approvals.
- [Skill authoring][skill authoring] targets personal skill directories. The [renderer] uses Node and Graphviz to write SVG and optional DOT files. The [polluter] helper runs `npm test` per match and ignores command failures. [Pi] allows optional subagent and task-list extensions. [Quorum] is an external maintainer evaluation suite.

### Inferences

- Prefer temporary loopback sessions with `SUPERPOWERS_DISABLE_TELEMETRY=1`. Check exclusions before persisting keys. Use synthetic transcripts in trials and inspect exports manually. Verify the npm test command independently before relying on the polluter result.

### Gaps

- No companion traffic, transcript exposure, host writes or test outcomes were observed in this source review.

[release]: https://github.com/obra/superpowers/releases/tag/v7.1.0
[old tree]: https://api.github.com/repos/obra/superpowers/git/trees/22f0b463e7a5e579904dd6211a520321035526f7?recursive=1
[new tree]: https://api.github.com/repos/obra/superpowers/git/trees/522986dabe61efd8bee711a6ffe30df679cf6195?recursive=1
[old workflow]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/README.md#the-basic-workflow
[Earlier brainstorming]: https://github.com/obra/superpowers/blob/22f0b463e7a5e579904dd6211a520321035526f7/skills/brainstorming/SKILL.md#L17-L28
[changes]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/RELEASE-NOTES.md#L3-L135
[workflow]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md#L308-L324
[hosts]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md#L52-L307
[package]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/package.json
[bootstrap]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/SKILL.md
[brainstorming]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/SKILL.md
[planning]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-plans/SKILL.md
[delegated execution]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/SKILL.md
[inline execution]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/SKILL.md
[reviews]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/requesting-code-review/SKILL.md
[branch guard]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/references/branch-guard.md
[worktrees]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-git-worktrees/SKILL.md
[finish]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/finishing-a-development-branch/SKILL.md
[TDD]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development/SKILL.md#L16-L46
[events]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/hooks.json
[session hook]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/session-start
[launcher]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/hooks/run-hook.cmd
[Codex manifest]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.codex-plugin/plugin.json
[packager]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/scripts/package-codex-plugin.sh
[Codex guide]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/references/codex-tools.md
[Antigravity manifest]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.antigravity-plugin/plugin.json
[Antigravity guide]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/using-superpowers/references/antigravity-tools.md
[OpenCode setup]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.opencode/INSTALL.md
[OpenCode adapter]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.opencode/plugins/superpowers.js
[workspace]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/sdd-workspace
[brief]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/task-brief
[completion]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/executing-plans/scripts/task-done
[review file]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/subagent-driven-development/scripts/review-package
[companion]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/visual-companion.md#L33-L58
[start]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/start-server.sh
[server]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/brainstorming/scripts/server.cjs
[diagnosis]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/SKILL.md
[issues]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/diagnosing-superpowers/references/github-issues.md
[renderer]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/render-graphs.js
[polluter]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging/find-polluter.sh
[skill authoring]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/skills/writing-skills/SKILL.md
[Pi]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/.pi/extensions/superpowers.ts
[Quorum]: https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/README.md#L376-L389
[BASE ignore rules]: ../../../../.gitignore
[BASE permissions]: ../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md
[unit tests]: ../../../../docs-harness/project-constraints/1115-unit-test-authority.md
[BASE startup]: ../../../../AGENTS.md
