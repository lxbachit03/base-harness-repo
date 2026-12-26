# Ten formal-methods skill packages: what they ship, how they work, what they write

Read on 2026-12-26 from source only, at the pinned commits. Nothing was installed or run. Main sources, by short name: [afv](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md) 0.5.5, [lean4](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/README.md) 4.12.0, [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md) 0.1.0, [odin](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md) 2.1.5, [younes](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/README.md) 0.1.8, [tlaplus](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/README.md), [z3](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/README.md), [leanprover](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md) 0.1.0, [martinat](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/README.md), [coqtail](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md) 0.1.0. Every figure below was read on that date. Byte counts were measured in the clones. "Description bytes" means the UTF-8 length of the frontmatter `description` value, without names or host wrapping.

## 1. What does each package ship, need, write and load?

### Takeaway
Two packages install hooks: lean4-skills and rocq-skills. One ships an MCP server: Coqtail-mcp. agent-formal-verify (afv) has the most checking code and no hooks. The other six are mostly instructions; tla-workbenches and the Z3 skills add runner scripts. Per-session text is small everywhere: 393 to 1,952 description bytes per package.

### Cited Findings

| Package | Skills / commands / agents | Hooks, MCP, scripts | Description bytes that can enter each session | Licence |
| --- | --- | --- | --- | --- |
| afv | 2 / 0 / 0 | No hooks, no MCP; 30+ helper scripts | 714 (524 + 190) | GPL-3.0-only |
| lean4 | 1 / 12 / 4 | 3 hooks; 21 `bin` wrappers; optional external MCP | 1,804 (493 skill + 642 commands + 669 agents); `lean4-contribute` adds 148 | MIT |
| rocq | 1 / 11 / 4 | 2 hooks; 6 scripts; external rocq-mcp | 1,632 (421 + 590 + 621) | Conflicting: `LICENSE` is Apache-2.0, README says MIT |
| odin | 9 / 0 / 0 | None | 393 in Claude Code (2 of 9 skills); 1,551 on a host that ignores the flag | Apache-2.0 at repo root |
| younes (tla-workbenches) | 2 / 0 / 0 | 3 runner scripts | 724 | MIT |
| tlaplus | 3 / 0 / 0 | None | 990 | MIT |
| z3 | 11 / 0 / 0, plus a Copilot agent `z3` | 9 Python scripts, shared SQLite library | 1,578 (one skill is flagged; 1,652 with it) | See repo `LICENSE.txt` |
| leanprover | 9 / 0 / 0 | None | 1,195 | Apache-2.0 |
| martinat (this skill and agent only) | 1 / 0 / 1 | None | 1,823 (874 + 949) | MIT |
| coqtail | 1 / 0 / 4 | MCP server, 7 tools | 1,838 (524 + 1,314), plus MCP tool schemas (not measured) | MIT |

- **ODIN hides seven skills from the model**: `disable-model-invocation: true` is set on all but the Lean and TLA+ skills. — [flagged example](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/smt-solving-with-z3-cvc5/SKILL.md), [unflagged example](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/writing-tla-plus-specs/SKILL.md)
- **Hook text**: lean4 prints 29 bytes plus the plugin path at startup in Claude Code. In Codex it prints about 334 bytes plus seven copies of the path, on startup, resume, clear and compact. rocq prints 28 bytes plus the path. — [lean4 bootstrap](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/bootstrap.sh), [Codex hooks](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/codex-hooks.json), [rocq bootstrap](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/bootstrap.sh)
- **Skill bodies load on use**: lean4 32,792 bytes, afv `formal-verify` 24,563, coqtail 19,678, rocq 16,853, tlaplus-from-source 14,293, martinat 11,234. — [lean4](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/skills/lean4/SKILL.md), [afv](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md), [coqtail](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/plugins/coqtail-mcp/skills/coqtail-mcp/SKILL.md), [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/skills/rocq/SKILL.md), [tlaplus](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-from-source/SKILL.md), [martinat](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/skills/formal-methods/SKILL.md)

Host support as documented by each package (self-reported):

