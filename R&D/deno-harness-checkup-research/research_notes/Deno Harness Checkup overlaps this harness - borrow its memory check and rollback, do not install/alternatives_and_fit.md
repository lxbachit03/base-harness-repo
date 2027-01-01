# Deno Harness Checkup (DenoMCP) — alternatives and fit

Reviewed 2026-12-31 against [Base Harness][base] at `3ebf3d9f5d689bece344cd6746991ded3a5be540`. All measurements and line references use that date unless marked historical. A fresh HTTP 200 response for [Deno’s v3 file][deno] matched the study copy by SHA-256, `c4dc8ab61bfdeb092b066b984b1fc3ff9dacac22ec9baa947d7274994debdc25`.

## 1. What changed since the first study?

### Takeaway

Base Harness now covers all four directions proposed in the December 7 study. Three records credit Deno directly. The later change to startup reads also addresses the earlier recommendation about coding and research guides.

### Cited Findings

- At the [pinned revision][base], `git ls-files` counted 4,498 tracked files, including 1,952 Markdown files. Of 130 `SKILL.md` files, 65 belong to [the agent tree][agents] and 65 to [the Claude tree][claude]. Comparing relative names and blob IDs with `git ls-tree -r HEAD` found identical pairs. Neither tree contains a standalone `deno-harness-checkup`.
- On 2026-12-07, [#132][memory] added the memory-location review. Its replay identified two possible project rules. It excluded one deliberately private choice and classified another entry as stale. [#142][decisions], lines 85–89 and 108–117, records the 2026-12-24 decision. The user rejected #144 and left #143 as a draft. [INDEX][index] lists #143 under proposals. The historical memory list gives no authority to promote either rule.
- On 2026-12-07, [#133][findings] added a source line, quote, proposed remedy and counts including zero. [The checker][checker], lines 2225–2281, matches file excerpts within two lines and accepts command quotes as supplied. A passing check establishes neither the meaning of the quote nor the timing of a decision.
- [#134][backup-record] introduced pre-edit host backups on 2026-12-07. [#138][preflight] and [#139][helper-record] added backup verification and a script on 2026-12-10. [#207][intent] selected workflow guides by intent on 2026-12-18.
- I checked [the session selector][checker], lines 2372–2377 and 2441–2442, with `python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model MODEL --host HOST`. I used `claude-opus-5-6 / claude` and `gpt-6.3-astra / agy`, each without intent, with `--intent coding` and with `--intent prd-research`. All six exited 0. Each profile selected neither workflow guide for a general request and only the matching guide for a named task.

### Inferences

- Keep [`harness-check`][check] for structural status. Use [`improve-harness`][improve] for session evidence and approved changes. For a ticket, [`harness-retro`][retro] can compare the ticket with its actual session. A second general review command would overlap these routes.

### Gaps

- The selector runs tested local routing. They did not open either host. This comparison did not inspect personal memory. Validate any current memory claim against a permitted, current source and the user's decision history.

## 2. Which parts of the twelve checks remain distinct?

### Takeaway

Each criterion has a related local practice. Coverage varies by timing and scope. The most useful question for a review is whether the agent consulted the relevant evidence before acting.

### Cited Findings

The first column follows [Deno §3, lines 61–85][deno]. The last column describes differences in the written procedures.

| Criterion | Current Base Harness evidence | Difference in Deno |
| --- | --- | --- |
| A1 Startup text | [Session review][improve], lines 31–39, checks always-loaded text. [#207][intent] filters task guides. | Checks actual host loading and truncation, separating settings from conversation text. |
| A2 Blanket reads | [AGENTS][entry], lines 3–8, and [INDEX][index], lines 7–39, mandate core reads, scope host guides and limit active records to metadata. | Questions unrelated upfront reads and blanket rereads. A route alone cannot establish wasted effort. |
| A3 Reachable instructions | [INDEX][index], lines 98–111, routes by intent. [Writing guidance][writing], lines 12–17, ties references to conditions. | Follows a representative task all the way to delivery during discovery. |
| A4 Duplicate rules | [Writing guidance][writing], lines 78–81, favors one owner. [The mirror check][checker], lines 2002–2026, compares copies. | Looks for conflicting meanings across independently loaded sources. Identical mirrors are intentional here. |
| B1 Vague reminders | [Session review][improve], lines 45–62, requires evidence and favors deterministic checks. | Reopens the source immediately before the consequential action and records the relevant value. |
| B2 Incident-driven rules | [Improvement workflow][improve], lines 77–94 and 115–122, keeps history and locates the earliest preventable cause. | Explicitly screens live rules for incident narratives and repeated reprimands. |
| B3 Checkpoint effort | [#075][shape], lines 18–29 and 68–83, scales the work and proof to the task. | Separates one check per cheap task from checks for each costly iteration. |
| B4 Independent review | [Cross-review][cross], lines 7–9, concerns completed code changes. [Fresh replay][improve], lines 150–179, tests a changed workflow. | Seeks independent scrutiny before spending or taking a hard-to-reverse action. External sharing requires agreement. |
| C1 Scope of corrections | [#009][authority], lines 36–42, and [the improvement record][improve], lines 77–85, distinguish approval and purpose. | Places a user's words beside a reusable method rule. Private wording may need redaction or omission. |
| C2 Memory location | [#132][memory] and [session review][improve], lines 40–43, cover host-only rules and project pointers. | Also compares conflicting copies. Check for an explicit private exception before proposing a move. |
| C3 Recovery after compaction | [INDEX][index], lines 7–10 and 47–49, specifies when to repeat retrieval. [Plans][plans], lines 8–27, preserve progress and recovery. | Reopens current task state and the next action's source material after compaction. |
| C4 Multiple agents | [#074][roles], lines 17–26, separates coordinator and worker roles. | Proposes a single long-term document owner. The author labels the underlying observation unmeasured. |

### Inferences

- A useful comparison would follow a request through [session selection][index], the relevant owner, the action and its proof. Mark a missing observation unverified. Preserve the required startup sequence and keep external review within the approved sharing scope.

### Gaps

- File presence cannot show that a model followed instructions. [Replay scoring][replay] offers a way to compare equivalent tasks. Evidence for required reads, their order and the outcome would be needed before changing retrieval or ownership.

## 3. Would a standalone installation improve host coverage or recovery?

### Takeaway

The file can guide a one-off review. Its most distinctive recovery features concern later edits and undoing a restore. Those features warrant an isolated rehearsal before anyone relies on them for real settings.

### Cited Findings

- [Deno, lines 33–59][deno], allows a supplied file or a project or user installation. It provides discovery examples for [Claude Code][host-claude] and [Codex][host-codex]. The generic row gives no procedure for [OpenCode][host-open] or [Antigravity][host-agy]. The local host guides require checking exposed capabilities.
- [Deno, lines 1–4 and 33–37][deno], gives a Korean description of 225 Unicode characters, 486 UTF-8 bytes after removing the YAML key. The complete file is 26,132 bytes. It supplies no interception hook for reads or searches. The review intent overlaps [INDEX, lines 130–132][index]. [The local skill][check], lines 1–10 and 45–51, disables model invocation and normally records a drift log. Deno requires a read-only first pass. These are different write contracts.
- [Deno, lines 20–37 and 98–118][deno], requires selection before repairs and separate consent for shared or global locations. Installation can update `skills/deno-kit.json` in a starter kit. Repairs can affect instructions, skills, hooks, settings or memory. [#009][authority] requires scoped authority and the local improvement process. A Deno patch log alone omits the local record and replay.
- [The helper][helper], lines 31–35 and 74–123, accepts existing files outside this repository, rejects missing paths and files inside it, verifies the copy, and writes `RESTORE.md`. Its restore instructions copy back and check a hash. [Deno, lines 98–118 and 129–139][deno], also records prior absence, real paths, permissions and post-edit hashes. It checks for later changes, takes a fresh snapshot before restoring and describes recovery after failure.
- [Deno, lines 28–31, 78 and 102–107][deno], calls for redaction and agreement on external review. Byte copies still retain sensitive contents. No hosted review service is required by the file. The URL lacks a version pin. See [publisher and terms evidence](maturity_and_license.md).

### Inferences

- Keep the existing owners and backups. If recovery needs expansion, test two authorized edits followed by an unrelated edit in a disposable home. Require a pause before overwriting, verified restoration, recovery from partial failure and reversal of the restore. Check real paths and access permissions before copying any private settings.
- For Windows, include a junction and a newly created file in that rehearsal. Comparing the live file to the earliest post-edit hash can flag a later approved change. Show the intervening changes before attributing a difference to the user.

### Gaps

- This comparison cannot establish automatic triggering, context tokens charged by each host or reliable restoration across successive rounds. Treat the byte counts as source measurements. Use the separate trial for observed behavior and token evidence.

[base]: ../../../../
[agents]: ../../../../.agents/skills/
[claude]: ../../../../.claude/skills/
[deno]: https://denomcp.com/api/v1/knowhow/deno-harness-checkup/files/SKILL.md
[entry]: ../../../../AGENTS.md
[index]: ../../../../docs-harness/INDEX.md
[plans]: ../../../../docs-harness/plans/README.md
[authority]: ../../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md
[roles]: ../../../../docs-harness/harness-constraints/1120-session-role-and-judgment.md
[shape]: ../../../../docs-harness/harness-constraints/1120-work-shape-proof-completion.md
[check]: ../../../../.agents/skills/harness-check/SKILL.md
[checker]: ../../../../.agents/skills/harness-check/scripts/harness_check.py
[improve]: ../../../../.agents/skills/improve-harness/SKILL.md
[retro]: ../../../../.agents/skills/harness-retro/SKILL.md
[writing]: ../../../../.agents/skills/writing-for-agents/SKILL.md
[cross]: ../../../../.agents/skills/cross-review/SKILL.md
[replay]: ../../../../.agents/skills/improve-harness/references/replay-scoring.md
[helper]: ../../../../.agents/skills/improve-harness/scripts/backup_host_files.py
[host-claude]: ../../../../.agents/skills/utilizing-tools-claude/SKILL.md
[host-codex]: ../../../../.agents/skills/utilizing-tools-codex/SKILL.md
[host-open]: ../../../../.agents/skills/utilizing-tools-opencode/SKILL.md
[host-agy]: ../../../../.agents/skills/utilizing-tools-agy/SKILL.md
[memory]: ../../../../harness-improvements/1207-memory-location-check.md
[findings]: ../../../../harness-improvements/1207-review-finding-format.md
[backup-record]: ../../../../harness-improvements/1207-host-file-backup.md
[preflight]: ../../../../harness-improvements/1210-record-preflight-check.md
[helper-record]: ../../../../harness-improvements/1210-host-file-backup-script.md
[decisions]: ../../../../harness-improvements/1210-move-memory-rules-into-harness.md
[intent]: ../../../../harness-improvements/1218-select-workflow-guides-by-intent.md
