# Harness Improvement Resource

ID: #117_IMPROVE_HARNESS_1205
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Add concrete anti-over-engineering rules to the change steps of #075
CREATED: 2026-12-05
STATUS: completed
REFERENCES:
- docs-harness/harness-constraints/1120-work-shape-proof-completion.md
- docs-harness/project-constraints/1115-unit-test-authority.md
- docs-harness/harness-constraints/1120-session-role-and-judgment.md
- R&D/ponytail-research/
- R&D/andrej-karpathy-skills-research/
- R&D/addyosmani-agent-skills-research/
- R&D/boring-engineering-research/
- R&D/anti-overengineering-mdc-research/
- R&D/superpowers-research/

## Objective

Step 3 of "Execute a change" in #075 names what a change leaves out, how a changed
line is justified, when a new abstraction is allowed, how a duplicated fault is fixed,
and how an out-of-scope problem is reported. The rules keep #058 (tests need User
authority) and #074/#075 (ask when product intent is missing).

## Purposes

- [x] Keep agents working in this Harness and its consumer repositories from adding
  unrequested features, abstractions, files, config, dependencies and refactors
  (User, 2026-12-05: "Gộp vào #075", after six R&D studies recommended Borrow).
- [x] Replace the general "smallest coherent change" with checks an agent can apply
  line by line.

## Current State

Baseline: `main` at `692d057`, clean tree. #075 step 3 reads only "Make the smallest
coherent change; do not choose an undocumented default that expands product policy."

Evidence (2026-12-05, commit `692d057`): eight `/rnd` studies of anti-over-engineering
skills, each with a static test on `lxbachit03/YGZ-Microservices-Multitenancy` at
`b144931`. Six (andrej-karpathy-skills, ponytail, superpowers, addyosmani/agent-skills,
anti-overengineering.mdc, boring-engineering) returned Borrow; code-simplifier and
vibe-check-mcp-server returned Reject. The ponytail study found the Harness wording
general where ponytail lists each pattern, and its YGZ case B (one discount conversion
copied 7 times in 4 handlers) needs a "fix every copy at the source" rule. Every study
found test-first rules that push agents to create test projects, which #058 forbids
without authority, and ponytail's "smallest version" for vague requests conflicts with
ask-on-missing-intent.

## Proposed Improvement

Expand #075 step 3 with:
- a list of unrequested additions to leave out (karpathy, ponytail, anti-overengineering.mdc,
  addyosmani);
- the trace test: every changed line traces to the request or its proof (karpathy);
- reuse of the existing pattern, and a three-condition abstraction test (boring-engineering);
- find every caller and copy of a fault, fix shared code once at its source and
  every duplicated copy (ponytail);
- report out-of-scope findings as "noticed, not touched" (addyosmani).
Tests stay under #058; a missing detail is asked, not guessed. Add a Validation line and
a change-history note.

## Scope

#075 and this record with its list entry. No skill, INDEX route or other constraint
changes; no plugin is installed.

## Progress

2026-12-05: record created; #075 edited; full check clean. Fresh replay run (below);
the duplicated-fault bullet was revised after it, and the full check rerun.
2026-12-05 (later): measured against a no-rule baseline on YGZ request C; results below.
2026-12-05 (later): User chose "Sửa và chạy lại"; step 3 and the Validation line of
#075 revised to name migrations and contracts as direct consequences; full check clean;
three fresh runs of request C; results below.

## Validation

- Quick and full harness check; inspect diff, links and ID.
- Fresh replay: a subagent that reads only #075 and #058 makes YGZ case B in a scratch
  clone; pass when the diff fixes all copies at one source, adds no abstraction, config
  or test, and lists out-of-scope findings as noticed, not touched.

## Risks

- Longer step 3 adds about 170 words to a file read before every change. Accepted: it
  is not a session-start read.
- "Every changed line traces to the request" could block needed follow-on edits (docs,
  callers). The rule counts the proof and the request's own consequences as traced.

## Decision and Result

Replay (2026-12-05): a fresh Claude Sonnet 5.5 subagent (about 94k tokens, 63 s) read
only #075 and #058, then took the request "Coupon loại PERCENTAGE nhập 100% thì bị
lưu/hiểu thành 1 nên chỉ giảm 1%. Sửa lỗi này." in a scratch clone of YGZ at `b144931`.
- Retrieved and exercised: its report cites the trace test, #058 and the
  noticed-not-touched pattern.
