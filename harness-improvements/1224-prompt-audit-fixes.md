# Harness Improvement Resource

ID: #236_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Apply five prompt-audit fixes to the persona, Herdr app and mod guides
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/read-router.md
- docs-harness/claude-instructions/mods/subagent-router.md
- docs-harness/claude-instructions/mods/effort-optimizer.md
- docs-harness/claude-instructions/mods/harness-usage-mods.md
- docs-harness/PERSONA.md
- docs-harness/HERDR-APP.md
- R&D/opus-5-6-playbook-research/reports/Opus 5.6 playbook mostly matches existing harness rules - borrow the audit, skip its CLAUDE.md lines.md

## Objective

The mod guides, `PERSONA.md` and `HERDR-APP.md` state current behavior: no line contradicts another
guide, no mod text narrates an earlier version, and run logs live in their records only.

## Purposes

- [x] A session learns from the start-up mods README that project files can become notes when the User turns that on.
- [x] A guide loaded for one task carries rules, not the history of the runs behind them.

## Current State

Baseline: `main` at `135583b`, with the uncommitted Opus 5.6 study files. A read-only run of the
`claude-api` skill's `prompt-audit` (Claude Code 2.1.355, target `claude-opus-5-6`) over `AGENTS.md` and
`docs-harness/` found, at these baseline lines:

1. `mods/README.md:37` said project files "always pass word for word"; `mods/read-router.md:14` and
   `docs/claude-mods/read-router.md:11` say `files project on` turns notes on for them.
2. `mods/read-router.md:15` called a 0.5.0 feature "built; installed after the push and update" while
   0.12.2 is installed (#166). The three mod files described behavior relative to earlier versions.
3. `mods/harness-usage-mods.md:53` said the `nhatanhai-*` originals are installed, at a path of user
   `DEV`. `claude plugin list` on this machine shows none.
4. `PERSONA.md:5` used capitalized emphasis (`ONLY`, `NEVER`) without a reason.
5. `HERDR-APP.md:276` held run logs that #167 and two other records also hold. Line 320 said the app and
   the Load context were not run, against lines 276 to 297.

The full `harness_check.py` was clean and the formal registry current before the edits. No edited file is
a registered input.

## Proposed Improvement

Correct the two stale statements, state mod behavior without version history, make the originals section
conditional, write the persona scope as plain rules with a reason, and replace the Herdr run logs with links
to their records.

## Scope

The seven guides in REFERENCES, this record and its README line. The User accepted items 1 to 5 of the audit
on 2026-12-24. Left out: moving the session guides from the 5.5 models to 5.6, which waits for a comparison
on a real task, and the differing Gemini model lists, which need `agy models`.

## Progress

2026-12-24: record written, five fixes applied, checks and replay run.

## Validation

- `harness_check.py` full: clean before and after (235 IDs after, all local links resolve).
- `--quick --session`: prints the same persona as before, "Plain / Controlled (STE-lite) + Send check".
- Formal registry against the baseline report: 0 checks changed, 6 current.
- Removed Herdr run facts compared with the visible-worker, test-findings, Codex (#167) and hc
  orchestration records: each run and its limits are there.
- Fresh replay, 2026-12-24: one read-only Haiku Explore subagent, told to skip session retrieval, got five
  questions and no hint of the edits. Criteria: the answer matches the current text and cites it. All five
  passed: project-file notes are possible, off by default, and INDEX always passes whole; the originals'
  state is unknown until `claude plugin list` runs; the persona covers chat only and two ticks give Default;
  the Codex evidence was reached through the new link, with the `hc keys enter` step; the effort optimizer
  runs in the desktop app.

Not measured: any effect on task quality or tokens. The replay ran on one model, without the start-up
reads, and started no Herdr worker.

## Risks

- The persona parser in `harness_check.py` reads `PERSONA.md`. Mitigation: compare the printed persona
  before and after.
- A run detail could exist only in the removed Herdr text. Mitigation: compare each fact with the records.

## Decision and Result

Keep. The guides match the installed mods and the recorded runs, and the replay found each changed rule.
