# Harness Improvement Resource

ID: #243_IMPROVE_HARNESS_1225
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Let the search gate pass recursive searches outside the repository
CREATED: 2026-12-25
STATUS: completed
REFERENCES:
- docs-harness/layers/layer-2/hooks/search-worker-gate/search_worker_gate.py
- docs-harness/layers/layer-2/hooks/search-worker-gate/README.md
- .claude/hooks/search_worker_gate.py
- harness-improvements/1129-search-worker-gate-hook.md

## Objective

A recursive `grep`, `rg` or `git grep` whose paths all lie outside the repository runs
in the main session, as the gate's reason text and its README already promise. Every
search inside the repository stays denied.

## Purposes

- [x] Stop the gate from blocking legitimate searches of outside folders (User chose
  "Sửa hook", 2026-12-25).
- [x] Keep the gate's block on main-session repository searches as strong as before.

## Current State

Baseline: `main` at `0c0e6df`, clean tree. Both gate copies have SHA-256
`0d622e27fadaec56c99f8746069650c5234bf6a734c8ac7b701a99b483fc5ba7`.

The `/doctor` run of 2026-12-25 counted 102 gate denials in the 50 newest session
transcripts, right and wrong ones together. In nine piped cases, five searches of an
outside folder were denied. Causes, read in the source:

1. The `rg`, `git grep` and recursive `grep` branch passes only existing files. It never
   calls `outside_repo`, unlike the `find`, `ls`, Grep and Glob branches.
2. Commands are split on `|`, `;` and `&` inside quotes, so `grep -rnE "a|b" C:/x` loses
   its path. #115 recorded this as a known limit.
3. A redirection such as `2>/dev/null` counts as a path inside the repository.
4. The Git Bash form `/d/x` is converted only after `cd`. As a search path it counts as
   outside, so fixing cause 1 alone would let a repository search through.

The gate is not an input of any registered formal check: the registry report before the
change does not name it.

## Proposed Improvement

In the canonical script: split outside quotes only, drop redirections, convert `/d/x` in
the shared `resolve`, and let the recursive branch pass when every path is outside the
repository. A path with a `$variable` or an unclear drive form still counts as inside.
Then install the copy with `install_search_worker_gate.py --install`.

## Scope

The two script copies, this record and its list entry. No settings, switch or rule text
changes.

## Progress

2026-12-25: record created, baseline saved, canonical script edited, copy installed.

## Validation

- 54 piped cases (26 allow, 28 deny; Bash, PowerShell, Grep, Glob) through the canonical
  script: 40 as expected before the change, 54 after. The 14 wrong ones before were 12
  false denials and 2 repository listings that got through (`find` and `ls -R` with a
  `/d/repos/...` path); the gate now denies those two.
- `install_search_worker_gate.py --install`, then `--check`: `STATUS: current`.
  `.claude/settings.json` has no diff.
- Live in this Claude Code 2.1.358 session through the installed hook: a quoted `a|b`
  `grep -rnE` with `2>/dev/null` on an outside folder ran; the same form on `docs` was
  denied with the reason text.
- Harness check: `RESULT: clean (exit 0)`.
- Not run: a fresh session. The deny path and its reason text did not change, and #115
  proved with a fresh session that a denied session goes to the worker.

## Risks

- A repository search slips through. Mitigation: the piped cases include repository
  searches in each new form.
- Accepted limits, since the gate reads shell text and is a best effort: a search inside
  a quoted string (`bash -c "cd x; grep -rn foo docs"`) now passes, and a `cd` inside
  `( )` still counts for the commands after it. A separate option value before the path
  (`grep -rn foo -A 3 C:/x`) is still denied from the repository folder.

## Decision and Result

Keep. Recursive searches outside the repository run in the main session, and all
28 deny cases hold, within the limits under Risks. To undo, restore both script copies from `0c0e6df`.
