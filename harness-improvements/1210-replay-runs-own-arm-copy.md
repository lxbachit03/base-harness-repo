# Harness Improvement Resource

ID: #147_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Give each replay run its own copy of its arm
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/improve-harness/scripts/replay_arms.py
- .agents/skills/improve-harness/SKILL.md
- harness-improvements/1210-replay-arms-kit.md
- harness-improvements/1210-proof-rules-from-100x-in-075.md

## Objective

`replay_arms.py run` starts each run in its own copy of the arm, at
`OUT/run-<run id>`, so two runs of one arm cannot see or change each other's files.
The arm folders `OUT/A` and `OUT/B` stay untouched.

## Purposes

- [x] Keep a replay whose task edits files free of edits from a sibling run, so each
  run's result is its own.
- [x] Keep the arm folders clean, so a later `run --force` starts from the prepared
  state.

## Current State

Baseline: repository `D:\repos\base-harness-repo`, branch `main`, revision `0c4f9db`.
Other sessions had uncommitted edits to #075, `harness-improvements/README.md` and
record #146; this record does not touch them.

`run` starts every run of one arm (A1, A2, ...) in parallel with `cwd` set to the same
`OUT/<arm>` folder (`replay_arms.py:194`). On 2026-12-10 the #146 replay ran 2 Haiku
runs per arm on an edit task (add a `TITLE:` check to `scratch/check_titles.py`).
Three of four runs (A1, B1, B2) reported that another edit changed the same file while
they worked: that edit was the sibling run
([#146](1210-proof-rules-from-100x-in-075.md), Progress, Limits). Every replay whose
task edits files has the same fault.

## Proposed Improvement

Before each run starts, copy `OUT/<arm>` to `OUT/run-<run id>` and use that folder as
`cwd`. Record the folder in the run's summary row. Update the module docstring, the
`run` help text and SKILL.md step 3 where they say where runs work.

## Scope

May change: `replay_arms.py`, its line in `.agents/skills/improve-harness/SKILL.md`
step 3, this record and its README line. No other file. No commit.

## Progress

2026-12-10: record created. Changed `replay_arms.py`: before each run, `run` makes
`OUT/run-<run id>` with `fresh()` (`--force` replaces it), copies `OUT/<arm>` into it
and uses it as `cwd`; each summary row gains `dir`. The module docstring, the `run`
help line and SKILL.md step 3 now say where runs work.

Proof, all with `--arms A --runs 2 --model claude-haiku-5-5 --budget 0.05
--max-turns 6 --tools Bash --allowed "Bash(python:*)"` and one prompt that runs
`python -c "open('{run}.txt','w').write('{run}')"` (sampled: 2 runs, one arm, one
task):

| Case | Script | Where `A1.txt` and `A2.txt` landed | Cost (USD) |
| :--- | :--- | :--- | ---: |
| Before the fix | `0c4f9db` | both in `OUT/A` (the shared fault) | 0.0044 |
| After the fix | working tree | `A1.txt` only in `OUT/run-A1`, `A2.txt` only in `OUT/run-A2`; `OUT/A` has neither | 0.0023 |
| After, `--force` rerun | working tree | same as above; old run folders replaced | 0.0011 |

All 6 runs ended `success` in 2 turns. Total replay cost $0.0078. Two runs with
`fresh` copies took about 7 s in all.

2026-12-10: the full `harness_check.py` run reports `skill-mirror` drift for
`improve-harness/SKILL.md` and `improve-harness/scripts/replay_arms.py`: the
`.claude/skills/improve-harness/` mirror (docs/tools/claude/README.md 7.1) lacks this
change. Before this change the mirror matched the committed `.agents/` copy byte for
byte, CR ignored. Open: this session shares the folder and may not write under
`.claude/` (the auto-mode classifier refused `cp`; a PreToolUse hook refused Edit). The
session that owns the folder, or the User, copies the two files from
`.agents/skills/improve-harness/` to `.claude/skills/improve-harness/` and reruns the
full check.

## Validation

- Fail-first: before the fix, a two-run replay (Haiku, small `--budget`) whose prompt
  writes a file named after `{run}` leaves both files in one arm folder.
- After the fix, the same replay leaves each file only in its own run folder, and the
  arm folder has neither.
- `harness_check.py --quick` and `--record` on this file.

## Risks

Each run now copies the whole arm (about the repository's size). This costs disk and a
few seconds per run; the run folders sit in the scratch `--out` folder, outside the
repository.

## Decision and Result

Keep. The fail-first replay showed both runs' files in one arm folder before the fix;
after it each file sat only in its own run folder and the arm folder stayed clean.
Limits: the proof is sampled (2 runs of arm A, one trivial task, Haiku); arm B uses the
same code path and was not run. The #146 edit-task replay was not rerun here.
