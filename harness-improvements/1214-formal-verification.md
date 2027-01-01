# Harness Improvement Resource

ID: #175_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Choose and combine formal verification methods through guided questions
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- harness-improvements/1214-permission-epoch-alignment.md
- .agents/skills/tla-workflows/SKILL.md
- .agents/skills/z3-constraints/SKILL.md
- .agents/skills/lean-proofs/SKILL.md
- .agents/skills/rocq-proofs/SKILL.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

Give the User one entry point to select and combine verification methods,
run the selected procedures and explain what their evidence establishes.

## Purposes

- [x] Start from the user's question without requiring knowledge of the four tools.
- [x] Share a scenario across selected skills and resolve any conflicting verdicts.

## Current State

The User requested phase 2 after committing [phase 1](1214-permission-epoch-alignment.md).
At `E:/personal/base-harness-repo`, `main` was clean at `f80a31d`, four
commits ahead of origin/main. The full check passed with 174 IDs and 38
mirrored skills. Each of the four skills has an opening question and
a working procedure. None selects across all four. Phase 1 compared
different views of the same grant history. One model could pass its own
checks while missing a permitted action.

Navigation 1, checks 0, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/z3-constraints/SKILL.md:2` — "description: Use Z3 to check a permission scenario, find conflicting Harness constraints, try a proposed rule change, or compare a modeled decision with agent behavior." — Offer one entry point when the User knows the decision to check but needs help choosing the method.

## Proposed Improvement

Route by claim and required evidence. Carry prior answers and the
selected inputs into each specialist's procedure. Preserve direct calls
to one skill. Keep the new entry point only if an independent session can
choose an appropriate subset, run it and distinguish its evidence limits.
Remove duplicated steps if a specialist already provides them.

## Scope

Create `formal-verification` in the two repository skill trees, this
record and its listing. Keep the four specialist skills, runtime,
startup, policies, host settings and later integration phases unchanged.

## Progress

2026-12-14. Inspected the four entry points and the phase 1 comparison
before creating the skill.

Created the [entry point](../.agents/skills/formal-verification/SKILL.md)
and UI metadata with skill-creator. Kept normal discovery enabled. The
seven choices start with the question the user wants answered. A
complete request goes straight to the relevant working steps.

The [coordination guide](../.agents/skills/formal-verification/references/coordination.md)
connects witnesses, traces, proof statements and observed state. It
also locates the base repository's optional Permission Epoch inputs.
Routed single-method questions about that pilot to the same reference.
Clarified that a conflict-free decision can still be uncovered.
Mirrored the three files under `.claude/skills/formal-verification/`.

## Validation

Both skill copies passed `quick_validate.py`. Checked the UI metadata,
the names and invocation settings of the four linked skills, their
relative paths, and the bytes of each mirrored file.

Fresh Codex sessions used the named skill with the checked-out sources.

- In a simulated conversation, a bare invocation returned one Vietnamese
  question with seven choices. Choice 7 prompted for one failure scenario.
  A late reply after ticket closure led to a TLA+ recommendation. The
  session distinguished closing a ticket from closing its task. A combined
  1+2 planning request selected Z3 and TLA+ without running either.
  For 6, it inspected the actual staged, unstaged and untracked scope
  and recommended ordinary checks for the instructions-only change.
- A bounded verification request named a logical decision and a sequence,
  without specifying tools. The session used Z3 5.1.0 and cvc5 1.3.4 on
  the pilot guards, then TLC 2.19. It matched the pre-issue facts to two
  reachable traces, with and without revocation. One worker, one target
  and two grants gave 215 distinct states and 19 in the constrained replay.
  Only issuance was possible before B, only denial for a duplicate.
  The old guard and a conflicting proposal both failed as expected.
  No worker dispatch or database run was needed.
- After the clarification, a fresh session used only Z3 with cvc5 for
  two single-decision requests. It selected `epoch-guards.json` for B
  and the default `permissions.json` for `edit_code`. With a live task
  and neither a review nor an implementation request, it reported the
  uncovered edit case without granting permission. For advice alone it
  recommended Lean for arbitrary finite grant histories and Rocq for
  algorithm equivalence and OCaml extraction. It ran neither proof tool.
- A fresh request for all four methods ran the
  [phase 1 comparison](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/epoch-alignment.md>) in scratch.
  TLC completed at 30,487 distinct states and 19 for the two regrant
  histories. The Lean audit checked 11 declarations. The Rocq kernel
  reported no axioms. Extracted OCaml matched Python and SQLite on all
  4,449 steps of 103 histories. The normalized log hash matched #174.
  Z3 and cvc5 matched 3,437 decisions. Lean matched 3,359 and skipped
  78 missing IDs. The session matched 17 of 17 comparable transitions
  from histories 101 and 102 against TLC. It excluded the two relabeled
  submissions and two completed-ID retries. Replaying all 21 steps via
  the CLI confirmed the rejection reasons and unchanged rows.

The coordinator independently checked the solver outcomes for #009 and
#058 with and without permission to write tests. Leaving that input free
gave both possible outcomes. A disposable stale source fingerprint gave
exit 2. With the original fingerprint, both solvers rejected a late A.
Compared that decision with the phase 1 scope-only control and history
102. At the first late submission, the control accepted A while SQLite
preserved both pending rows. The control omits the epoch check.

### Replay rerun after #127, 2026-12-24

#127 edited #074, which made the TLC check and this dependent stale. TLC was
rerun first and is recorded PASS. `compare-epochs.py` gained `--json`, the
result format the Registry accepts. Its comparison logic did not change.

- Rocq 9.2 and OCaml 4.14.2, pinned image, no network: 22 closed proofs, no
  axioms. OCaml and SQLite matched on 4,449 steps of 103 histories. The
  normalized log SHA-256 equals the one in #174.
- Z3 5.1.0 and cvc5 1.3.4 matched 3,437 decisions. Lean 4.36.0 matched 3,359
  and excluded 78 missing rows. Its audit checked 11 declarations.
- TLC 2.19 completed at 30,487 distinct states, and at 19 for the two regrant
  histories.
- Controls: `scope-only.cfg` broke `RegrantNeedsNewOrder`, and refusing an
  older pending order conflicted with fresh issuance.

The JSON covers only the log comparison. The operator reviewed the Rocq,
SQLite and TLC outputs separately. The limits above still apply.

## Risks

- Four separate menus can repeatedly request the same decision. Pass a
  complete claim and its answers into each selected procedure.
- A green check for a narrower claim can hide missing evidence. State
  the assumptions and compare decisions at the same step.

## Decision and Result

Keep the guided entry point. Four fresh sessions exercised advice, single
decisions, a bounded pair of methods and the full comparison. No complete
request restarted a specialist menu. Reviewed the solver outcomes, model
traces, proof reports, log hash, role of the controls, diff and new files.
Findings, record and full checks passed with 175 routed IDs and 39
mirrored skills. No changes to the four specialist skills or INDEX.

The conversations simulated user replies. The sessions read the skill
by name in Codex. Automatic discovery, a live question widget and Claude
execution remain untested. Both copies passed file and link checks.
