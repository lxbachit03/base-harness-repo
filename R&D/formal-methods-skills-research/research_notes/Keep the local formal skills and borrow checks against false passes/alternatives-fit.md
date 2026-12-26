# Formal-methods skill packages: alternatives and fit with this Harness

Measured on 2026-12-26 in this repository at `25ade21` and in the trial. Upstream facts: [product.md](product.md), [maturity.md](maturity.md). Trial: [trial.md](trial.md).

## Which package adds something beyond the local skills?

### Takeaway
The local skills already cover TLA+, Z3 with cvc5, Lean and Rocq. On the shared traps their scripts gave fewer false passes than the scripts of the outside packages. The outside packages add techniques, not a better base.

### Cited Findings
- **Baseline**: 4,470 tracked files, 28 of them `.tla`, `.lean`, `.v`, `.smt2` or `.cfg`; 67 skills. The local skills `formal-verification`, `tla-workflows`, `z3-constraints`, `lean-proofs`, `rocq-proofs` and `runtime-verification` have 34 files. With `blast-radius` their descriptions use 1,118 bytes per session.

| Package | Already covered by | What it adds |
|---|---|---|
| afv | `formal-verification`, registry | Mutation runner, reachability required for completion, baseline that reports a weakened property, sync from the commit the model was read at |
| younes | `tla-workflows` | Proofs with TLAPS for any number of steps; changed variables per trace step |
| tlaplus | `tla-workflows` | A mapping procedure from source code to a model; splitting an action to show a race |
| odin-formal | `formal-verification` for the choice of method | Short procedures for Dafny, Kani, Verus, CBMC, Frama-C, F*, Isabelle, Why3, Apalache, Alloy |
| Z3 skills | `z3-constraints` (adapted) | A run log; code analysis for the Z3 repository |
| lean4-skills | `lean-proofs` | A refutation gate, file baselines, cycle limits, editor-style tools through lean-lsp-mcp |
| leanprover | `lean-proofs` | Automatic reduction of a failing file |
| rocq-skills | `rocq-proofs` | The statement check in rocq-mcp |
| Coqtail-mcp | `rocq-proofs` | Live stepping in a proof |
| martinat | `formal-verification` | A fixed order for answering theory questions |

### Inferences
- Inference: the largest local gap is code-level checking (Kani, Dafny, CBMC). No current project of this repository uses Rust or C, so the gap has no user today.

### Gaps
- Product repositories were not surveyed for Rust, C or Lean code.

## Does it fit this repository?

### Takeaway
No package fits as a whole. The two packages with hooks have a guard that does nothing on this Windows machine, and afv needs Linux.

### Cited Findings

| Check | Finding |
|---|---|
| Overlap | Seven local skills cover the same methods. No name clash. |
| Write surface | lean4 and rocq add hooks to every session. afv edits production Rust files and may add a test and a documentation row. `autoprove` and `autoformalize` commit by default. Coqtail's link script writes `AGENTS.md` and `CLAUDE.md`. |
| Session retrieval | The hooks judge Bash commands only; none blocks the mandatory reads. The rocq hook blocks harmless commands that contain `push`. |
| Hosts | Claude Code: ten load. Codex: four plugins load. Antigravity: only afv has a valid manifest. OpenCode: plain skill folders. |
| Context load | 194 to 512 projected tokens per package; 5,044 for dev-skills, mostly unrelated skills. |
| Data and supply chain | No telemetry found. `uvx rocq-mcp` names a package that does not exist on PyPI. lean-lsp-mcp is installed without a version. afv pins and checks its downloads. |
| Windows | afv helpers import `fcntl`, which Windows Python does not have. Kani is Linux and macOS only. The lean4 and rocq guards pass every command here. Scripts of younes, lean4 and rocq break on Linux when cloned with Windows line endings. |
| License and governance | afv is GPL-3.0-only, so its code must not be copied here; ideas may be. rocq-skills has two conflicting licences. The others are MIT or Apache-2.0. Nearly every package depends on one person. |

### Inferences
- Inference: a guard that fails open and reports "ready" is worse than no guard, because the user relies on it.

### Gaps
- The packaged agents were never run by a real host session.

## What does outside evidence say?

### Takeaway
Skills that teach a formal language did not raise the number of bugs found in the only published comparison. Tying the model to the code did.

### Cited Findings
- **[Specular, arXiv 2607.25333](https://arxiv.org/abs/2607.25333)** (2026-12-12, authors' own figures, one model): on six projects a plain agent found 46 bugs with 19 false alarms, an agent with the tlaplus skills found 29 with 5 false alarms, and the Specular pipeline found 194.
- **This study**: four agents, one run each, all found the same three seeded defects by reading.
- **Phase 12 of the earlier study** in this folder: six agents all reached 2,354 of 2,354 cases; adding a solver review raised the median time from 86.3 to 167.7 seconds.

### Inferences
- Inference: use formal methods here for the scope of a guarantee and for a shortest failing sequence. Do not expect them to find more defects than a careful reading on small code.

### Gaps
- No comparison exists on a large or unfamiliar code base in this repository's own projects.
