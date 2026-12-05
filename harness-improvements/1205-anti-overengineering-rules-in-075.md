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