| Package | Claude Code | Codex | OpenCode | Antigravity |
| --- | --- | --- | --- | --- |
| afv | Plugin | Plugin | Plugin, 2.2+ | Plugin manifest, install from a checkout |
| lean4 | Plugin: commands, hooks, agents | Plugin: skill and trusted hooks, no commands | Skill only, "not CI-verified" | Skill only, own global path |
| rocq | Plugin | "Documented" pattern: skill and scripts | Same | Not listed |
| odin | Plugin | Plugin | Not listed | Not listed |
| younes | Plugin | Plugin | Generic `npx skills` | Generic |
| tlaplus | No manifest; plain skills | Same | Same | Same |
| z3 | No manifest; lives in `.github/skills` with a Copilot agent | Same | Same | Same |
| leanprover | Plugin | Skill installer or copy | "Point your tool at `skills/`" | Not listed (Gemini CLI is) |
| martinat | Plugin or standalone | Skills CLI, plus TOML agent | Generic | Generic |
| coqtail | Plugin plus MCP | MCP plus a shared instruction file | MCP only, not documented | Not documented |

- **Sources for the table**: [afv reference](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/docs/reference.md), [lean4 installation](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md), [rocq README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md), [odin README](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/README.md), [younes README](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/README.md), [tlaplus README](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/README.md), [z3 agent](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/agents/z3.md), [leanprover README](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md), [martinat install](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/docs/install.md), [coqtail README](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md)

### Inferences
- Inference: installing all ten in one host would add about 12.8 KB of descriptions, and would offer several competing skills for one request. Lean alone has four entry points (afv, lean4, leanprover, odin). Trial them one at a time.
- Inference: a Claude Code trial of ODIN must type the seven flagged skills by name. The model cannot select them.

### Gaps
- How each host wraps or truncates descriptions was not measured. MCP schema size needs a running server.
- No package documents a tested run on native Windows for its whole feature set, except partial lean4 notes.

## 2. agent-formal-verify: how do the workflow and helpers work?

### Takeaway
afv is a workflow plus deterministic Python helpers around TLC (or everystate), Lean 4 and Kani. It treats a checker pass as weak evidence. It also requires mutations, reachability or witnesses, a baseline, fix replay and a caller contract before `COMPLETE`. The helpers import the POSIX-only `fcntl` module, so they need Linux, macOS or WSL.

### Cited Findings

