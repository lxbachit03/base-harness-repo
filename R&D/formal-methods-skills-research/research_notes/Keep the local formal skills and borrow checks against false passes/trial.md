# Formal-methods skill packages: full trial

Run on 2026-12-26 at the commits listed in [product.md](product.md). Main environment: an Ubuntu 24.04 container, plus a Debian container for Rocq and native Windows 11 for the hooks and scripts. Trial agents ran Sonnet 5.6. They followed each command file by hand: the containers had no signed-in Claude Code or Codex session, so no slash command and no packaged agent was executed by a host. This leaves the behaviour of those agents untested.

The coordinator reran the claims marked **rechecked**.

## 1. What was installed

| Group | Installed and working |
|---|---|
| Model checking | TLC 1.7.4 (2.19), Apalache 0.63.0, TLAPS 1.5.0, Alloy 6.2.0 |
| Solvers | Z3 5.1.0, cvc5 1.3.4, Alt-Ergo 2.6.5 |
| Provers | Lean 4.34.1, 4.36.0, 4.37.1 and 4.38.0-rc2 with Mathlib (7.8 GB), Rocq 9.2, Isabelle2025-2, F* 2026.12.20 |
| Code verifiers | Dafny 4.11.0, Verus 0.2026.12.20, Kani 0.68.0, CBMC 6.11.0, Frama-C 34.0, Why3 1.8.2 |
| MCP servers | lean-lsp-mcp 0.33.0, Coqtail-mcp 0.1.0, rocq-mcp 0.4.1 (from its GitHub source) |
| Not installed | Creusot 0.16.0: its installer needs a Why3 commit from `gitlab.inria.fr`, which returned a "Busy server" browser check instead of Git data. Not bypassed. |

Plugins in temporary host folders: ten packages in Claude Code (31 MB) and four in Codex (tla-workbenches, odin-formal, lean4, afv). Antigravity validates only afv; for the others it reports a Claude Code plugin that `plugin install` would convert. OpenCode reads plain skill folders. No name clash with this repository's 67 skills.

| Package | Always-on tokens (projected by `claude plugin details`) |
|---|---|
| tla-workbenches | 194 |
| afv | 194 |
| leanprover | 337 |
| rocq | 462 |
| odin-formal | 474 |
| coqtail | 478 |
| lean4 (plus 60 for lean4-contribute) | 512 |
| dev-skills (martinat) | 5,044 |

## 2. Controlled comparison on one task

Task: check a 120-line Python lease queue against six written guarantees, with three seeded defects. Four Sonnet 5.6 agents, one run each.

| Arm | Defects | First found by | Evidence for the three guarantees that hold | Tokens |
|---|---|---|---|---|
| No skill | 3 of 3 | Plain reading | Own induction script, 60,999 states of the real class | not compared |
| Local Harness skills | 3 of 3 | Plain reading | Lean proofs over every call history of one job, TLC, and a state set identical to the real class (13,109 states) | about 145,000 |
| afv | 3 of 3 | Plain reading | Bounded TLC, Lean model equal to production on 3,011 vectors, planted mutations caught | about 152,000 |
| pstack | 3 of 3 | Plain reading | Bounded TLC (7,795,267 states), state comparison with the class | not compared |

- No checker found a defect that reading had missed. The checkers gave the shortest failing sequence, and scope for the guarantees that hold.
- The score is at its ceiling and each arm ran once, so the arms cannot be ranked on finding defects.
- The one-job reduction in the Lean proof is argued by hand, not proved.
- Token figures come from the host's report after a resumed run and are not exact.

## 3. Same traps, outside packages and local scripts

Each trap is an input for which a correct tool must not say "fine".