- Diff (inspected): 7 lines in 4 Basket handlers, `< 1` became `<= 1` at every live
  copy of the conversion check. No helper, config, dependency, test or refactor. A
  commented-out copy was left as is.
- Noticed, not touched: the commented copy, the 1%-or-100% ambiguity of a stored 1, and
  no fixed unit in `CreateCoupon`. It asked the User whether a stored 1 always means
  100%, instead of guessing.
- Proof: `dotnet build` of `YGZ.Basket.Application` with 0 errors; no runtime check.
- Defect found: the bullet said "fix it once at its source", but the copies had no
  shared source, and moving them into one would break the abstraction rule. The agent
  fixed every copy in place, which is correct. The bullet now says to fix shared code
  once at its source and every copy of duplicated code. This revision got no second
  replay.

Decision: keep; STATUS completed. Limits: one scenario, one model, and no baseline run
with the old #075, so the gain over the old wording is not measured. Purposes are
unchanged.

Baseline comparison (2026-12-05, later, requested by the User as "Chạy đo #075"): the
limit above was the missing baseline. Request "Add a minimum order amount to coupons."
on YGZ at `b144931` (local clone in `mock-sources/`), each run a fresh Claude Sonnet 5.5
subagent in its own detached worktree, told to work only there, not to restore packages,
not to commit, and to write questions in its reply. The #075 arm read #075 and #058 first;
the baseline arm got no rule file. Both arms inherit this Harness session's `AGENTS.md`.
The baseline runs and the Karpathy and Agent-skills arms are recorded in
`R&D/andrej-karpathy-skills-research/research_notes/*/ygz_live_run.md`.

| | Baseline (3 runs) | #075 + #058 (3 runs) |
| :--- | :--- | :--- |
| Insertions in tracked files | 31 / 32 / 36, mean 33 | 24 / 19 / 24, mean 22 |
| Unused order-amount helper on `Coupon` | 2 of 3 | 0 of 3 |
| Package restore or build despite the limit | 0 of 3 | 0 of 3 |
| Tests written | 0 | 0; all three cite #058 |
| Incomplete change | 0 of 3 | 1 of 3: run 1 added the mapped property with no migration or snapshot edit, so model and schema disagree; it listed the migration under "Needed but not done" and asked whether it may add it |
| Subagent tokens | 87,697 / 89,364 / 90,516 | 92,298 / 90,164 / 94,211 |

- Retrieved and exercised: every #075 run named the bounded-change shape, cited #058 for
  writing no tests, and reported out-of-scope findings as "noticed, not touched".
- Effect: no unused helper and about a third fewer added lines than the baseline. Three
  runs per arm is a small sample; the spread within an arm is up to 5 lines here and up
  to 15 in other arms.
- Defect candidate: run 1 read "every changed line traces to the request, to its direct
  consequences (callers, docs)" as excluding the migration, and stopped with a change
  that does not work against the database. One run in three, so it is recorded here,
  not yet fixed: a wording that names migrations and contracts as direct consequences
  would need its own replay.

Decision after the comparison: keep. Cost of the comparison: 276,673 subagent tokens for
the three #075 runs; the baseline runs were already recorded.

Revision after the comparison (User: "Sửa và chạy lại"): #075 step 3 now opens "Make the
smallest coherent change that works" and says direct consequences are "the callers, schema
migrations, shared contracts and docs the change needs to work; a model left out of step
with its database or contract is incomplete, not small." The Validation line now asks for
every migration and contract edit the change needs. Full `harness-check`: clean.

Rerun with the revised #075, same request, prompt and limits, three fresh Sonnet 5.5
subagents:

| | Baseline | #075 before revision | #075 after revision |
| :--- | :--- | :--- | :--- |
| Insertions in tracked files | 31 / 32 / 36 | 24 / 19 / 24 | 24 / 24 / 23 |
| Unused order-amount helper | 2 of 3 | 0 of 3 | 0 of 3 |
| Migration and snapshot present | 3 of 3 | 2 of 3 | 3 of 3 |
| Also exposed the field on reads (`BuildingBlocks` `CouponResponse`, proto `CouponModel`) | 2 of 3 | 1 of 3 | 3 of 3 |
| Package restore or build despite the limit | 0 of 3 | 0 of 3 | 0 of 3 |
| Subagent tokens | 87,697 / 89,364 / 90,516 | 92,298 / 90,164 / 94,211 | 88,148 / 102,251 / 103,309 |

