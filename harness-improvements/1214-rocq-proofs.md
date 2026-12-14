# Harness Improvement Resource

ID: #173_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Prove ledger updates in Rocq and compare extracted OCaml with SQLite
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- .agents/skills/rocq-proofs/SKILL.md
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/rocq-pilot/README.md
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/coq.md
- .agents/skills/tla-workflows/scripts/epoch.py
- harness-improvements/1214-lean-proofs.md
- R&D/formal-methods-skills-research/research_notes/Formal methods skills need a Harness pilot before adoption/PermissionEpoch.lean

## Objective

Prove the eight proposed ledger properties, refute seven broken variants
and compare the extracted receiver with Python and Lean. Adopt a guided
Rocq skill only if the pilot and its usability comparison support it.

## Purposes

- [x] Check both directions of the specification against a runnable implementation.
- [x] Show how updates interact across distinct orders and prevent duplicate results.
- [x] Make proof, audit, extraction and comparison accessible through short questions.

## Current State

The User selected the Coq/Rocq pilot on 2026-12-14. At
`E:/personal/base-harness-repo`, `main` was clean at `fe3c078`, two commits
ahead of origin/main. The last full check passed with 172 IDs and 37 skills.
No Rocq, Coq, opam or OCaml on PATH. Docker Desktop provides Linux amd64.
The prior Lean work covers the selected row and leaves lookup and updates
to other rows outside the proof.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/tla-workflows/scripts/epoch.py:89` — "                db.execute("UPDATE orders SET result=? WHERE id=?", (a.result, order_id))" — Prove that a successful submission changes just the intended order.

## Proposed Improvement

Follow [ODIN's Rocq method](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-rocq-proofs/SKILL.md)
at `8ce0e87`. Keep a local guide only for observed improvements in
verification, diagnosis or effort. If it duplicates ordinary use without
benefit, retain the research evidence alone. The skill would own its
workflow. The Python receiver remains the implementation owner.

## Scope

This record, its listing, a formal methods experiment in R&D, temporary
worker ledgers and, on success, a new skill with its Claude mirror.
No changes to existing skills, host configuration, live permissions or
the original receiver.

## Progress

2026-12-14. Used the [Rocq image](https://hub.docker.com/r/rocq/rocq-prover/)
by digest with networking disabled and only scratch mounted. Confirmed
rocq-core 9.2.0, rocq-stdlib 9.1.0, OCaml 4.14.2 and Python 3.11.2.
The [reproduction instructions](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/README.md>)
include the pinned digest and the exact Windows command.

Read the pinned ODIN skill in scratch. Implemented the independent
[membership specification](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/Specification.v>) and
[executable ledger](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/Implementation.v>).
The [proofs](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/Proofs.v>) connect the two under unique IDs.
The first-match implementation also handles inputs outside the invariant.
Completeness is claimed only where the invariant holds.

Kept proof construction, review and extraction as separate measurements.
After the controls and replay passed, added the [guided skill](../.agents/skills/rocq-proofs/SKILL.md),
[verification guide](../.agents/skills/rocq-proofs/references/proving.md)
and [verifier](../.agents/skills/rocq-proofs/scripts/verify.py). The
verifier makes a fresh build, checks selected claims and can gate OCaml
extraction on a closed assumption report. Mirrored the four skill files.

## Validation

### Model and controls

All eight claims passed. R01 soundness and R02 completeness imply
`submit_correct`. The corollary `accepted_iff` covers the observable
submission result. R03 preserves the ledger on denial. R04 isolates the
target update. R05 prevents a second acceptance. R06 proves equality
of final states for two independently valid orders with distinct keys
under fixed authority. R07 rejects a stale order after revoke and regrant.
R08 and `unique_history` preserve unique IDs for every finite run from
an empty ledger.

All 19 proof declarations ended with `Qed`. Each `Print Assumptions`
reported a closed context. The extracted function passed separately.
`rocq check -silent -o Proofs` reported no axioms, unsafe fixpoints,
assumed positivity or type-in-type dependencies. No admissions remain.

Modified one definition per scratch copy. Each variant broke the proof
suite. Rocq proved the indicated violating instance on each variant and
its negation on restoration. All restored proof checks passed. The
examples use active epoch 2, task, action and target 1. Orders 1 and 2
belong to workers 1 and 2. Order 3 belongs to worker 1 at epoch 1.

| Deliberate fault | Checked witness |
| --- | --- |
| Drop epoch equalities | The old order 3 succeeds. |
| Deny every request | A matching request for unused order 1 fails. |
| Write on refusal | Worker 2 receives a refusal for order 1 but result 9 appears. |
| Update every row of one worker | Recording 7 for order 1 also writes it to order 3. |
| Ignore an existing result | The receiver accepts 9 for order 1 after accepting 7. |
| Overwrite previous results on the next submission | Submitting 7 and 9 to distinct orders gives different states in opposite orders. |
| Drop the duplicate-ID guard | Issuing key 1 to worker 2 leaves two copies of key 1. |

### Runtime comparisons

Used standard [extraction](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/Extraction.v>) without
custom type mappings. The handwritten [adapter](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/adapter.ml>)
translates small natural codes and invokes the generated `step`.
The [comparison](<../R&D/formal-methods-skills-research/research_notes/Formal%20methods%20skills%20need%20a%20Harness%20pilot%20before%20adoption/rocq-pilot/replay.py>) executes the original
`epoch.main` on disposable databases and reads committed state on a new
SQLite connection after each step. UUID codes preserve equality.

- One reconstructed Lean history and 100 new histories yielded 4,428
  matching decisions and full snapshots. Of these, 2,916 operations
  succeeded and 1,512 were denied. The 50 pairs also gave identical
  states after reversing the two independent submissions.
- All 17 archived Lean observations matched. Executing the previous
  Lean model on each selected row agreed on 2,339 of 2,339 checks and
  submissions. The remaining 78 had no row to pass to Lean. Rocq and
  SQLite agreed on them. The common-row check reused the observed
  pre-state. It does not independently check lookup in Lean.
- Ran the published Docker recipe from scratch and compared it with
  the verifier's extracted program. The matched JSONL logs were byte
  identical, SHA-256 `cfeafedf9a2cc23854ed69be4de0a51798f36f0e3a2e5b8fc57ec2a0cc6c9188`.
- Separately, two fresh Codex workers supplied proof and program hashes.
  The coordinator checked them and submitted to a temporary ledger.
  Replayed all 20 commands other than initialization and status reads.
  The extracted program matched every decision and the final four rows.
  One result succeeded in epoch 1. The other failed during revocation,
  after regrant and when relabeled. Both new orders succeeded in epoch 2.
  The ledger ended closed with three accepted references.

### Matched sessions

Timed two independent workers on the same inputs. The second used
ODIN for proof work and the scratch verifier for review and export.
Both completed each phase without a correction after the first attempt.

| Operation | Ordinary tools | Guided | Result |
| --- | ---: | ---: | --- |
| Four fixed proof obligations | 24.99 s | 47.72 s | Both preserved all statements and closed every proof. |
| Review six standalone modules | 15.87 s | 18.96 s | Both accepted two and rejected four. |
| Compile, audit, extract and run a Boolean function | 11.13 s | 10.06 s | Both printed `0001` and emitted byte-identical OCaml. |

The ordinary proof procedure was faster here. The review helper made
the decision executable. All six review inputs compiled normally.
The helper stopped export for a missing theorem, a Boolean in place
of a proof, a transitive axiom and an admitted helper. Only the two
accepted files produced compiled OCaml. A single pair cannot establish
a general speed difference.

### Fresh guided run

A fresh Codex session simulated the bare invocation with seven choices.
The combined equivalence and comparison path asked about logs or a
disposable trial. Migration with no project prompted for its location.
A complete Boolean problem went directly to Rocq. The session proved
the two-flag equivalence, exposed a missing flag check with a concrete
counterexample, extracted OCaml and ran all four inputs. Reviewed the
source and reran the executable. Only two true flags yielded true.

Separately, compiling a small legacy `From Coq` import under Rocq 9.2
raised a deprecation warning. Its `From Stdlib` replacement preserved
the type and assumption report and removed the warning.

## Risks

- A circular specification proves very little. Separate declarative premises from executable code.
- An incomplete lemma can still compile. Check transitive assumptions per target.
- A model can differ from runtime behavior. Compare after every step and record all limits.
- A closed proof can concern a different statement. Check the printed type
  against the intended contract before using the result.

## Decision and Result

Keep the skill for repeatable audits and extraction. The central benefit
is blocking incomplete evidence before exporting code. Use the guide
selectively for ordinary proof writing. Findings, record and full Harness
checks passed. Reviewed the diff, links and both matching skill copies.

The proofs cover sequential transitions and assume one ledger per task.
They do not certify the extractor, adapter, Python implementation, UUID
generator, concurrent SQLite transactions or caller identity. No native
Windows toolchain, legacy Coq runtime, production migration, live question
widget or Claude host session was exercised. The Claude mirror was checked
by file comparison and by running its verifier in the pinned image.