| Trap | Outside package | Local script |
|---|---|---|
| Lean theorem, indented or with an attribute, that rests on a custom axiom | lean4-skills `check_axioms_inline.sh` skips it (**rechecked**: 2 of 5 declarations looked at) | `audit.py` rejects all three forms with "unexpected axioms" (**run here**) |
| Rocq theorem that rests on an `Admitted` lemma | rocq-skills `check_axioms.sh`: "Standard axioms only", exit 0 (**rechecked**) | `verify.py` lists the lemma as an axiom, exit 1 (**run here**) |
| SMT file with two questions | Z3 `solve.py` prints only the first answer | `run_smt.py` compares the answers in order, and reports `inconclusive` when the count differs (**run here**) |
| SMT file with an unknown symbol | Z3 `solve.py`: bare `error` | `run_smt.py`: exit 2 with the solver message (**run here**) |
| Unbounded maximum | Z3 `optimize.py`: `sat`, x = 0 as if optimal; its exit code is 0 (**rechecked**) | `run_smt.py` keeps the solver's `oo` in the output but only judges `sat` or `unsat` (**run here**) |
| C code with a finding | Z3 `static_analysis.py` always says none: it reads `.plist` files, but never asks `scan-build` for them (**rechecked in the code**) | No counterpart |
| TLA+ invariant false in the first state | younes `tlc_check.sh`: `error`, no counterexample | `tlc.py`: `violation`, exit 1 (**run here**) |
| TLA+ liveness failure with a loop | younes: the loop is missing from the trace summary | `tlc.py`: `violation`, exit 1, with the TLC trace (**run here**) |
| TLA+ model with no possible step, or with no property at all | younes: `pass` | `tlc.py`: `completed`, exit 0. It prints the state count (1 state) but gives no warning (**run here**). The guide asks the agent to check coverage by hand. |
| Apalache inductive recipe | odin-formal: passes for an invariant that is false at the start | No counterpart |
| Why3 `replay` with no saved session | odin-formal counts it as done: `0/0 (replay OK)` | No counterpart |
| TLAPS proof with an `OMITTED` step | younes: `pass`; its counts stay at zero even after 31 proved obligations | No counterpart |

## 4. agent-formal-verify (afv)

All of it ran in the Linux container. It had the strictest checks of the ten packages.

| Feature | Result |
|---|---|
| `setup.sh` for TLA+, Lean, Rust | Ready in 1 to 3 s with the tools in place; a missing tool exits 3 with the remedy. |
| TLC matrix, also with everystate | 6 of 6 runs and 5 of 5 reachability checks on the bundled queue. It fails an action that never fires, an empty search and an unsafe symmetry. Plain TLC accepts all three. |
| Mutations | 18 of 18 caught on the bundled model. It names a missed mutation and a property that has never been seen to fail. |
| This repository's `WorkerAuthority.tla` | Accepted with a small matrix file. Hand-written mutations: 10 of 10 caught after three were added. The automatic explorer left **36 of 120 small edits uncaught**, for example removing `ChangeScope(t)` from `Next`. Some are expected, because the model switches modes. |
| Lean checks | A changed statement, `sorry`, a new axiom, `native_decide` and a wrong witness each fail with a named cause. |
| Kani | An unreachable check fails although Kani itself says SUCCESSFUL. The printed test reproduced the panic. |
| Baseline, contract, trace check, step comparison, sync | Each gave the right verdict on a good and a bad case. |
| Refute and search for Lean | Work for natural numbers only; 2 to 2.5 minutes per case. |
| **`complete.py`** | **Printed `COMPLETE` for wrong code** (code fault **rechecked**): `split_budget(10**17-1, [1])` returns one more than the total. The Lean model divides exactly and says so in its notes, but completion does not require a comparison between model and code. A hand-made comparison found 64 of 1,000 inputs that differ. |
| Other false passes | A wrong `file:line` in the notes; a deleted record of frozen statements; a commit hash in the label of an unrelated mutation. |
| Native Windows | All 12 helpers tried stop with `No module named 'fcntl'` and exit 1, which the package's own table reads as "check failed". |
| OpenCode 2.6.7 | Both skills load. Its skill named `setup` disappears without a warning when another skill has that name. |
| Full agent run, reviewer, rule test | Not run: they need a signed-in host session. |

## 5. TLA+

| Feature | Status | Result |
|---|---|---|
| younes tla-check | ran | Good run folders: input hashes, status, JSON counterexample, changed variables per step. WorkerAuthority 30,487 states, the weakened copy fails as expected. Weak points in section 3. |
| younes tla-proof | ran | TLAPS proved that a regrant needs a new order for any number of steps (31 obligations, 4 s). This repository had that result only from TLC within bounds, and from Lean and Rocq. |
| younes own tests | ran | Both pass, although the proof counts are wrong. |
| tlaplus from-source | ran | From the Python file to a model: TLC found the regrant defect, and an `ack` accepted after a revoke. Both were reproduced on the real code. |
| tlaplus split-action | ran | Splitting check and commit exposed a race. The template itself applies the update twice. |
| tlaplus add-variable | ran | Same state count before and after. |
| tlaplus tool steps | not run | They name MCP tools that only the VS Code extension provides. |
| odin Apalache and Alloy | ran | Both agree with TLC on the small model. The skill is wrong that Alloy needs NuSMV for a bounded temporal check. |
| odin Quint | not run | Quint was not on the install list. |

## 6. Solvers and code verifiers

