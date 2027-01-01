# pstack 0.15.51: alternatives and fit with this Harness

Measured on 2026-12-26 in this repository at `25ade21` and in the trial copies. Upstream version and evidence: [product.md](product.md), [maturity.md](maturity.md), [trial.md](trial.md).

## Which parts already exist here?

### Takeaway
Seven of the 67 local skills came from the first round of these studies. They cover the checking methods. What pstack adds is a way to keep a check alive while the code changes, a reviewer that must prove each finding, and `statechart`.

### Cited Findings
- **Baseline**: 4,470 tracked files, 67 skills in two identical trees (`.agents/skills`, `.claude/skills`), model-visible descriptions 21,454 bytes in total. The seven local verification skills use 1,118 bytes of that.

| pstack part | Local owner | What pstack adds |
|---|---|---|
| blast-radius | `blast-radius` (adapted, MIT) | A review by several models |
| create-formal-verification-skill | `formal-verification`, `tla-workflows`, `z3-constraints`, `lean-proofs`, `rocq-proofs` | A project skill that records covered files and a sync commit; every check must fail on a broken copy |
| maintain-formal-verification-skill | Registry in `docs-harness/formal-verification/` (detects stale inputs by hash) | Four classes for each change: no effect, description stale, promise changed on purpose, promise maybe broken |
| create- and maintain-verification-skill | `runtime-verification`, `docs-harness/onboarding/` | A feature map with one recipe per user action, run once before hand-over |
| statechart | None | A diagram and the shortest failing path from a TLA+ model or a Lean proof |
| interrogate | `cross-review` | Each finding needs a command and its output, and the parent reruns it |
| correct | `harness-retro`, `improve-harness` | Mines the whole Git history; a new check must fail on a real past mistake |
| no-prose, reflect | `writing-for-agents`, `harness-retro` | A byte inventory and a pre-registered rule for deletion |
| teach, how, why | `explain-clearly`, `onboarding`, `visual-explainer` | Diagrams that grow one part at a time; "what the record does not answer" |
| sharpen | `prompt-leverage` | An outside check and a stop condition |
| poteto-mode and its playbooks | `ticket-solving`, `matt-diagnosing-bugs`, `sequence-execution-plan` | One router; it assumes commits and pull requests without asking |

### Inferences
- Inference: the two generator pairs and the local registry solve the same problem from two sides. The registry knows that an input changed; pstack says what to do next.

### Gaps
- `cross-review` was not run beside `interrogate` on the same change.

## Does it fit this repository?

### Takeaway
The checking parts fit. The router and the pull request playbooks do not fit without a rule change by the User.

### Cited Findings

| Check | Finding |
|---|---|
| Overlap | High for checking methods, none for `statechart`. One name clash: `blast-radius`. |
| Write surface | The router commits, pushes and opens pull requests; `setup-pstack` writes a rule for every project; `correct` and `no-prose` edit `AGENTS.md`. Each needs the User's authority here. |
| Session retrieval | No hook. Nothing blocks or reroutes the mandatory reads. |
| Hosts | Cursor and Claude Code. Codex, OpenCode and Antigravity are not documented, and Antigravity rejects one agent. |
| Context load | 836 bytes per session, plus 644 bytes after `setup-pstack`. |
| Data and supply chain | No telemetry found in the code. `statechart` downloads pinned tools with checksums on its first TLA+ run (Java has no checksum in the script), unless local Java and TLC are given. No Git tags: only a commit hash can be pinned. |
| Windows | `statechart` TLA+ works natively. Lean mode needs exactly Lean 4.34.1 on the path. `worktree-audit.sh` gives wrong rows for paths with spaces. |
| License and governance | MIT, one main author (173 of 179 commits). |

### Gaps
- Network behaviour was read from the code, not captured.

## What are the alternatives?

### Takeaway
No alternative offers the same upkeep cycle. The local skills already do as well at finding defects.

### Cited Findings
- **[obra/superpowers](https://github.com/obra/superpowers)**: a fixed test-first workflow, no formal methods. Its test rule conflicts with this repository's rule on unit tests. Not run in this study.
- **agent-formal-verify**: tested helpers for TLC, Lean and Kani under GPL-3.0. Compared in [trial.md](trial.md), section 2, and studied in the formal methods report.
- **Local skills as they are**: the same defects found in the comparison, and stronger evidence for the guarantees that hold. No step for a stale check beyond the registry.

### Gaps
- One run per arm on one small module. No measurement on a product repository.
