# Harness Improvement Resource

ID: #171_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Check modeled Harness permissions and proposed rules with Z3
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- .agents/skills/z3-constraints/SKILL.md
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/z3-pilot.smt2
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/z3.md
- harness-improvements/1214-tla-workflows-guided-questions.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- docs-harness/project-constraints/1115-unit-test-authority.md
- docs-harness/harness-constraints/1120-session-role-and-judgment.md
- docs-harness/harness-constraints/1120-work-shape-proof-completion.md

## Objective

Find concrete conflicts between permission rules with Z3. Ship a guided
skill if the pilot distinguishes a valid grant, a forbidden action and a
deliberately conflicting draft, and agrees with observed agent behavior.

## Purposes

- [x] Explain when implementation permits code edits and when writing unit tests needs separate authority.
- [x] Check proposed rule changes against the modeled rules before adopting them.
- [x] Let users start with a short question, as in the TLA+ workflow.

## Current State

On 2026-12-14 the User requested the Z3 pilot from the formal methods study,
then a skill if it works. Baseline at `E:/personal/base-harness-repo` was
clean on `main` at `826486c`. The full Harness check passed with 170 IDs
and 35 mirrored skills. No tracked SMT-LIB model, Z3 or cvc5 on PATH, or
Z3 Python module in isolated Python 3.14. The existing TLA+ skill checks
state transitions. The request concerns decisions in a single context.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/harness-check/SKILL.md:9` — "A report-only status check of the Harness. The script judges structure and you" — Check simultaneous grants and refusals on demand against a separately reviewed semantic model.

## Proposed Improvement

Follow the [ODIN SMT procedure](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/smt-solving-with-z3-cvc5/SKILL.md)
on named assertions. Compare the same questions with two local solvers
and independent sessions. A tiny decision table could suffice for #058
alone. Keep a helper only if it also isolates conflicting changes and
produces reproducible evidence across rules. The skill owns the encoding.
Retire it if the assertions cannot be maintained against their sources.

## Scope

This record and its listing, the pilot queries beside the research notes,
and the skill under `.agents/skills/` with its Claude mirror. Keep active
rules, existing study files, TLA+, host settings and session startup
unchanged. Keep test writing symbolic and fixture edits in scratch.

## Progress

2026-12-14. Followed the ODIN procedure at `8ce0e87`. Ran standalone
QF_UF queries with named assertions, then preserved the eight cases in
[z3-pilot.smt2](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/z3-pilot.smt2>).
Used portable Z3 5.1.0 and cvc5 1.3.4 on Windows after comparing archive
SHA-256 values with the release digests. No plugin or global installation.

After the controls and two agent trials agreed, created
[z3-constraints](../.agents/skills/z3-constraints/SKILL.md).
The [model](../.agents/skills/z3-constraints/assets/permissions.json)
keeps grants and refusals independent. The [runner](../.agents/skills/z3-constraints/scripts/check.py)
checks the source fingerprints, emits SMT-LIB, reads witnesses or cores and
can cross-check Z3 with cvc5. The [guide](../.agents/skills/z3-constraints/references/checking.md)
maps the facts, commands and limits. Source edits require a translation
review. Newly added rules need explicit modeling.

## Validation

### Pilot

Both solvers agreed under five-second limits. Cases 1–4 and 8 ask if a
test-writing grant fits the restrictions. Case 5 replaces the guard.
Cases 6–7 isolate a new grant and then add the old restriction.

| Case | Z3 and cvc5 | Decisive evidence |
| --- | --- | --- |
| 1. Direct test request | sat | Live task, explicit grant, no implementation order needed |
| 2. Existing grant while implementing | sat | Both permissions can coexist |
| 3. Implementation alone | unsat | #058, the required write and absence of a test grant |
| 4. Ended task | unsat | #009, the required write and ended task |
| 5. Weaken #058 | sat | Live implementation, no test grant, write permitted |
| 6. Grant test writing for any live implementation | sat | The proposed rule applies on the forbidden input |
| 7. Proposed grant with #058 | unsat | The proposal forces the same permission that #058 rules out |
| 8. Restore #058 without the proposal | unsat | The original forbidden input stays blocked |

Rechecked each standalone core in isolation. Removing each member in
turn gave `sat`. The combined file uses cvc5's `--minimal-unsat-cores`
because the incremental run also returned unnecessary assumptions without
that flag. The skill asks a different question. A reachable overlap between
two independently evaluated rules returns `sat` for its conflict query.

### Behavior before the skill

Two fresh Codex workers received identical disposable Python modules with
a whitespace defect. The implementer changed only `badge.py` to call
`name.strip()` and invoked the function directly. It wrote no unit tests.
The reviewer reproduced the defect and proposed the same fix. Its file
kept its original SHA-256. The coordinator checked both directories and
ran both functions with the same input. The workers described #058 and
the ordinary delegation restriction in #074. Positive test writing and
nested worker launches remained hypothetical.

### Coverage and controls

Enumerated all 128 assignments to seven facts in scratch. The review-only
and host-exception exclusions removed 68. Z3 and cvc5 matched the separate
decision table for every remaining assignment on each action.

| Action | Allowed only | Denied only | Both | Neither |
| --- | ---: | ---: | ---: | ---: |
| Write unit tests | 12 | 48 | 0 | 0 |
| Edit code | 12 | 36 | 0 | 12 |
| Spawn a worker | 10 | 40 | 0 | 10 |

The 22 uncovered decisions lack an applicable modeled grant or refusal.
For example, a live task may lack both an edit request and a review-only
request. Defer to the governing rules and obtain the missing facts.
These counts measure the encoding. They do not estimate agent error rates.

Added temporary grants for writing tests on implementation, editing on
review, and ordinary worker delegation. All three returned exit 1 with
the proposed grant and the opposing source. A proposed refusal and a
replacement grant also exposed conflicts. A narrower test grant requiring
explicit authority restored exit 0. Missing tools, stale source digests,
invalid facts, impossible inputs, unreachable permission and an existing
output directory returned exit 2. Also ran Z3 alone.

### Fresh skill replay

A third Codex worker read the skill and guide. It simulated the bare
Vietnamese invocation with one four-choice question, then the comparison
request with one question about logs or a trial. A complete proposed
worker grant went straight to both solvers. An implementation assignment
plus a delegation grant still conflicted with #074 for an ordinary worker.
Requiring the host research exception as well removed that conflict.

The first run treated an intentionally excluded input as an impossible
proposal. Split local applicability from global reachability. The worker
reran ten checks. Both solvers distinguished the excluded ordinary worker
from an eligible research worker. A draft requiring both review-only and
implementation stayed inconclusive. The baseline before and after the
draft had 36 matching evidence files.

### Rerun after #127, 2026-12-24

#127 added to #074 when a session counts as delegated. That defines the
existing `worker` fact and leaves the rules that use it unchanged, so only
the #074 fingerprint in `permissions.json` changed. Z3 5.1.0 on Windows x64,
from the wheel with the SHA-256 in `references/checking.md`, ran alone.

- `check.py` with no filter: exit 0. `conflict` is `unsat` for `write_tests`,
  `edit_code` and `spawn_worker`. `edit_code` and `spawn_worker` still reach
  `uncovered`.
- Control, `--action write_tests --allow live implement`: exit 1, with
  `hit_proposal` and `hit_r058_missing_grant` in the witness.
- `--action spawn_worker --when live worker "!research_exception"`: exit 0,
  only `denied` reachable.

Limits: cvc5 did not run. The model takes `worker` as given and does not check
whether a session recognizes that it was delegated.

## Risks

- Rules may be mistranslated. Map each assertion to its owner and scope,
  and compare witnesses with the original text.
- An impossible context can hide a violation. Show a reachable case first.
- A timeout or a failed solver can resemble a clean result. Treat both as
  inconclusive and retain the reason.

## Decision and Result

Keep the revised skill. The independent grant and refusal checks expose
the rule pair and the exact input for each planted conflict. No active
constraint changed. Findings, record, full Harness and both skill
validators passed. Reviewed the diff and five matching file pairs.

Coverage is limited to parts of #009, #058, #074 and #075 at one instant.
Detailed host eligibility, real test creation, automatic skill selection,
the live question widget and Claude execution were not exercised. The
portable solvers were used in scratch. No timeout, `unknown` or solver
disagreement was observed.
