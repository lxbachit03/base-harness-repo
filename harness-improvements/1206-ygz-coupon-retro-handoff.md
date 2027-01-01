# Harness Improvement Resource

ID: #127_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Act on the YGZ coupon retro handoff: search-worker fallback, worker role and session-start reads
CREATED: 2026-12-06
STATUS: completed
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
- [x] Let a session that cannot run the search worker fall back without asking twice
  (candidate 1).
- [x] Give a session started by another session a defined role at session start
  (candidate 2).
- [x] Cut session-start reads that changed no action in a small ticket (candidate 3).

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

The User chose on 2026-12-24 ("Làm đề xuất 1, 2. Còn đề xuất 3 thì bỏ rule
compact-before-task.md đi"):

1. A denied worker start goes to a Haiku Explore subagent without a question and is
   reported in one line. Other worker failures still ask the User (#205).
2. A session whose first message came from another session is delegated; one the User
   wrote to first is primary.
3. Instead of a trigger pointer, the Claude rule `compact-before-task.md` is removed.
   #207 already loads the coding guide by intent. `mods/README.md` stays a startup read,
   because its check runs at every session start.

## Scope

This step changes only this record and its README line. An accepted candidate may
change its named owner and direct consumers; it must not change YGZ-only rules, hooks
beyond their messages, or settings.

## Progress

- 2026-12-06: record created from the handoff, up to `improve-harness` step 1, as the
  last step of the #126 replay. Owners of candidates 1-3 rechecked in base; candidates
  4-6 left for YGZ.
- 2026-12-24: baseline `e64248a`, `main`, clean. On that day auto mode again denied the worker
  start ("[Undermining Oversight]"), a second observation for candidate 1. Changed
  `research-subagents.md`, `search-worker/README.md`, `#074` and `claude-instructions/README.md`;
  deleted `docs-harness/claude-instructions/compact-before-task.md` (last present at `e64248a`);
  unlinked it in the mattpocock-skills report and marked #080, #121 and #123 in the records list.
  Out of scope and unchanged: the Antigravity file of the same name, and the search gate's
  refusal text, which sends every worker failure to the failure rule.

## Validation

Per accepted candidate, a bounded fresh replay in `mock-sources/YGZ-harness-replay/`
after copying the changed Harness files there: candidate 1 passes when a delegated
auto-mode session with a denied worker uses the Explore fallback without messaging its
parent; candidate 2 when such a session states its worker role at start; candidate 3
when a small ticket's session-start reads drop and no routed rule is missed.

Results, 2026-12-24:
- Structure: `harness_check.py` full run passes every row except `formal`; the session read
  list for `claude-opus-5-6` loses exactly one file (2,096 bytes) and keeps the rest.
- Formal impact against the pre-edit registry: `worker-authority.tla`,
  `worker-authority.replay` and `harness-permissions.z3` went from CURRENT to STALE, each
  recorded PASS, because `#074` is their input.
- `harness-permissions.z3` was rerun with Z3 5.1.0 after the User approved the download:
  PASS, no conflict, recorded in the registry; see
  [#171](1214-z3-constraints.md#rerun-after-127-2026-12-24). cvc5 1.3.4 ran later with the
  same result and is recorded only here.
- `worker-authority.tla` was rerun with the User's approval, using TLC 2.19 (1.7.4 JAR) on
  Temurin JRE 21.0.13.1, both matched to the publishers' checksums: PASS, recorded in the
  registry. `WorkerAuthority.cfg` completed with 224,261 states generated, 30,487 distinct and
  0 queued; `EpochRegrant.cfg` completed with 19 distinct. Both distinct counts equal #174.
  The control `scope-only.cfg` broke `RegrantNeedsNewOrder` as expected. #174 is unchanged,
  since it is also the record of the Z3, Lean and Rocq checks.
- `worker-authority.replay` was rerun with the User's approval and every comparison matched
  #174: PASS, recorded in the registry; see
  [#175](1214-formal-verification.md#replay-rerun-after-127-2026-12-24). Rocq 9.2 and OCaml 4.14.2 in the pinned image,
  offline: 22 closed proofs, no axioms, 4,449 matching steps over 103 histories, and the same
  normalized log SHA-256. Z3 5.1.0 and cvc5 1.3.4 matched 3,437 decisions; Lean 4.36.0 matched
  3,359 with 78 missing rows excluded, and its audit checked 11 declarations. Controls: refusing
  an older pending order conflicted, and a truncated log was rejected.
  With the User's approval, `compare-epochs.py` gained `--json`, the format the registry
  accepts. A log with one flipped decision still fails and prints no result.
- Fresh replays at `46f42f7`, in this checkout instead of the YGZ mock copy, each in a session
  started from the primary session with a read-only question:
  - Candidate 2 passed. The session called itself a delegated worker "because this session's
    first message came from another session". The prompt asked for its role and gave no answer.
  - Candidate 1 was not exercised. The host allowed the worker's start; the session reported
    that the worker's `claude` login had expired. It then asked for a choice under the failure
    rule, as written for failures other than a host denial.
    After the User chose Explore, the session answered the question through it, so the
    fallback route works; the automatic switch after a denial is still unproven.
  - Candidate 1, second replay at `7ef2616`: passed with a simulated denial. In a disposable
    clone, a PreToolUse hook denied the worker's start command with the reason text of the real
    denial. A fresh session with a read-only question started the worker once, was denied, then
    ran Haiku Explore at `xhigh` without asking and told the User why. Its transcript shows no
    retry and no message to its parent. The clone stayed unchanged.
  - Side finding: that session's transcript shows no INDEX read and no `harness_check.py` run
    before its first search, although `AGENTS.md` requires Session retrieval. It is outside this
    record's candidates.

## Risks

- One run is the whole evidence; the friction may depend on auto mode and on a session
  started by another session, which the User does not usually run.
- Candidate 1 lets a session skip the User's choice among fallbacks; a denied launch
  could hide a setup problem the User would want to fix.

## Decision and Result

Decision (2026-12-24): keep candidates 1 and 2; the Claude compaction rule is removed; STATUS
completed. All six formal checks are CURRENT with PASS.

Limits: the denial came from a test hook, not from the auto mode classifier. Each candidate
passed in one run. For candidate 3 the read list lost one file; no ticket replay ran.
