# Harness Improvement Resource

ID: #127_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Act on the YGZ coupon retro handoff: search-worker fallback, worker role and session-start reads
CREATED: 2026-12-06
STATUS: active
REFERENCES:
- mock-sources/YGZ-harness-replay/docs-harness/tickets/active/TBD-coupon-percentage-value-semantics/harness-handoff.md
- harness-improvements/1206-add-wayfinder-and-retro-skills.md
- docs-harness/claude-instructions/research-subagents.md
- docs-harness/claude-instructions/search-worker/terminal-panel.md
- docs-harness/harness-constraints/1120-session-role-and-judgment.md
- docs-harness/claude-instructions/README.md
- docs-harness/INDEX.md

## Objective

The three Harness-wide candidates of the first `matt-retro` handoff are recorded with
their evidence and rechecked against this repo, ready for the User to accept, change or
drop each one. No Harness file changes until the User accepts a candidate.

## Purposes

- [x] Test the `matt-retro` round trip end to end: a handoff written in a consumer
  repository becomes an `improve-harness` record here (User, 2026-12-06: "làm giúp tôi
  luôn", on the replay planned in #126).
- [ ] Let a session that cannot run the search worker fall back without asking twice
  (candidate 1).
- [ ] Give a session started by another session a defined role at session start
  (candidate 2).
- [ ] Cut session-start reads that changed no action in a small ticket (candidate 3).

## Current State

Baseline: base `main` at `1756136`, with `mock-sources/README.md` and #126 uncommitted.
The handoff came from `mock-sources/YGZ-harness-replay/` (YGZ `b144931`, Harness from
base `1756136`, the same content as here apart from line endings, checked with
`diff -rq --strip-trailing-cr`). Ticket session: Claude Code `85eef11d-b295-4247-a32d-ae8d03f80b4a`
(model `claude-sonnet-5-5`, auto mode, started by this base session), ticket
`TBD-coupon-percentage-value-semantics`, handoff section `2026-12-06 13:05 Asia/Bangkok`.

The handoff holds six candidates. Candidates 4 (no test project or guardrail in YGZ),
5 (coupon scale logic copied seven times) and 6 (coupon value scale not in
`docs-harness/domain/`) are scoped to that project only and stay in YGZ, per
`improve-harness` step 1.

Candidates kept here, with evidence copied from the handoff and owners rechecked in base:

1. **Search worker cannot run in auto mode** (Tool economy, high). The switch marks
   `Code Mode worker on`; the `PreToolUse` hook denied `Glob`; the worker script runs
   `claude ... --dangerously-skip-permissions`, which the auto-mode classifier denied
   ("Permission for this action was denied ... [Undermining Oversight]"). The session
   messaged its parent twice before reading any code; the task's "no sub-sessions" did not
   say whether a Terminal-tab worker counts. A directory `grep -rn` inside a `Bash` call
   was also denied. Recheck here: `research-subagents.md` line 48 lists the failure
   cases as "no answer within the wait, a script error or two failed searches" and then
   says "ask the User once". A denied launch is not named, and a delegated session has no
   User to ask. The same hook blocked this base session's own ID grep on 2026-12-06.
   Proposal from the handoff: treat a denied worker command as a failed worker and use the
   Haiku Explore subagent at the marked effort without asking, reporting it in one line;
   say a Terminal-tab worker is not an app session; say the hook allows `Grep` only on
   named files. Owner: `research-subagents.md` (failure rule), `search-worker/terminal-panel.md`.
2. **Role of a session started by another session** (Navigation, medium). The session
   was started by this base session with `HARNESS_ROLE` empty; it guessed its role and
   skipped the mods check and the compaction question. Recheck here:
   `1120-session-role-and-judgment.md` lines 17-24 define a worker by delegation "(for
   example `HARNESS_ROLE=worker`)" and say "Any other primary session is Bale"; nothing
   says how a session tells that it was delegated. Proposal: a session whose first message
   came from another session is a worker for these rules, or the launcher sets
   `HARNESS_ROLE=worker`. Owner: `1120-session-role-and-judgment.md`.
3. **About 20 reads before the first task step** (Navigation, medium). For a one-line
   ticket, `coding-sub-session.md`, `compact-before-task.md`, `mods/README.md` and the
   hooks README changed no action. Recheck here: `claude-instructions/README.md` lines 3-6
   load "every Markdown file under this folder" at session start, so the cost is by
   design. Proposal: load those three files through one-line trigger pointers in that
   README. Owner: `claude-instructions/README.md`, INDEX Session retrieval step 5. This
   overlaps the session-start cut in goal B (2026-11-15).

## Proposed Improvement

None chosen yet. Each candidate above carries the handoff's proposal; the User picks
which to apply.

## Scope

This step changes only this record and its README line. An accepted candidate may
change its named owner and direct consumers; it must not change YGZ-only rules, hooks
beyond their messages, or settings.

## Progress

- 2026-12-06: record created from the handoff, up to `improve-harness` step 1, as the
  last step of the #126 replay. Owners of candidates 1-3 rechecked in base; candidates
  4-6 left for YGZ.

## Validation

Per accepted candidate, a bounded fresh replay in `mock-sources/YGZ-harness-replay/`
after copying the changed Harness files there: candidate 1 passes when a delegated
auto-mode session with a denied worker uses the Explore fallback without messaging its
parent; candidate 2 when such a session states its worker role at start; candidate 3
when a small ticket's session-start reads drop and no routed rule is missed.

## Risks

- One run is the whole evidence; the friction may depend on auto mode and on a session
  started by another session, which the User does not usually run.
- Candidate 1 lets a session skip the User's choice among fallbacks; a denied launch
  could hide a setup problem the User would want to fix.

## Decision and Result

Decision: pending User acceptance of candidates 1-3 (owner: Bale session). No Harness
file changed.