| Feature | Status | Result |
|---|---|---|
| odin smt | ran | Z3 and cvc5 agree. The exit codes in the skill are wrong. |
| odin deductive (Dafny, Why3) | ran | Dafny: 10 verified. Why3: 2 goals valid. |
| odin rust (Kani, Verus) | ran | Kani found the float defect in the split function and printed a failing test. Verus: 3 verified, 1 planted error shown. |
| odin rust (Creusot) | not run | See section 1. |
| odin bounded C (CBMC, Frama-C) | ran | CBMC caught the planted fault and an unwinding limit set too low. Frama-C: 34 of 34. |
| odin F* | ran after porting | The pinned version is older than the current release; the syntax and the extraction step changed. |
| odin Isabelle | ran | The skill says that a batch build only warns about `sorry`. The build in fact fails. |
| odin Lean, Rocq | ran | As described. |
| Z3 solve, prove, explain, simplify, encode, benchmark, z3db | ran | Also on Windows. Negative values are cut to `(- 1`. `prove` exits 0 for an invalid claim. |
| Z3 optimize, static-analysis | ran, wrong result | See section 3. |
| Z3 memory-safety | ran | Finds an overflow with CMake 3.30 or later. Says clean when the test program crashes. |
| Z3 agentic-workflows skills | not run | They maintain the Z3 repository's own GitHub workflows. |

## 7. Lean

| Feature | Status | Result |
|---|---|---|
| lean4 commands: draft, prove, disprove, review, golf, refactor, formalize, autoformalize, autoprove, checkpoint, learn, diagnose | ran by hand | A new lemma was proved: an order issued before a regrant is never current again. `disprove` counts only after a checked negation and an axiom list. |
| `autoprove` default commit | ran in a throwaway repository | Its commit swept in a file that the user had staged earlier. |
| Session, prompt and command hooks, Linux | ran | Blocks `reset --hard`, `clean -f` and force push. |
| Same hooks, native Windows | failed silently | `git reset --hard` passes with exit 0 (**rechecked**). The machine has no `jq`, and `python3` is the Microsoft Store placeholder. The start hook still says "ready". With a working `python3` the blocks return. |
| Same hooks from a Windows checkout, on Linux | failed | Windows line endings: exit 127, which does not block. |
| `--persist` run store | ran on Linux | Refuses Windows by design. |
| Helper scripts | ran | `solver_cascade` prints failures it never ran; `try_exact_at_step` crashes on the last line; the axiom scan leaves edits in the source after a hard kill. |
| lean-lsp-mcp | ran | 21 of 22 tools called; goals, diagnostics, `multi_attempt` and `verify` work. Online search timed out or had no DNS in the container. |
| Four agents | roles acted by hand | Need a host session. |
| lean4-contribute | drafts only | Its commands open public issues; nothing was sent. |
| leanprover lean-proof, lean-mwe, mathlib-build | ran | `lean-minimizer`, which lean-mwe names, cut a failing file automatically in 28 s. |
| leanprover lean-bisect | failed | GitHub rate limit without a token. |
| leanprover lean-setup | not run | Needs a build of Lean itself. |
| leanprover lean-pr, mathlib-pr, mathlib-review, nightly-testing | answered from text | They serve contributions to Lean and Mathlib. |

## 8. Rocq

| Feature | Status | Result |
|---|---|---|
| rocq-mcp as documented (`uvx rocq-mcp`) | failed: no such package | PyPI has no `rocq-mcp`, and the linked GitHub repository is 404. The command was never run: anyone could register that name. |
| rocq-mcp from `LLM4Rocq/rocq-mcp` 0.4.1 | ran | Needs OCaml 5.3. **`rocq_verify` was the best part of the group**: it rejects an unfinished proof, a new axiom and a changed statement. |
| rocq plugin: 11 commands, 4 agents | ran by hand | On Rocq 9.2 the steps that call `coqc` fail. `autoprove` and `autoformalize` commit by default. The documented stash step also took an unrelated edit. |
| rocq hooks | ran | Same silent pass on Windows as the Lean package; also blocks harmless commands that contain the word `push`. |
| `autoprove` loop, deep modes, `doctor cleanup` | not run | They need a host session. |
| Coqtail-mcp | ran | Live stepping, goals at any line, time limit per sentence. Stepping to the end reports success for a proof without `Qed`; `Compute` reports success after Rocq refused it. Installs only in editable mode. |

## 9. martinat/dev-skills

The formal-methods skill answered three questions with a fixed order and a statement of confidence. Its agent has no tool that can run a solver. One operator in its reference does not exist in TLAPS (`IsabelleM`). The separate agent run needs a host session. The other 17 skills in the plugin have nothing to do with formal methods and were not judged.