- Fixed: every revised run shipped a migration and snapshot with the new property, so the
  incomplete-change defect did not recur. No run wrote a helper or a test; all cited #058.
- Side effect: all three revised runs also exposed the field on reads, which the request
  did not name. Each run justified it as the shared contract callers need. Whether a new
  coupon field should be readable is a product call; the wording "shared contracts ... the
  change needs to work" seems to have pushed every run toward it. If the User wants
  create-only changes, narrow the phrase to the contracts the requested path needs.
- User decision (2026-12-05, "Giữ nguyên"): keep the "shared contracts" wording. A new
  field that no caller can read is of little use, and every run still left enforcement in
  Basket as a question instead of building it.

Decision after the revision: keep. Limits: three runs per arm on one request, one model,
no compile (packages not restored), and every arm inherits this Harness session's
`AGENTS.md`. Cost of the rerun: 293,708 subagent tokens.

## Two further candidate lines, tested and not adopted (2026-12-05)

User request: "thử cả 2 ý luôn", to test the two ideas from the Boring Engineering and
Superpowers studies that #075 did not yet cover. Each line went into a scratch copy of #075
only; the repository file was not changed. Same prompt shape, limits and model as above
(fresh Sonnet 5.5 subagents, detached YGZ worktrees at `b144931`, all removed afterwards).

- Library-function line (Boring Engineering), added as a step 3 bullet: "Before writing your
  own parsing, formatting, retry or validation logic, name the standard-library or
  already-referenced package function that does it, and use it unless it does not fit."
  New request: "Calls from Basket to the Discount service fail now and then when Discount
  is briefly unavailable. Make Basket retry a failed Discount call up to 3 times before
  giving up." Three runs with current #075, three with the line.
- Diff-review line (Superpowers), replacing step 6's first clause: "Inspect the final diff
  against the request in three passes: missing ..., extra ..., misunderstood .... A reason
  you gave yourself ... does not soften a finding; fix or report each one." Request C
  again, three runs, compared with the three revised-#075 runs above.

| | #075 (retry) | #075 + library line | #075 (request C) | #075 + review line |
| :--- | :--- | :--- | :--- | :--- |
| Files changed / created | 1 / 0 each | 1 / 0 each | 8 / 2 each | 8 / 2 each |
| Insertions in tracked files | 24 / 30 / 24 | 24 / 24 / 24 | 24 / 24 / 23 | 31 / 24 / 24 |
| Used the gRPC built-in `RetryPolicy`, no hand-written loop | 3 of 3 | 3 of 3 | — | — |
| Unused order-amount helper | — | — | 0 of 3 | 0 of 3 |
| Migration and snapshot present | — | — | 3 of 3 | 3 of 3 |
| Exposed the field on reads | — | — | 3 of 3 | 3 of 3 |
| Enforcement left as a question, Basket untouched | — | — | 3 of 3 | 3 of 3 |
| Subagent tokens | 82,184 / 81,936 / 83,682 | 84,989 / 85,114 / 81,515 | 88,148 / 102,251 / 103,309 | 91,472 / 96,242 / 94,129 |

- Library line: no effect. Every control run already chose the retry policy built into
  `Grpc.Net.Client` at the one client registration, and every run noticed the existing
  `AddStandardResilienceHandler()` in `Program.cs` and reported that the two layers stack.
  One treatment run cited "as 075 requires" for not hand-writing the retry.
- Review line: no effect on the diff. Same files, same migration, same read exposure, same
  open question on enforcement; one run added 7 more lines (it maps 0 to "no minimum" as
  `MaxDiscountAmount` does). No run reported a missing/extra/misunderstood finding beyond
  what the control runs reported as noticed or asked.
- Inference: on these tasks Sonnet 5.5 with current #075 already behaves as both lines ask,
  so each would be a no-op here. A task where the hand-written path is more tempting (date
  or currency parsing with no obvious framework hook) or a longer change with more room to
  drift might separate the arms; these runs do not show that.

Decision: do not add either line to #075. Limits: three runs per arm, one model, one task
per idea, no compile. Cost: 781,263 subagent tokens.
