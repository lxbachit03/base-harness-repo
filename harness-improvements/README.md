# Harness Improvements

This is the IMPROVE_HARNESS routing category for a requested guidance, skill,
tool, runbook, or validation change after observed reusable friction.
[0822-user-authority-operation-gate.md](../docs-harness/harness-constraints/0822-user-authority-operation-gate.md)
owns task authority. The improve-harness skill owns the experiment steps and
fresh-rerun protocol.

Every new authorized improvement has one MMDD-description.md record directly
in this folder, including bounded changes. Follow the create/resume, naming,
collision and completion rules in .agents/skills/improve-harness/SKILL.md.
Use docs-harness/templates/harness-improvement.md and list the canonical record
under [Records](#records) in ID order; INDEX routes this list rather than each
record. Continue the same improvement in its existing file; completed records
remain here with their final status and evidence.

Legacy experiments under plans/ retain their existing paths and lifecycle and
are listed in [plans/completed/README.md](../docs-harness/plans/completed/README.md); they
are not migrated or duplicated automatically. A consistency review
accepted by the User may authorize updates to the policy owner and consumers
together. Read-only requests do not create records, and speculative cleanup is
not automatic post-task work.

For changes to modeled behavior or verification inputs, follow the
[improvement workflow](../.agents/skills/improve-harness/SKILL.md) to compare
registry evidence and include affected checks in the same record.

Native checks establish structural correctness. A fresh bounded scenario can
establish instruction routing or permission behavior; it does not measure
production productivity. Record keep/revise/remove only with the relevant
replay evidence, or pending fresh rerun with a concrete next case and owner.
Preserve old experiment evidence when its policy is superseded.

For references to the three records published at `b801fa7`, use the
[revision and ID map](../R&D/lauren-software-factory-research/base-history-reconciliation.md). Local YGZ citations keep their original IDs.

## Records

Coordination-skill references in earlier records are historical, including
records with a pending experiment status. Their deleted paths remain available
at revision `6b1bd92`; they are not current skill entry points.

- [One record per improvement](0906-per-improvement-records.md) — `#015_IMPROVE_HARNESS_0906`, `PRIORITY: [MEDIUM]`
- [Bale orchestration through independent Herdr agents](0907-bale-herdr-orchestration.md) — `#016_IMPROVE_HARNESS_0907`, `PRIORITY: [MEDIUM]` — historical skill-creation record
- [Agent self-validation and validator retirement](0912-agent-self-validation.md) — `#017_IMPROVE_HARNESS_0912`, `PRIORITY: [MEDIUM]`
- [User-selected Herdr worker model catalog](0912-herdr-agent-catalog.md) — `#018_IMPROVE_HARNESS_0912`, `PRIORITY: [MEDIUM]`
- [Receipt-first Herdr observation with bounded transcript fallback](0912-herdr-bounded-observation.md) — `#019_IMPROVE_HARNESS_0912`, `PRIORITY: [MEDIUM]`
- [Bale review gate for delegated code quality and resource efficiency](0913-herdr-bale-code-review.md) — `#020_IMPROVE_HARNESS_0913`, `PRIORITY: [MEDIUM]`
- [OpenCode Go worker model catalog](0913-opencode-go-model-catalog.md) — `#021_IMPROVE_HARNESS_0913`, `PRIORITY: [MEDIUM]`
- [Windows OpenCode launch and lean Herdr dispatch](0913-opencode-windows-launch-and-lean-herdr.md) — `#022_IMPROVE_HARNESS_0913`, `PRIORITY: [MEDIUM]`
- [Remove strict onboarding and audit skills](0913-remove-strict-onboarding-skills.md) — `#023_IMPROVE_HARNESS_0913`, `PRIORITY: [MEDIUM]`
- [Keep Herdr coordination in the current Git checkout](0919-herdr-shared-checkout.md) — `#024_IMPROVE_HARNESS_0919`, `PRIORITY: [MEDIUM]`
- [Preserve improvement purposes as a checklist](0919-improvement-purpose-checklist.md) — `#025_IMPROVE_HARNESS_0919`, `PRIORITY: [MEDIUM]`
- [Claude Code capability routing skill and team catalog](0921-utilizing-tools-claude-capability-catalog.md) — `#026_IMPROVE_HARNESS_0921`, `PRIORITY: [MEDIUM]`
- [Converge the utilizing-tools skills on the routing pattern](0921-utilizing-tools-skill-parity.md) — `#027_IMPROVE_HARNESS_0921`, `PRIORITY: [MEDIUM]`
- [Tune tight-handoff wait/observation timeout guidance for OpenCode Go workers](0922-opencode-go-tight-handoff-wait-timeout.md) — `#028_IMPROVE_HARNESS_0922`, `PRIORITY: [MEDIUM]`
- [Document Herdr `--kind agy` (Antigravity) done-signal unreliability as expected, not exceptional](0922-agy-done-signal-reliability.md) — `#029_IMPROVE_HARNESS_0922`, `PRIORITY: [MEDIUM]`
- [Model-specific add-on prompt layers](0926-model-family-layer-prompts.md) — `#030_IMPROVE_HARNESS_0926`, `PRIORITY: [MEDIUM]`
- [Orca ADE documentation, capability routing skill, and Herdr coordination](0926-utilizing-tools-orca-ade.md) — `#031_IMPROVE_HARNESS_0926`, `PRIORITY: [MEDIUM]`
- [Pure Orca ADE multi-agent coordination skill and Claude sync](0926-orca-ade-coordinate-agents.md) — `#032_IMPROVE_HARNESS_0926`, `PRIORITY: [MEDIUM]` — historical skill-creation record
- [TypeSafe Jev semantic primitives and native PowerShell helper with graceful fallback](0927-typesafe-ai-skill-integration.md) — `#033_IMPROVE_HARNESS_0927`, `PRIORITY: [MEDIUM]`
- [TypeSafe Jev best practices implementation for task authority, selective routing, ticket triage, and domain freshness](0927-typesafe-best-practices-integration.md) — `#034_IMPROVE_HARNESS_0927`, `PRIORITY: [MEDIUM]` — historical; helpers retired in #050 and #051
- [Dynamic Jev manifest and enhance-jev skill for project-specific customization](0927-dynamic-jev-manifest-and-enhance-skill.md) — `#035_IMPROVE_HARNESS_0927`, `PRIORITY: [MEDIUM]` — skill removal recorded in #052
- [Layer-2 hooks mechanism with jev-hook pre-action Jev gate](0930-layer-2-hooks-and-jev-gate.md) — `#036_IMPROVE_HARNESS_0930`, `PRIORITY: [MEDIUM]`
- [Retire the missing #012 plan route from INDEX](1003-retire-missing-012-plan-route.md) — `#037_IMPROVE_HARNESS_1003`, `PRIORITY: [NORMAL]`
- [User-invoked init-harness-repo skill for scaffolding a minimal Harness](1003-init-harness-repo-skill.md) — `#038_IMPROVE_HARNESS_1003`, `PRIORITY: [MEDIUM]`
- [Correctness fixes from the 2026-10-03 optimization review (group A)](1003-optimization-review-correctness-fixes.md) — `#039_IMPROVE_HARNESS_1003`, `PRIORITY: [MEDIUM]`
- [Record metadata cleanup from the 2026-10-03 optimization review (group E)](1003-record-metadata-cleanup.md) — `#040_IMPROVE_HARNESS_1003`, `PRIORITY: [NORMAL]`
- [Apply the User's group D policy decisions from the 2026-10-03 optimization review](1003-group-d-policy-decisions.md) — `#041_IMPROVE_HARNESS_1003`, `PRIORITY: [MEDIUM]`
- [Apply the User's group B decisions to reduce always-loaded Harness context](1005-group-b-context-load-reduction.md) — `#042_IMPROVE_HARNESS_1005`, `PRIORITY: [MEDIUM]`
- [Apply the User's group C decisions to remove duplicated on-demand guidance](1005-group-c-deduplication.md) — `#043_IMPROVE_HARNESS_1005`, `PRIORITY: [NORMAL]`
- [Make the shell gate always consult Jev and apply the User's Jev guidance decisions](1005-gate-and-jev-decisions.md) — `#044_IMPROVE_HARNESS_1005`, `PRIORITY: [MEDIUM]` — historical gate behavior superseded in #050
- [Coordinate agents on the current branch without Git worktrees, for Herdr and Orca](1005-coordination-without-worktrees.md) — `#045_IMPROVE_HARNESS_1005`, `PRIORITY: [MEDIUM]`
- [Apply the User's repository, record and template decisions from the optimization review](1005-repo-and-record-decisions.md) — `#046_IMPROVE_HARNESS_1005`, `PRIORITY: [MEDIUM]`
- [User-owned raw requirements folder with an INDEX warning](1005-raw-requirements-source.md) — `#047_IMPROVE_HARNESS_1005`, `PRIORITY: [MEDIUM]`
- [Remove the Herdr and Orca ADE coordination skills](1031-remove-coordination-skills.md) — `#048_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]`
- [Improve TypeSafe Jev integration reliability](1031-jev-integration-reliability.md) — `#049_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]` — historical helper coverage superseded in part by #050 and #051
- [Retire three Jev helper scripts](1031-retire-jev-helpers.md) — `#050_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]` — retained router subsequently retired in #051
- [Retire the Jev skill router](1031-retire-jev-skill-router.md) — `#051_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]`
- [Remove the enhance-jev skill](1031-remove-enhance-jev.md) — `#052_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]`
- [Make Codex capability discovery work across sessions](1031-codex-capability-discovery.md) — `#053_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]`
- [Explain onboarding E2E flows one step at a time](1031-onboarding-step-flows.md) — `#054_IMPROVE_HARNESS_1031`, `PRIORITY: [MEDIUM]`
- [Keep decision history inside each ticket](1114-ticket-decision-history.md) — `#055_IMPROVE_HARNESS_1114`, `PRIORITY: [MEDIUM]`
- [Remove the product, risks and proposals folders](1114-remove-product-risk-proposal-folders.md) — `#056_IMPROVE_HARNESS_1114`, `PRIORITY: [MEDIUM]`
- [Load project constraints at every session start](1115-project-constraints.md) — `#057_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Route session policy through the Harness index](1115-session-policy-routing.md) — `#059_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Name onboarding E2E and activity step files](1115-onboarding-e2e-activity-files.md) — `#060_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Document prerequisite data in onboarding E2E overviews](1115-onboarding-e2e-prerequisites.md) — `#061_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Research ticket PRDs into traceable Markdown and HTML](1115-prd-research-skill.md) — `#062_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Repeatable read-only Harness status check](1115-harness-check-skill.md) — `#063_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Cut the session-start context load without losing routes](1115-session-start-context-cut.md) — `#064_IMPROVE_HARNESS_1115`, `PRIORITY: [MEDIUM]`
- [Consult Jev only on request and retire unused Jev test assets](1115-jev-trigger-and-fixture-cleanup.md) — `#065_IMPROVE_HARNESS_1115`, `PRIORITY: [NORMAL]`
- [Give every docs-harness folder a README](1115-folder-readmes.md) — `#066_IMPROVE_HARNESS_1115`, `PRIORITY: [NORMAL]`
- [Refresh the Claude Code catalog and routing skill to the 2026-11-15 runtime](1115-claude-catalog-refresh.md) — `#067_IMPROVE_HARNESS_1115`, `PRIORITY: [NORMAL]`
- [Add the asset-design-style skill with twelve researched UI style systems](1116-design-styles-skill.md) — `#068_IMPROVE_HARNESS_1116`, `PRIORITY: [NORMAL]`
- [Add the asset-design-systems-hallmark skill with fourteen researched Hallmark design systems](1116-hallmark-design-systems-skill.md) — `#069_IMPROVE_HARNESS_1116`, `PRIORITY: [NORMAL]`
- [Rename the asset-design-style skill to asset-design-systems](1117-rename-asset-design-systems-skill.md) — `#070_IMPROVE_HARNESS_1117`, `PRIORITY: [NORMAL]`
- [Ask the User to record an action they request a second time as an AGENTS.md rule](1120-repeat-request-rule-prompt.md) — `#071_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Ask the User to move AGENTS.md rules into project-constraints when the file passes 50 lines](1120-agents-md-length-rule.md) — `#072_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Move SESSION.md and WORKFLOW.md into trimmed harness-constraints and delete both files](1120-session-workflow-into-constraints.md) — `#073_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Add a claude-instructions folder that Claude sessions read at session start](1120-claude-instructions-folder.md) — `#076_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Run prd-research in a new Opus 5.5 high-effort sub-session when the User is on Claude](1120-prd-research-sub-session.md) — `#077_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Run coding tasks in a Sonnet 5.5 sub-session with a User-selectable effort](1120-coding-sub-session.md) — `#078_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Run code research in Haiku 5.5 subagents with a User-selectable effort](1120-research-subagents.md) — `#079_IMPROVE_HARNESS_1120`, `PRIORITY: [MEDIUM]`
- [Ask the User about /compact before a task when context is above 50%](1121-claude-compact-before-task.md) — `#080_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]` — Claude rule removed in #127
- [Let the coding sub-session consult an Opus 5.5 advisor, with an on/off switch and an effort checklist](1121-coding-advisor-addon.md) — `#081_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Add docs-harness/HERDR-TUI.md so Claude can open a Herdr pane and orchestrate other agents](1121-herdr-orchestration-instructions.md) — `#082_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Tell Herdr TUI, the Herdr desktop app and herdr-core (hc) apart in HERDR-TUI.md, and test hc for orchestration](1121-herdr-app-hc-orchestration.md) — `#083_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Split the Herdr instructions into HERDR-TUI.md (TUI) and HERDR-APP.md (desktop app and hc)](1121-herdr-app-file-split.md) — `#084_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Add to HERDR-APP.md how to show a worker in the Herdr desktop app window](1121-herdr-app-visible-worker.md) — `#085_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Offer the Herdr attach command when an own named session runs, with a box for Claude to open it](1121-herdr-own-session-attach.md) — `#086_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Refresh the utilizing-tools-agy skill and docs/tools/antigravity from five agy workers run through the Herdr desktop app](1121-agy-tools-skill-refresh.md) — `#087_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Start Herdr desktop app workers with --dangerously-skip-permissions so they do not ask the User](1121-herdr-app-skip-permissions.md) — `#088_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Add UBIQUITOUS-LANGUAGES.md, a shared glossary for the User, agents and the Harness repo](1121-ubiquitous-languages.md) — `#089_IMPROVE_HARNESS_1121`, `PRIORITY: [MEDIUM]`
- [Add an agy-instructions folder with four Antigravity operational guides read at session start](1122-agy-instructions-folder.md) — `#090_IMPROVE_HARNESS_1122`, `PRIORITY: [MEDIUM]`
- [Add a User-selectable /swarm dispatch option to agy-instructions/coding-subagent.md](1122-coding-subagent-swarm-option.md) — `#091_IMPROVE_HARNESS_1122`, `PRIORITY: [MEDIUM]`
- [Add three findings from a live Herdr desktop app test to HERDR-APP.md](1123-herdr-app-test-findings.md) — `#092_IMPROVE_HARNESS_1123`, `PRIORITY: [MEDIUM]`
- [Refresh the Claude Code catalog against the 2026-11-23 Desktop host](1123-claude-catalog-refresh.md) — `#093_IMPROVE_HARNESS_1123`, `PRIORITY: [MEDIUM]`
- [Add a code-graph skill and a Graphify catalog for projects with large codebases](1123-code-graph-skill.md) — `#094_IMPROVE_HARNESS_1123`, `PRIORITY: [MEDIUM]`
- [Add ticket-DoD.md to every ticket: what the User must answer or do before the ticket can close](1123-ticket-awaiting-user.md) — `#095_IMPROVE_HARNESS_1123`, `PRIORITY: [MEDIUM]`
- [Default Claude browser screenshots to scale 0.5 and zoom for detail](1123-browser-screenshot-scale.md) — `#096_IMPROVE_HARNESS_1123`, `PRIORITY: [NORMAL]`
- [Observe browser pages text-first and wait for a fresh tab before read_page](1123-browser-observe-text-first.md) — `#097_IMPROVE_HARNESS_1123`, `PRIORITY: [NORMAL]`
- [Give agy a working browser route through playwright-cli](1124-agy-browser-playwright-cli.md) — `#098_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Ask goal-griller questions in rounds with yes-accepts recommendations](1124-goal-griller-question-rounds.md) — `#099_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Add a Plain / Controlled (STE-lite) response persona](1124-persona-plain-ste-lite.md) — `#100_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Add a Zero-Context Newcomer response persona](1124-persona-zero-context-newcomer.md) — `#101_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Herdr app: send slash commands from Git Bash and clear inherited Claude variables](1124-herdr-git-bash-and-claude-env.md) — `#102_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Record how to turn on Code Mode for claude -p workers, with token measurements](1124-code-mode-claude-p-worker.md) — `#103_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Sub-session instructions: fall back when the host has no session tool](1124-sub-session-fallback-without-session-tool.md) — `#104_IMPROVE_HARNESS_1124`, `PRIORITY: [NORMAL]`
- [Route Claude Desktop searches through a persistent Code Mode worker in Herdr](1124-code-mode-search-worker.md) — `#105_IMPROVE_HARNESS_1124`, `PRIORITY: [MEDIUM]`
- [Run the Code Mode search worker in the Claude Desktop Terminal panel, as a User option](1125-code-mode-worker-terminal-panel.md) — `#106_IMPROVE_HARNESS_1125`, `PRIORITY: [NORMAL]`
- [Add per-mod instructions under claude-instructions/mods/ that ask the User before installing a mod](1125-claude-mods-install-instructions.md) — `#107_IMPROVE_HARNESS_1125`, `PRIORITY: [NORMAL]`
- [Add the rnd skill: deep-dive research of a repository, skill or plugin and its fit for this Harness](1128-rnd-research-skill.md) — `#108_IMPROVE_HARNESS_1128`, `PRIORITY: [NORMAL]`
- [Add the asset-design-systems-uiux-promax skill: 80 UI UX Pro Max styles as Hallmark-style references](1128-asset-design-systems-uiux-promax.md) — `#109_IMPROVE_HARNESS_1128`, `PRIORITY: [NORMAL]`
- [Start the Code Mode search worker with --dangerously-skip-permissions](1128-code-mode-worker-skip-permissions.md) — `#110_IMPROVE_HARNESS_1128`, `PRIORITY: [NORMAL]`
- [Move harness-improvements/ from docs-harness/ to the repository root](1128-move-harness-improvements-to-root.md) — `#111_IMPROVE_HARNESS_1128`, `PRIORITY: [NORMAL]`
- [Add the lesson-path skill: a systems-thinking learning path for beginners, built from one source](1128-lesson-path-skill.md) — `#112_IMPROVE_HARNESS_1128`, `PRIORITY: [NORMAL]`
- [Cut session-start tokens in INDEX.md and research-subagents.md](1129-session-start-token-cut.md) — `#113_IMPROVE_HARNESS_1129`, `PRIORITY: [MEDIUM]`
- [Run the full Session retrieval for short and read-only requests](1129-retrieval-for-short-requests.md) — `#114_IMPROVE_HARNESS_1129`, `PRIORITY: [MEDIUM]`
- [Enforce the search-worker switch with a PreToolUse hook](1129-search-worker-gate-hook.md) — `#115_IMPROVE_HARNESS_1129`, `PRIORITY: [MEDIUM]`
- [Report links to base-only files as info in a consumer repository, so a fresh Harness copy passes its checks](1204-consumer-base-only-links.md) — `#116_IMPROVE_HARNESS_1204`, `PRIORITY: [NORMAL]`
- [Add concrete anti-over-engineering rules to the change steps of #075](1205-anti-overengineering-rules-in-075.md) — `#117_IMPROVE_HARNESS_1205`, `PRIORITY: [MEDIUM]`
- [Restore the blast-radius skill after the main rollback, retested on YGZ](1205-restore-blast-radius-skill.md) — `#118_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]`
- [Herdr coordinators send a worker its open items, at most twice](1205-herdr-open-items-follow-up.md) — `#119_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]`
- [Credit Matt Pocock's MIT license in the copied writing-for-agents skill](1205-writing-for-agents-mit-attribution.md) — `#120_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]`
- [Date the /compact prompt, warn that its claims may be stale, point instead of copying, and redact secrets](1205-compact-prompt-handoff-rules.md) — `#121_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]` — Claude rule removed in #127
- [Give improve-harness a checklist of seven places to look for friction in a session](1205-improve-harness-friction-checklist.md) — `#122_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]`
- [Let a User's own request for /compact go straight to writing the prompt](1205-compact-on-user-request.md) — `#123_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]` — Claude rule removed in #127
- [Add five code-product skills from mattpocock/skills, adapted to Harness rules](1205-add-five-code-product-skills.md) — `#124_IMPROVE_HARNESS_1205`, `PRIORITY: [NORMAL]`
- [Name rnd report files and notes folders in English](1206-rnd-english-file-names.md) — `#125_IMPROVE_HARNESS_1206`, `PRIORITY: [NORMAL]`
- [Add the wayfinder and retro skills from mattpocock/skills, adapted to Harness rules](1206-add-wayfinder-and-retro-skills.md) — `#126_IMPROVE_HARNESS_1206`, `PRIORITY: [NORMAL]`
- [Act on the YGZ coupon retro handoff: search-worker fallback, worker role and session-start reads](1206-ygz-coupon-retro-handoff.md) — `#127_IMPROVE_HARNESS_1206`, `PRIORITY: [MEDIUM]`
- [Add a cross-provider code review skill and a list of outside reviewer models (Gemini first)](1206-cross-provider-code-review.md) — `#128_IMPROVE_HARNESS_1206`, `PRIORITY: [NORMAL]`
- [Add a Plain / Controlled (STE-lite) + Send check persona with three rules borrowed from Caveman](1206-persona-send-check-addon.md) — `#129_IMPROVE_HARNESS_1206`, `PRIORITY: [NORMAL]`
- [Route browser and Windows-app control per host in DESKTOP-CONTROL.md](1207-desktop-control-routing.md) — `#130_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Add a user-invoked desktop-control skill that runs a UI task by DESKTOP-CONTROL.md](1207-desktop-control-skill.md) — `#131_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Add a Memory location check to the improve-harness session review](1207-memory-location-check.md) — `#132_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Give improve-harness review findings a path:line source, a quoted line and a count per place](1207-review-finding-format.md) — `#133_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Back up host files outside git with a SHA-256 and RESTORE.md before a Harness change edits them](1207-host-file-backup.md) — `#134_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Skip mock-sources in the harness_check link scan and repoint the stale SESSION.md line](1207-check-scope-and-stale-pointer.md) — `#135_IMPROVE_HARNESS_1207`, `PRIORITY: [NORMAL]`
- [Print the session-start read list with harness_check --session, so an agent reads every file Session retrieval selects](1209-session-start-manifest.md) — `#136_IMPROVE_HARNESS_1209`, `PRIORITY: [MEDIUM]`
- [Allocate the next resource ID, creation date and file name with harness_check --next-id](1210-next-id-allocation.md) — `#137_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Check an improvement record's shape, listing, status and backups with harness_check --record](1210-record-preflight-check.md) — `#138_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Back up host files outside git with one script that copies, hashes and writes RESTORE.md](1210-host-file-backup-script.md) — `#139_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Prepare and run before/after replay arms with one script](1210-replay-arms-kit.md) — `#140_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Make the search gate's refusal name exactly what it still allows](1210-search-gate-reason-text.md) — `#141_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Move the commit-on-main and cheap-replay rules and two User aliases from host memory into the Harness](1210-move-memory-rules-into-harness.md) — `#142_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Add the filetree mod to claude-instructions/mods/ with Follow work off](1210-add-filetree-mod.md) — `#145_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Test the fail-first and coverage-label proof rules from 100x in #075, and drop both](1210-proof-rules-from-100x-in-075.md) — `#146_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Give each replay run its own copy of its arm](1210-replay-runs-own-arm-copy.md) — `#147_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Print every harness_check row and RESULT before the item lists, and give each links item its line](1210-harness-check-summary-first-output.md) — `#148_IMPROVE_HARNESS_1210`, `PRIORITY: [MEDIUM]`
- [Report docs-harness links to missing files outside docs-harness as info in a consumer, and write such code paths as text in tickets](1210-consumer-outside-docs-harness-links.md) — `#149_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Fix every referrer after deleting or renaming a docs-harness file, and choose repaired link targets from evidence](1210-link-repair-on-delete-and-rename.md) — `#150_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Report a ticket in tickets/completed/ whose status is not completed as metadata drift](1210-completed-ticket-status-check.md) — `#151_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Exempt raw-evidence and source-copy folders that a ticket docs manifest lists from the folder README check](1210-ticket-evidence-folder-readme-exemption.md) — `#152_IMPROVE_HARNESS_1210`, `PRIORITY: [NORMAL]`
- [Continue matt-retro in a consumer repository as a two-session loop with the base Harness repo](1210-matt-retro-two-session-loop.md) — `#153_IMPROVE_HARNESS_1210`, `PRIORITY: [MEDIUM]` — skill renamed to harness-retro on 2026-12-11 (#156)
- [Hand the User a Skip-permission start command in auto mode instead of trying it first](1211-herdr-auto-mode-start-hand-over.md) — `#154_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Show in a consumer which base Harness revision its last sync came from](1211-consumer-base-revision-row.md) — `#155_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Keep the original matt-retro skill and move the loop-enhanced retro to a new harness-retro skill](1211-rename-enhanced-retro-to-harness-retro.md) — `#156_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [List the three harness-usage-mods in the Claude mods route](1211-harness-usage-mods.md) — `#157_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe effort-optimizer 0.4.0 and the nhatanhai originals in the harness-usage-mods route](1211-effort-optimizer-0-4-0.md) — `#158_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe read-router 0.3.0 and the FRD accuracy test in the harness-usage-mods route](1211-read-router-0-3-0.md) — `#159_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe read-router project-file notes (0.5.0) and the 0.4.0 files on/off measurement](1211-read-router-project-files.md) — `#160_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe subagent-router 0.3.0 pane off in the harness-usage-mods route](1211-subagent-router-pane-off.md) — `#161_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Rename the claude-mods mods with the mod- prefix in guidance and usage guides](1211-mod-prefix-names.md) — `#162_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe mod-read-router 0.7.0 pane off in the mods route and usage guide](1211-read-router-pane-off.md) — `#163_IMPROVE_HARNESS_1211`, `PRIORITY: [NORMAL]`
- [Describe mod-effort-optimizer 0.6.0 and mod-subagent-router 0.5.0 and 0.6.0 in the mods route](1212-update-usage-mods-doc.md) — `#164_IMPROVE_HARNESS_1212`, `PRIORITY: [NORMAL]`
- [Describe mod-read-router 0.8.0 and when a large file gets no notes in the mods route and guide](1212-read-router-0-8-0.md) — `#165_IMPROVE_HARNESS_1212`, `PRIORITY: [NORMAL]`
- [Describe mod-read-router 0.9.0 to 0.12.2 (section notes, English notes, max, words) in the mods route and guide](1212-read-router-0-12-2.md) — `#166_IMPROVE_HARNESS_1212`, `PRIORITY: [NORMAL]`
- [Add Codex with --yolo as a worker kind in the Herdr desktop app route](1213-codex-worker-in-herdr-app.md) — `#167_IMPROVE_HARNESS_1213`, `PRIORITY: [NORMAL]`
- [Keep replay arms out of Claude's temp folder so replays load AGENTS.md](1213-replay-arms-outside-claude-temp.md) — `#168_IMPROVE_HARNESS_1213`, `PRIORITY: [MEDIUM]`
- [Check workflows with TLA+ and coordinate worker orders by permission epoch](1214-tla-workflows-skill.md) — `#169_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Ask guided questions when starting TLA+ workflows](1214-tla-workflows-guided-questions.md) — `#170_IMPROVE_HARNESS_1214`, `PRIORITY: [NORMAL]`
- [Check modeled Harness permissions and proposed rules with Z3](1214-z3-constraints.md) — `#171_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Prove worker order properties in Lean and guide proof checks](1214-lean-proofs.md) — `#172_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Prove ledger updates in Rocq and compare extracted OCaml with SQLite](1214-rocq-proofs.md) — `#173_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Align Permission Epoch issuance across TLA+, Z3, Lean, Rocq and SQLite](1214-permission-epoch-alignment.md) — `#174_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Choose and combine formal verification methods through guided questions](1214-formal-verification.md) — `#175_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Track formal models and detect stale verification evidence](1214-formal-verification-registry.md) — `#176_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Use registered evidence and formal verification during Harness improvements](1214-improve-harness-formal-verification.md) — `#177_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Check formal evidence in Harness status reports and ticket acceptance](1214-ticket-and-harness-formal-verification.md) — `#178_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Evaluate formal verification and registry reuse in a consumer repository](1214-consumer-formal-verification-pilot.md) — `#179_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Keep consumer verification data under project version control across Harness syncs](1214-consumer-registry-ownership.md) — `#180_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Evaluate CI checks for formal evidence and selective verification](1214-formal-verification-ci-pilot.md) — `#181_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Compare formal coupon models with YGZ C# behavior](1214-ygz-coupon-formal-verification.md) — `#182_IMPROVE_HARNESS_1214`, `PRIORITY: [MEDIUM]`
- [Exercise coding, worker authority and Harness acceptance on one YGZ coupon ticket](1215-ygz-coupon-ticket-replay.md) — `#183_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Verify YGZ coupon discount across service boundaries and worker handoffs](1215-ygz-discount-ticket-replay.md) — `#184_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Verify the combined YGZ coupon lifecycle across Basket, Discount and Ordering](1215-ygz-coupon-lifecycle.md) — `#185_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Return pending checkout, recover carts and reconcile held coupons](1215-ygz-pending-checkout-recovery.md) — `#186_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Compare YGZ ticket reviews with and without formal methods](1215-ygz-formal-methods-controlled-trial.md) — `#187_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Choose proportionate formal checks for everyday Harness work](1215-formal-verification-in-practice.md) — `#188_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Keep personal consumer verification data out of Git and Harness sync](1215-private-consumer-verification.md) — `#189_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Prefer deterministic checks across AI providers](1215-deterministic-checks.md) — `#190_IMPROVE_HARNESS_1215`, `PRIORITY: [MEDIUM]`
- [Select session reads by host and model](1216-session-retrieval-by-host-and-model.md) — `#191_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Check ticket lifecycle and Definition of Done before handoff](1216-ticket-lifecycle-and-dod.md) — `#192_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Plan Base Harness and consumer syncs before editing](1216-plan-harness-sync.md) — `#193_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Capture verifier runs and validate Formal Registry evidence before recording](1216-record-formal-evidence.md) — `#194_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Check PRD report criteria and questions against ticket DoD](1216-check-prd-ac-dod.md) — `#195_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Check Domain metadata and freshness against changed sources](1216-check-domain-freshness.md) — `#196_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Generate and verify the initial Harness scaffold from interview answers](1216-automate-harness-scaffold.md) — `#197_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Score agent replays against shared criteria across providers](1216-score-agent-replays.md) — `#198_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Report Harness checks as versioned JSON (roadmap 200)](1216-harness-check-json.md) — `#199_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Rehearse a Harness upgrade with an existing consumer (roadmap 205)](1216-consumer-rollout-rehearsal.md) — `#200_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Trim repeated guidance from session and checker reads (roadmap 207)](1216-trim-repeated-harness-guidance.md) — `#201_IMPROVE_HARNESS_1216`, `PRIORITY: [MEDIUM]`
- [Trace PDF evidence by acceptance criterion](1217-trace-pdf-evidence-by-ac.md) — `#202_IMPROVE_HARNESS_1217`, `PRIORITY: [MEDIUM]`
- [Explain Top-Down and Bottom-Up retrieval in the Harness design guide](1218-top-down-and-bottom-up-retrieval.md) — `#203_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Include active plan references in session retrieval](1218-include-plan-references-in-session.md) — `#204_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Align worker failure choices with the active search gate](1218-align-search-worker-fallback.md) — `#205_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Define when INDEX routing needs Bottom-Up evidence](1218-define-retrieval-fallback-in-index.md) — `#206_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Select host workflow guides by task intent](1218-select-workflow-guides-by-intent.md) — `#207_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Return only the selected chat persona during session retrieval](1218-return-selected-persona-only.md) — `#208_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Check routes and backlinks for unnumbered Harness guides](1218-check-guide-routes-and-backlinks.md) — `#209_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Select exact model add-ons in newly scaffolded Harness layers](1218-scaffold-model-specific-layers.md) — `#210_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Align the retrieval guides with the current Harness workflow](1218-align-retrieval-documentation.md) — `#211_IMPROVE_HARNESS_1218`, `PRIORITY: [MEDIUM]`
- [Compare blind YGZ reviews with and without a feature verification hint](1220-ygz-blind-verification-trial.md) — `#212_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare blind reviews of YGZ checkout and coupon recovery](1220-ygz-checkout-blind-review.md) — `#213_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare YGZ checkout reviews with and without runtime verification](1220-ygz-checkout-runtime-verification.md) — `#214_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare YGZ revenue reviews with and without runtime verification](1220-ygz-revenue-runtime-verification.md) — `#215_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare YGZ concurrent inventory reviews with and without runtime verification](1220-ygz-inventory-runtime-verification.md) — `#216_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare agent repairs of concurrent YGZ inventory deductions with and without runtime verification](1220-ygz-inventory-repair-comparison.md) — `#217_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Compare YGZ inventory fixes for interrupted writes and duplicate orders](1221-ygz-inventory-recovery-comparison.md) — `#218_IMPROVE_HARNESS_1221`, `PRIORITY: [MEDIUM]`
- [Split the harness-usage-mods guide into one file per mod](1221-split-usage-mods-guide.md) — `#219_IMPROVE_HARNESS_1221`, `PRIORITY: [NORMAL]`
- [Compare detection and repair of blind YGZ inventory variants with runtime feedback](1221-ygz-inventory-repair-feedback.md) — `#220_IMPROVE_HARNESS_1221`, `PRIORITY: [MEDIUM]`
- [Compare medium and max effort on blind YGZ inventory repairs](1221-ygz-inventory-feedback-medium.md) — `#221_IMPROVE_HARNESS_1221`, `PRIORITY: [MEDIUM]`
- [Repeat the blind YGZ inventory comparison at medium effort](1221-ygz-inventory-medium-replication.md) — `#222_IMPROVE_HARNESS_1221`, `PRIORITY: [MEDIUM]`
- [Randomize YGZ runtime access after independent diagnoses](1221-ygz-inventory-delayed-feedback.md) — `#223_IMPROVE_HARNESS_1221`, `PRIORITY: [MEDIUM]`
- [Compare YGZ environment decisions with randomized runtime access](1222-ygz-inventory-environment.md) — `#224_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Separate metadata and execution evidence for YGZ inventory decisions](1222-ygz-inventory-evidence-factorial.md) — `#225_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Verify runtime behavior with project commands and private Consumer evidence](1222-runtime-verification.md) — `#226_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Evaluate runtime evidence while solving a ticket](1222-runtime-ticket-evidence.md) — `#227_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Evaluate runtime evidence during a Harness improvement](1222-runtime-improvement-evidence.md) — `#228_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Rehearse runtime verification on an isolated WeCopyTrade.BE copy](1222-runtime-consumer-rehearsal.md) — `#229_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Assess release readiness and close the runtime verification series](1222-runtime-release-assessment.md) — `#230_IMPROVE_HARNESS_1222`, `PRIORITY: [MEDIUM]`
- [Codex desktop routing and comparative benchmarks](1220-codex-desktop-benchmarks.md) — `#232_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Visual Explainer and Codex research selection](1220-visual-explainer-researcher.md) — `#233_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Preserve research history for independent review](1220-research-history.md) — `#234_IMPROVE_HARNESS_1220`, `PRIORITY: [MEDIUM]`
- [Add the explain-clearly skill for text the User finds hard to understand](1224-explain-clearly-skill.md) — `#235_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
- [Apply five prompt-audit fixes to the persona, Herdr app and mod guides](1224-prompt-audit-fixes.md) — `#236_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
- [Match the Gemini model lists to agy 1.6.1 and record the picks of the User](1224-agy-model-lists-1-6-1.md) — `#237_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
- [Run coding sub-sessions on Sonnet 5.6 at medium effort with an Opus 5.6 advisor](1224-coding-session-sonnet-5-6-medium.md) — `#238_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
- [Add the asset-design-3d-object skill for 3D models shown on a web page](1225-blender-to-web-skill.md) — `#239_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Add budgets, loading, controls and version notes to the asset-design-3d-object skill](1225-3d-object-skill-budgets-loading.md) — `#240_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Design in Blender through Blender MCP in the asset-design-3d-object skill](1225-blender-mcp-in-3d-object-skill.md) — `#241_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Run prd-research sub-sessions on Opus 5.6 at high effort](1225-prd-session-opus-5-6.md) — `#242_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Let the search gate pass recursive searches outside the repository](1225-search-gate-outside-repo-search.md) — `#243_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Bring the enhanced lesson-path skill from BaleSBH into Base](1225-lesson-path-from-balesbh.md) — `#244_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Add the original teach, Anatomy and Visual Explainer skills](1225-original-teach-anatomy-visual-explainer.md) — `#245_IMPROVE_HARNESS_1225`, `PRIORITY: [NORMAL]`
- [Install and run the whole target in every rnd study](1226-rnd-install-and-run-in-full.md) — `#246_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Add Motion Studio and its 21 HyperFrames skills](1226-add-motion-studio.md) — `#247_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Merge the two Visual Explainer skills into one complete skill](1226-merge-visual-explainer-skills.md) — `#248_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Keep each skill's setup inside that skill](1226-setup-inside-skills.md) — `#249_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Record only other models' studies in research-history](1226-research-history-other-models.md) — `#250_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Report vacuous TLC runs as inconclusive](1226-flag-vacuous-tlc-runs.md) — `#251_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Record a formal PASS only after planted faults are caught](1226-require-caught-controls.md) — `#252_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Compare theorem statements before and after a proof repair](1226-lock-theorem-statements.md) — `#253_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [List a ticket's business rules before formal verification](1226-ask-business-rules-for-ticket.md) — `#254_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Keep business checks in their own folder](1226-separate-business-verification-folder.md) — `#255_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Replace domain records with a drift scan of business rules](1226-replace-domain-with-drift-scan.md) — `#256_IMPROVE_HARNESS_1226`, `PRIORITY: [NORMAL]`
- [Save Wayfinder history for each invocation](1227-wayfinder-history.md) — `#257_IMPROVE_HARNESS_1227`, `PRIORITY: [NORMAL]`
- [Use targeted Agent Desktop reads on Windows](1230-desktop-control-targeted-reads.md) — `#258_IMPROVE_HARNESS_1230`, `PRIORITY: [NORMAL]`
- [Benchmark token usage for AI agent tools in RnD](1231-rnd-agent-token-benchmark.md) — `#259_IMPROVE_HARNESS_1231`, `PRIORITY: [NORMAL]`
- [Choose Codex browser and Windows tools per step](1231-codex-desktop-browser-routing.md) — `#260_IMPROVE_HARNESS_1231`, `PRIORITY: [NORMAL]`
- [Compact PRD reports with verified PDF evidence](1231-compact-prd-evidence.md) — `#261_IMPROVE_HARNESS_1231`, `PRIORITY: [NORMAL]`
- [Keep RnD results with each study](0101-retire-research-history.md) — `#262_IMPROVE_HARNESS_0101`, `PRIORITY: [NORMAL]`
- [Add the mod-login-watch guide to the Claude Code mods](1224-mod-login-watch-guide.md) — `#263_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
- [Remove the harness-usage-mods guide and give each mod its own steps](1224-remove-harness-usage-mods-guide.md) — `#264_IMPROVE_HARNESS_1224`, `PRIORITY: [NORMAL]`
