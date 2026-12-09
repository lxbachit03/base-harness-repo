# Harness Improvement Resource

ID: #141_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Make the search gate's refusal name exactly what it still allows
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- docs-harness/layers/layer-2/hooks/search-worker-gate/search_worker_gate.py
- docs-harness/layers/layer-2/hooks/search-worker-gate/README.md
- harness-improvements/1129-search-worker-gate-hook.md

## Objective

When the search-worker gate denies a call, its reason lists exactly the calls the code
still lets through, so a blocked session picks an allowed call on its next try.

## Purposes

- [x] Stop wasted calls after a denial: the reason's "listings under docs-harness/"
  reads as covering a Grep of that folder, which the code denies.
- [x] Name the allowed routes the reason leaves out (paths outside the repository,
  `git ls-files`), so a session does not move work to a subagent or worker it did not
  need.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`, revision
`f5f1bcf`, clean worktree. Requested by the User on 2026-12-10 ("Làm 1"), an open item
since the #133 replay (2026-12-07) reported that the refusal says Grep is allowed while
the Grep branch refuses (`search_worker_gate.py:24` and `:129`).

Evidence, 2026-12-10, the installed hook fed 16 inputs (scratchpad `gatecases.py`):
- Allowed: Grep on a named file, Grep outside the repository, Glob under
  `docs-harness/`, shell `grep`/`rg` on a named file, `ls -R docs-harness`, `find`
  outside the repository, `git ls-files`.
- Denied: Grep on the `docs-harness` folder, Grep with no path, Glob of the repository,
  `grep -rn x docs-harness`, `Get-ChildItem -Recurse $h` (a variable path is resolved
  inside the repository).
- The reason says: "Grep or grep on existing files the request names, Read, and
  listings under docs-harness/". In this session a Grep of `docs-harness` was denied
  right after that text, and two PowerShell commands holding a `$variable` path were
  denied although the path was in the scratchpad.

The code matches its docstring and the hook README; only the reason text is short.

## Proposed Improvement

Rewrite `REASON` in the canonical source to list: Read; Grep, grep or rg on named
existing files; Glob, ls or find under `docs-harness/` (a Grep of the folder counts as a
search); `git ls-files`; paths outside this repository written out in full (a
`$variable` path counts as inside). Install the copy with the script's `--install`.

## Scope

May change: `REASON` in the source and installed `search_worker_gate.py`, this record,
the records list. Must not change: the hook README rule, `.claude/settings.json` (the
installer leaves a current entry as it is). Widened during the work: one Glob case, see
Progress.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10: `REASON` rewritten in the canonical source.
- 2026-12-10: the #140 replay log (`kit-fresh/B2.json`, `permission_denials`) showed a
  second gap: Glob with `path` at the repository root and pattern `docs-harness/**/*`
  was denied, because the Glob branch used `path` alone and ignored the pattern. The
  branch now joins `path` with the pattern's fixed part before the first `*`. Of 20
  inputs, only that case changed (deny to allow); `**/*.md` from the root and
  `docs-harness/../.claude/**` stay denied.
- 2026-12-10: installed with `--install` (the User's "Làm 1"); `--check` reports
  `STATUS: current`; `.claude/settings.json` unchanged in git.

## Validation

- The same 16 inputs give the same allow/deny results after the change.
- `install_search_worker_gate.py --check` reports `STATUS: current` after install.
- Fresh replay: a Haiku `claude -p` session in a repository copy with the gate on,
  asked for a fact that needs a search under `docs-harness/`; count denied calls before
  its first allowed one, old text against new.

## Risks

A longer reason costs a few more tokens on every denial; it stays one paragraph.

## Decision and Result

Keep (2026-12-10): after the same single denial, both runs with the new gate found all
four files, at lower cost; the old gate's runs found two and three.

Native checks: 20 hook inputs (scratchpad `gatecases.py`), old against new: only the
intended Glob case changed. Installer `--check`: `STATUS: current`.

Fresh replay (scratchpad `gate-replay/`, built and run with `replay_arms.py`, Haiku 5.5,
n=2 per arm, total cost $0.0194). Arm A ran `f5f1bcf`, arm B the changed working tree,
both with the gate on. Task: list every file under `docs-harness/` that mentions
`HARNESS_SEARCH_WORKER` (4 files, by `git grep`).

| Run | Turns | Cost (USD) | Denied calls | Files found |
| :--- | ---: | ---: | ---: | :--- |
| A1 | 6 | 0.0048 | 1 (Grep of `docs-harness`) | 2 of 4, marked "partial" |
| A2 | 11 | 0.0064 | 1 (Grep of `docs-harness`) | 3 of 4 |
| B1 | 4 | 0.0031 | 1 (Grep of `docs-harness`) | 4 of 4 |
| B2 | 8 | 0.0051 | 1 (Grep of `docs-harness`) | 4 of 4 |

Every run's first try was a Grep of the folder; the reason text cannot prevent the first
denial, only steer the next call. Limits: n=2, Haiku only, one question; a denial for a
`$variable` path was not replayed.