**Shape and tools**
- **Two skills**: `setup` prepares all tools; `formal-verify` runs the workflow. No commands, agents, hooks or MCP servers. — [reference](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/docs/reference.md)
- **Workflow**: pick targets, prepare tools, one modelling agent per target, read counterexamples back into code, keep the proof, reply. The main thread reruns every check and ignores agents' verdicts. — [SKILL step 3](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md#L86)
- **Pins**: TLC JAR v1.7.4 with a SHA-256 check, Kani 0.68.0, Lean 4.20.0 or later, everystate 0.4.6 or later, Python 3.9 or later, git 2.31 or later for sync. — [setup](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md), [helpers](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/helpers.md)
- **Downloads**: the TLC JAR and Kani are never downloaded by helpers. `setup.sh lean` does install a missing Lean pin through elan. The `setup` skill may install prerequisites through a package manager. — [setup skill](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/setup/SKILL.md)
- **Platform**: `processes.py` imports `fcntl` at module load, and `runner.py` imports `processes`. Kani supports only Linux and macOS. — [processes.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/processes.py#L7), [runner.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/runner.py#L23), [setup](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md)

**Helpers**
- **Matrix runner** (`tlc-matrix.sh` → `tlc.py`): reads `spec`, `check`, `reach`, `run`, `symmetry` and `unfired` lines, and runs TLC once per constant set. It needs an empty final queue and at least one state. It fails an action that never fires, and refuses state predicates under `PROPERTY`. Optional HTML report through `TLC_HTML_REPORT`; 60-minute limit per run. — [tlc.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/tlc.py), [TLA+ helpers](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/tla-helpers.md)
- **Mutation runner** (`mutate.py`): applies each listed edit to a temporary copy and prints `DETECTED`, `MISSED` or `UNCOVERED`. TLA+ and Rust mutations name the check that must fail. For Lean, `DETECTED` means only that an existing proof broke, not that the theorem became false. — [mutate.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/mutate.py)
- **Change explorer** (`try-changes.py`): makes small automatic edits to a TLA+ model and lists those no check catches. It is a reviewer aid; it exits 0 whatever it lists. Default limit 5 minutes. — [try-changes.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/try-changes.py)
- **Lean audit** (`lean-check.sh` → `lean.py`, `lean-analysis.lean`): builds every `.lean` file. It rejects `sorry`, non-standard axioms, `implemented_by`/`extern`/`init` replacements and unowned files. It enforces frozen `.statements`, checks `<Property>.witness`, validates the Approximations section and replays modules with `leanchecker`. — [lean.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/lean.py), [Lean helpers](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/lean-helpers.md)
- **Lean refutation** (`refute.py`) checks one concrete tuple against one mutation. `search-lean.py` searches a finite domain (256 tuples by default, 4,096 maximum) and saves evidence to `--out`. — [evidence](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/evidence.md)
- **Kani** (`kani-check.sh` → `kani.py`): runs each harness on the real crate and needs a satisfied `kani::cover!`. It fails a harness that reaches a Kani-only version of shipped code, prints `DIFFERS` for other differences, and reruns a failed assertion with concrete playback. 5 minutes per harness by default. — [Rust helpers](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/rust-helpers.md)
- **Trace check** (`trace-check.py <adapter.tla> <count> Name=Value`): asks whether one model execution admits a recorded history. Results are `MATCH`, `MISMATCH` or `INCONCLUSIVE`. The target must supply the capture, its validation and the adapter. — [trace conformance](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/trace-conformance.md)
- **Step comparison** (`compare-steps.py`): compares observations from two trusted Python drivers, code against model, with a bundled queue example. — [compare-steps.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/compare-steps.py), [example](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/examples/queue-comparison/README.md)
- **Sync** (`sync.py`): finds commits since `Source read at <commit>` in the model header. It follows renames and prints `SYNC`, `PATH`, `READ` and `MISSING`. — [sync.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/sync.py)
- **Baseline** (`baseline.py record | compare | move`): records what the models specify before an edit and reports weakened properties, runs, harnesses or assumptions after it. The skill puts the record in a temporary directory outside the repository. — [baseline.py](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/scripts/baseline.py)
- **Caller contract** (`contract.py record | check`): checks literal input/output cases against a probe, bound to a digest, with a 30-second probe limit. — [caller contracts](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/caller-contracts.md)
- **Completion** (`complete.py`): one run per target over checker, mutations, replay, baseline, contract and reach. The caller must choose `--new` or `--baseline`, `--fix` or `--no-fixes`, `--contract` or `--no-contract`, and for TLA+ `--reach` or `--no-reach`. `--json` prints schema version 1. — [completion](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/completion.md)
- **What `COMPLETE` leaves out**: the Lean model is not compared with production code; that is a separate native test. — [how it works](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/docs/how-it-works.md)
- **Exit codes**: 0 pass, 1 failed, 2 usage, 3 `UNAVAILABLE`, 4 `INCONCLUSIVE`. `contract.py` uses 3 for inconclusive and 4 for missing. — [reference](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/docs/reference.md)

**Write surface**
- **Project files**: `tla/<Name>.tla/.matrix/.mutations`; `lean/` with Lake files, `Model/<Name>.lean/.mutations/.statements` and `.lake/`. For Rust, a `#[cfg(kani)] mod proofs` inside the production file, a `.mutations` file beside it, and a `cfg(kani)` lint entry in `Cargo.toml`. — [SKILL step 2](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md#L60), [Rust brief](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/rust-brief.md)
- **Tests and docs**: after a Lean proof the brief says to write a test in the target's own framework. The skill also updates an existing testing-documentation row. — [Lean brief](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/lean-brief.md#L33), [SKILL step 5](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md#L120)
- **CI**: added on request, or "where CI already runs models". — [SKILL step 5](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md#L114)
- **Commits, PRs, production code**: only when the user asks. — [README](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md)
- **Home caches**: `~/.cache/tla`, `~/.cache/agent-formal-verify/lean-analysis` (100 to 180 MB per toolchain, self-reported), elan toolchains and Kani's home. — [setup](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md)
- **Agent files and settings**: no instruction to edit AGENTS.md, CLAUDE.md or settings was found in the skills or references read.
- **Data**: no telemetry, credentials or MCP (self-reported). — [reference](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/docs/reference.md)
- **Directory listing lag**: the Claude plugin directory lists 0.3.2 and refuses newer versions, so install from GitHub. — [README](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/README.md)

### Inferences
- Inference: on native Windows Python every helper should stop with `ModuleNotFoundError: fcntl` before its own error handler is active. That gives exit 1, which the exit table reads as "check failed". Run afv only in the container.
- Inference: Java TLC listens on a local port in every run, so a sandbox that denies listening needs `TLC_ENGINE=everystate`.
- Inference: the baseline and contract protect against accidents only. The package says the same about an agent that sets out to defeat them ([SKILL](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md), "What this does not cover").

### Gaps
- Runtimes, and mutation or proof strength, need the trial.
- The large helpers (`lean.py`, `kani.py`, `kani_swaps.py`, `tlc_engines.py`) were read by header, documentation and write calls, not line by line.

## 3. lean4-skills: what do its hooks and commands do?

### Takeaway
lean4-skills is a full proving workflow with three hooks. Autonomous commands commit by default. The `PreToolUse` guardrail allows ordinary `git commit`, so it does not enforce a "commit only when asked" rule. The read-only review temporarily rewrites source files during its axiom scan.

### Cited Findings

**Hooks**
- **SessionStart** (`bootstrap.sh`): writes `LEAN4_PLUGIN_ROOT`, `LEAN4_SCRIPTS`, `LEAN4_REFS`, `LEAN4_PYTHON_BIN` and a `PATH` line to `CLAUDE_ENV_FILE`. — [bootstrap.sh](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/bootstrap.sh)
- **UserPromptSubmit** (`validate_user_prompt.py`): runs on every prompt but acts only on `/lean4:` prompts. It blocks invalid arguments, adds a `validated-invocation` block and writes `lean4_invocation_<session>.json` to the session or temp folder. It fails open. — [validate_user_prompt.py](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/validate_user_prompt.py)
- **Documentation mismatch**: SKILL.md says seven commands are parsed. The hook's covered set has nine, adding `checkpoint` and `review`. — [SKILL](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/skills/lean4/SKILL.md), [hook](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/validate_user_prompt.py)
- **PreToolUse on Bash** (`guardrails.sh`, 81,088 bytes): active only inside a Lean project. It hard-blocks `git reset --hard`, `git clean -f`, whole-tree checkout or restore, and force-push. It gates path-scoped restores. It allows `git add`, `git commit` and `git stash push`. Plain push, amend and `gh pr create` default to `host`, which defers to the host's permissions. — [GUARDRAILS](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/GUARDRAILS.md)
- **PowerShell is not covered**: the matcher is `Bash` only. — [hooks.json](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/hooks.json)
- **Codex**: hooks need manual trust, and the package calls them advisory. — [installation](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md)

**Commands and commits**

| Command | Commit default | Other writes |
| --- | --- | --- |
| `draft`, `learn` | None | Chat by default; `.scratch/lean4/` or a named file |
| `formalize` | `ask`; standalone mode never commits | As above |
| `autoformalize` | `auto` | `--out` file |
| `prove` | `ask`, with a yes-all choice | Proofs; `.lean4-skills/` with `--persist` |
| `autoprove` | `auto`; `ask` is coerced to `auto` | Same |
| `disprove` | `ask` | Appends a counterexample theorem |
| `checkpoint` | Commits; that is its purpose | Never pushes |
| `golf`, `refactor` | No commit step found | Proof edits; `golf --dry-run` previews |
| `review` | None | Temporary edits during the axiom scan |
| `diagnose` | None | Deletes legacy folders only with `--apply` |

- **Autonomous commits**: "commits without prompting" is the stated default. — [autoprove](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/autoprove.md#L160), [autoformalize](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/autoformalize.md#L77)
- **Checkpoint**: stages session files and runs `git commit -m "checkpoint(lean4): …"`. — [checkpoint](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/checkpoint.md#L72)
- **Review rewrites files briefly**: the axiom scan backs up each file as `<file>.axiom_check_backup`, appends `#print axioms`, then restores. — [review](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/review.md#L439), [script](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/lib/scripts/check_axioms_inline.sh#L502)
- **Run store**: `.lean4-skills/runs/<id>/` in the project, only with `--persist`. Writes are refused on hosts without POSIX `dir_fd` support. — [run_store.py](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/lib/scripts/run_store.py)
- **Four agents**: three on `opus`, one on `sonnet`, all with Edit and Bash. — [proof-golfer](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/agents/proof-golfer.md), [proof-repair](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/agents/proof-repair.md)
- **Tools**: Lean and Lake, Python 3.10+ (3.11+ for `disprove`), Bash 3.2+, mathlib for search. lean-lsp-mcp is optional. — [scripts README](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/lib/scripts/README.md), [disprove](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/disprove.md)
- **Network**: `smart_search.sh` sends queries to leansearch.net and loogle.lean-lang.org. — [smart_search.sh](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/lib/scripts/smart_search.sh#L94)
- **GitHub issues**: the separate `lean4-contribute` plugin files issues on the author's repository after showing the full draft and getting a yes. The main skill may suggest it. — [contribute README](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4-contribute/README.md)
- **Agent files**: an AGENTS.md pointer line is offered as optional documentation; no command writes it. — [installation](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/INSTALLATION.md)

### Inferences
- Inference: under a "commit only when asked" rule, pass `--commit=never` to every proving command and skip `checkpoint`.
- Inference: an axiom scan killed with `SIGKILL` can leave modified sources and `.axiom_check_backup` files, because a trap cannot run then.

### Gaps
- `guardrails.sh` was read through its policy section; its parser was not audited.
- "30-40% size reduction" for golf and "40-60% of simple cases" for the solver cascade are the package's own claims. No independent check was looked for, since this note covers source only.

## 4. How do the other eight packages work, and what do they write?

### Takeaway
rocq-skills is a smaller relative of lean4-skills with the same commit defaults and cruder guardrails. Coqtail-mcp gives a live Rocq session. tla-workbenches gives repeatable TLC and TLAPS runs with saved artifacts. The rest are guidance, except the Z3 skills, which run `z3` and log to SQLite.

### Cited Findings

**rocq-skills**
- **Commands**: `autoprove` and `autoformalize` commit by default, `prove` and `formalize` ask, `checkpoint` commits. — [autoprove](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/autoprove.md#L42), [autoformalize](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/autoformalize.md#L34), [checkpoint](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/checkpoint.md#L46)
- **Guardrails**: block push, amend and `gh pr create` by default (`ask`). They match with simple regular expressions, and the bypass token counts anywhere in the command. — [guardrails.sh](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/guardrails.sh)
- **Tools**: `coqc`, and rocq-mcp "required for full functionality", registered separately with `claude mcp add … uvx rocq-mcp`, at user or project scope. — [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md)
- **Licence conflict**: the README says "MIT licensed", but the `LICENSE` file is the Apache-2.0 text. — [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md#L91), [LICENSE](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/LICENSE)
- **Install gap**: the README still says "TODO: Update once published to marketplace". A marketplace file does exist. — [README](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/README.md), [marketplace](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/.claude-plugin/marketplace.json)
- **Writes**: `.v` files, `.scratch/rocq/`, session environment variables. — [draft](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/draft.md#L38)

**Coqtail-mcp**
- **Seven tools**: `rocq_start`, `rocq_close`, `rocq_step_to`, `rocq_goals`, `rocq_query`, `rocq_status`, `rocq_list`, over `coqidetop`. — [README](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md)
- **Plugin does not register the server**: the user edits `~/.claude.json` or a project file. — [README](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md), [plugin.json](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/plugins/coqtail-mcp/.claude-plugin/plugin.json)
- **Writes to any path**: `full_output_file` creates parent folders and overwrites the target. — [server.py](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/src/coqtail_mcp/server.py#L178)
- **Agent-file script**: `link-agent-docs.sh <project>` symlinks AGENTS.md and CLAUDE.md into the project. It refuses to overwrite existing files. The shared text contains the author's own home path. — [script](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/examples/link-agent-docs.sh), [text](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/examples/AGENTS_CLAUDE.md)
- **Needs** Python 3.10+, `mcp>=1.2,<2` and Rocq. — [pyproject](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/pyproject.toml)

**tla-workbenches (younes)**
- **`tla-check`**: writes specs and configs, runs TLC through `tlc_check.sh`, and saves `summary.json`, logs and `counterexample.json` under `<spec-dir>/.tla-check/runs/`. It never says "proved correct", and asks for vacuity checks and a requirement ledger. — [SKILL](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/SKILL.md), [script](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/scripts/tlc_check.sh)
- **`tla-proof`**: runs `tlapm`, saves under `.tla-proof/runs/`, and keeps theorem statements stable without user approval. — [SKILL](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-proof/SKILL.md)
- **Needs** Bash, jq, Java and `tla2tools.jar`, or `tlapm`. No download step. — [README](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/README.md)

**ODIN Formal**
- **Nine guides**: CBMC/Frama-C, Dafny/Why3, F*, Rust (Kani, Verus, Creusot), Z3/cvc5, Isabelle, Lean, Rocq, TLA+ (TLC, Apalache, Quint, Alloy). Each has a contract table with trigger, authority, side effects and done condition, and declares no remote mutation. — [README](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/README.md), [Rust skill](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/rust-formal-verification/SKILL.md)
- **Pin conflict with afv**: ODIN pins Kani 0.67.0, afv pins 0.68.0. Both pin `tla2tools.jar` v1.7.4. — [ODIN](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/rust-formal-verification/SKILL.md#L20), [afv](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/setup.md)

**tlaplus/AgentSkills**
- **Three text-only skills**: add a variable, split an action, and generate a model from source. The last uses the MCP tool `tlaplus_mcp_sany_parse` "if available". No scripts and no pins. — [from-source](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-from-source/SKILL.md#L234), [add-variable](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-add-variable/SKILL.md), [split-action](https://github.com/tlaplus/AgentSkills/blob/f2adb5e4e2c6250661d1aff8bcc0b9f92d5442ec/skills/tlaplus-split-action/SKILL.md)

**Z3 skills**
- **Seven solver skills**: solve, prove, encode, simplify, optimize, explain, benchmark. Two more, `static-analysis` and `memory-safety`, work on the Z3 source tree. — [README](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/README.md)
- **Two unrelated skills**: `agentic-workflows` and `agentic-workflow-designer` are about GitHub Agentic Workflows, which can create issues. The first points to a remote `raw.githubusercontent.com` prompt. — [agentic-workflows](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/agentic-workflows/SKILL.md#L13)
- **Every solver script writes a database** at `.z3-agent/z3agent.db` in the current directory, including the formula text, unless `--db` is given. — [z3db.py](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/shared/z3db.py)

**leanprover/skills**
- **Nine text-only skills**: proof method, minimal examples, bisect, repository setup, PR rules for lean4 and Mathlib, Mathlib build and review, nightly testing. — [README](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md)
- **Side effects asked for**: `lean-mwe` clones and runs third-party minimizers in `/tmp`; `lean-setup` links elan toolchains and rewrites `lean-toolchain` files. — [lean-mwe](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-mwe/SKILL.md), [lean-setup](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-setup/SKILL.md)
- **Thin test evidence**: the README says every skill should have tests, but only `lean-proof` has a test file at this commit. — [README](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/README.md), [test](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-proof/tests/example.yaml)
- **Name mismatch**: the folder `lean-setup` declares the name `lean4-setup`. — [lean-setup](https://github.com/leanprover/skills/blob/7d3da0282e7b724b07620e45cf212f2e05e19334/skills/lean-setup/SKILL.md)

**martinat formal-methods**
- **Advice only**: an intake protocol, five reasoning steps and nine reference files. The agent has Read, Glob, Grep and WebSearch, so it cannot edit or run a solver. It runs on `opus`. — [SKILL](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/skills/formal-methods/SKILL.md), [agent](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/agents/formal-methods-agent.md)
- **Install scope**: the plugin installs every skill in the repository, not just this one. The skills CLI can select one. — [README](https://github.com/martinatgit/dev-skills/blob/f61269128b8caf49f3c3484d0b835ef718304769/README.md)

### Inferences
- Inference: installing the martinat plugin whole adds far more than the 1,823 bytes above. Copy the one skill and agent for the trial.
- Inference: `rocq_step_to` timeouts send SIGINT to the backend ([coqtop.py](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/src/coqtail_mcp/coqtail_lib/coqtop.py#L968)), which Python does not support for child processes on native Windows. Test on Linux.
- Inference: rocq-mcp and Coqtail-mcp share tool names (`rocq_start`, `rocq_query`) with different arguments. Enable one at a time.

### Gaps
- rocq-mcp and lean-lsp-mcp are separate projects and were not read.
- References in odin, rocq, coqtail and martinat were sampled, not read in full.

## 5. Which behaviours clash with the target repository's rules?

### Takeaway
The clearest clashes are default commits in the Lean and Rocq autonomous commands, and test writing in afv. No package edits AGENTS.md, CLAUDE.md or settings by itself in the files read, but Coqtail-mcp ships a script for the first two. Plugin installation itself registers hooks for lean4 and rocq.

### Cited Findings

| Rule | Behaviour that clashes | Setting or limit |
| --- | --- | --- |
| Commit only when asked | [lean4 `autoprove`](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/autoprove.md#L160) and [`autoformalize`](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/autoformalize.md#L77) commit by default; [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/autoprove.md#L42) does the same | `--commit=never` |
| Commit only when asked | [lean4](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/commands/checkpoint.md#L72) and [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/commands/checkpoint.md#L46) `checkpoint` stage and commit | Do not use it |
| No unit tests without authority | [afv Lean brief](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/lean-brief.md#L33) says to write a native test; [counterexample steps](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/references/counter-examples.md) reproduce with a test; a requested fix adds one | State the limit in the request; report the missing proof |
| No unit tests without authority | [ODIN Rust](https://github.com/OutlineDriven/odin-claude-plugin/blob/8ce0e87a3e88043cdeb4be21eec5565bbdc638ea/plugins/odin-formal/skills/rust-formal-verification/SKILL.md#L15) writes Kani playback unit tests, only when requested | None needed |
| No hook or settings change | [lean4](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/hooks/hooks.json) and [rocq](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/hooks/hooks.json) plugins bring hooks | Install the skill only |
| No hook or settings change | [coqtail](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/README.md) needs an MCP entry in a Claude config file | User approval |
| No AGENTS.md/CLAUDE.md edits | [coqtail link script](https://github.com/park-sunho/Coqtail-mcp/blob/47fb5f9bc34fce2be9dc05abc103a60ab78bb6fb/examples/link-agent-docs.sh) creates both | Do not run it |
| Read-only review stays read-only | [lean4 axiom scan](https://github.com/cameronfreer/lean4-skills/blob/3f913c66251b8712bb58e6ce83a453fa96e3f94f/plugins/lean4/lib/scripts/check_axioms_inline.sh#L502) edits and restores sources during `review` | Review a copy |
| Read-only review stays read-only | [z3 scripts](https://github.com/Z3Prover/z3/blob/61745f05166282c570c81a6b8a7adaa586d412c1/.github/skills/shared/z3db.py) create `.z3-agent/`; [tla-check](https://github.com/younes-io/agent-skills/blob/928ac54d1dc16b3f55965fae640905f7f06a93a8/skills/tla-check/scripts/tlc_check.sh) creates `.tla-check/` beside the spec | `--db`, `--out-root` |
| Scoped edits | [afv](https://github.com/michael-denyer/agent-formal-verify/blob/983a55788baa4cd80336607409b256c4c90cfd30/skills/formal-verify/SKILL.md#L60) adds a Kani module to production files and a lint entry to `Cargo.toml`, and may touch CI where models already run | Name allowed files |

### Inferences
- Inference: a Kani proof harness is not a unit test in the usual sense, but it lives in production source. Ask the User whether the test rule covers it.
- Inference: the guardrail hooks also add rules of their own. In a Lean or Rocq project they block some git commands the User may have asked for.

### Gaps
- Actual agent behaviour under these rules needs the trial. The text alone does not show whether repository rules win over the skill.

The features that the packages document, and what happened to each, are in [trial.md](trial.md).
