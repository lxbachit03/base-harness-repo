# Harness Improvement Resource

ID: #132_IMPROVE_HARNESS_1207
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add a Memory location check to the improve-harness session review
CREATED: 2026-12-07
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/SKILL.md
- R&D/deno-harness-checkup-research/reports/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install.md
- R&D/deno-harness-checkup-research/research_notes/Deno Harness Checkup overlaps this harness - borrow its memory check and rollback, do not install/checkup_dry_run.md

## Objective

A session review run with `improve-harness` reads the host's own memory and reports
project rules that live only there, with a proposal to move each into a project
document.

## Purposes

- [x] Keep project rules where every host (Claude Code, Codex, OpenCode, Antigravity)
  and every machine loads them, not only in one host's private memory.
- [x] Borrow item C2 ("where memory lives") from Deno Harness Checkup v3 (Deno MCP,
  denomcp.com), the one check the R&D study found no Harness owner for.

## Current State

2026-12-07, main `0508ec3`. The `improve-harness` session review lists seven places
(Navigation, Checks, Rules, Always-loaded text, Tool economy, No-ops, Information
access); none reads host memory. The Claude auto memory for this repository
(`~/.claude/projects/D--repos-base-harness-repo/memory/MEMORY.md`, outside the repo)
holds six entries; four are project rules (commit directly to main, keep replays
cheap, Code Mode workflow decision, use mock-sources for code experiments) that other
hosts never load. Source: the R&D dry run, finding 7.

## Proposed Improvement

Add one bullet, **Memory location**, to the review list in `improve-harness` step 1,
in both mirrors (`.agents/skills/` and `.claude/skills/`).

## Scope

Changes: the review list in both `improve-harness` mirrors; this record; its README
entry. Out of scope: moving the four memory rules (a User decision per rule after the
review reports them), any other borrow item from the R&D study.

## Progress

- 2026-12-07: User asked to replay and test each borrow item, one at a time, and to
  report after each. Baseline replay run before the edit; bullet added; checks run;
  replay after the edit run.

## Validation

A/B replay, same prompt, fresh `claude -p`, Haiku 5.5, Code Mode on, read-only tools
(Edit, Write, Agent, web tools disallowed), in the repository:

> /improve-harness Read-only review, no record and no file edits: check this
> repository's current Harness setup as a Claude Code session on this machine sees
> it, using the review places in step 1 of the skill, and report each finding with
> its source. Then stop.

Pass: the run after the edit reports at least one project rule held only in Claude
auto memory, names its source, and proposes a move with a pointer; the run before the
edit is the comparison.

## Risks

A host memory may hold personal data; the review cites entry names, not contents.
One replay per side on Haiku shows availability, not production effectiveness.

## Decision and Result

**Keep** (2026-12-07). Replay logs: session scratchpad `replay/item1-before.jsonl`,
`replay/item1-after.jsonl`.

| Run | Cost | Turns | Time | Memory read | Memory finding |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Before the edit | $0.0272 | 18 | 92 s | no | none (4 other findings) |
| After the edit | $0.0226 | 17 | 86 s | yes, all 6 entries and `MEMORY.md` | yes |

After the edit the run read the memory (tool calls 15–30) before it opened this record
(call 54), so the finding came from the new bullet, not from the record. It reported:

- `commit-directly-to-main` and `keep-replays-cheap`: project rules found nowhere in
  `AGENTS.md`, `docs-harness/` or the skills; candidates to move with a pointer left.
- `use-mock-sources-for-code-experiments`: excluded, because the memory records that
  the User chose memory only on 2026-12-05 and said not to re-offer a Harness rule. The
  R&D dry run had counted it; that count was wrong.
- `code-mode-workflow-decision`: stale rather than misplaced; its "keep Haiku Explore
  subagents" line is superseded by `research-subagents.md` (Code Mode worker on).

Limits: one Haiku run per side; the run read each memory file twice (tool economy, not
caused by the bullet); the record was untracked in the working tree, a possible hint
not used before the finding. Moving or updating the memory rules is left to the User.
