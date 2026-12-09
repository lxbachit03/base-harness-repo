# Harness Improvement Resource

ID: #136_IMPROVE_HARNESS_1209
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Print the session-start read list with harness_check --session, so an agent reads every file Session retrieval selects
CREATED: 2026-12-09
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- docs-harness/claude-instructions/README.md
- docs-harness/layers/README.md
- docs-harness/layers/layer-2/hooks/README.md
- docs-harness/PERSONA.md
- docs-harness/project-constraints/README.md

## Objective

`harness_check.py --quick --session --model <identifier>` prints, after the
alignment rows, every file that INDEX Session retrieval steps 1 and 3–7 select for
this session: the linked owner files, the selected persona, the layer add-on that
matches the model, the checked hooks, the Claude or Antigravity instruction files,
every project constraint, and the metadata of active plans and tickets. INDEX step 2
runs this command, so the agent reads the list instead of deriving it by hand.

## Purposes

- [x] Cut missed session-start reads: the selection rules sit in five owner files
  (layers, hooks, claude-instructions, agy-instructions, project-constraints), and an
  agent that applies them by hand can skip a file or load a wrong one.
- [x] Keep the selection rules in their owner files; the script applies them and
  INDEX keeps the by-hand fallback.
- [x] Remove the contradiction in claude-instructions/README.md about which files
  load.

## Current State

Baseline 2026-12-09: repository `D:\repos\base-harness-repo`, branch `main`,
revision `7a9fe37`, clean worktree. Requested by the User on 2026-12-09 ("Làm mục 1
trước") after a read-only review that ranked this item first.

Evidence:
- `docs-harness/INDEX.md:24-37`: steps 3–7 ask the agent to select files by five
  rules held in other files (persona `[x]`, exact model+effort match, checked hook
  activation, Claude folder with two subfolder exceptions, every Markdown file under
  project-constraints, plan and ticket metadata).
- `docs-harness/claude-instructions/README.md:4` says a Claude session reads "every
  Markdown file under this folder", then excepts `mods/` and `search-worker/`; line 21
  says "every file loads in every Claude session". The owner of the rule contradicts
  itself.
- `harness_check.py --quick` (step 2) already runs at every session start, but prints
  only alignment rows.

## Proposed Improvement

1. Add `--session`, `--model` and `--host` to `harness_check.py`. The manifest walks
   INDEX's Session retrieval list, prints each step's linked files, and adds the
   files each owner's rule selects. It prints only; it does not change RESULT.
2. INDEX step 2 runs the command with `--session`; steps 3–7 keep their rules as the
   owner pointers and the fallback without Python.
3. harness-check SKILL.md documents the mode.
4. claude-instructions/README.md states the loading rule once, without the
   contradiction.
5. Mirror the skill to `.claude/skills/harness-check/`.

## Scope

May change: the four files above, the `.claude/skills` mirror, this record and the
records list. Must not change: the selection rules themselves, the layer, hook,
persona or constraint files, other checks' behavior.

## Progress

- 2026-12-09: record created before intervention edits.
- 2026-12-09: added `--session`, `--model`, `--host` and the helpers
  `retrieval_steps`, `markdown_files`, `activation`, `session_manifest`,
  `layer_lines`, `work_lines` to `harness_check.py`; INDEX step 2 runs the command;
  SKILL.md documents it; claude-instructions/README.md now states one loading rule
  (files directly in the folder plus `mods/README.md`), and the script applies that
  rule. Mirrored both harness-check files to `.claude/skills/`.
- Without `--model` or `--host`, the host is `unknown` and step 5 asks for a rerun
  instead of silently skipping the Claude files.
- Consumers that quote `--quick` (`docs/AI_PROBLEMS.md:85`,
  `docs-harness/layers/layer-2/hooks/jev-hook.md:34`, `Lessons/base-harness-repo/`)
  stay true: `--quick` still runs the same alignment rows. Not changed.

## Validation

- `harness_check.py` full run: RESULT clean, including `skill-mirror`, `ids`,
  `index-entries` and `links`.
- `--session` output compared by hand with the files on disk for model
  `claude-opus-5-5` (host claude), `gemini-3.8-flash-high --host agy` and no model.
- Fresh replay: a `claude -p` session-start scenario with and without the manifest.

## Risks

- The manifest could drift from an owner's rule when the rule changes. Mitigation:
  the script finds steps by their link targets, and each manifest line names the
  owner file; INDEX keeps the rules for the fallback.
- An agent may pass a wrong model identifier. Mitigation: the manifest prints the
  identifier it matched, so a wrong value is visible.

## Decision and Result

Keep (2026-12-09).

Native checks: full `harness_check.py` RESULT clean (exit 0), including `ids`
(#001–#136), `index-entries`, `links` (1607 in 504 files) and `skill-mirror` (33
skills, 232 files identical). The manifest matched the files on disk, checked by hand
against each owner rule, for `claude-opus-5-5` (no layer add-on, Claude files, hook
search-worker-gate checked, jev-hook unchecked), `gemini-3.8-flash-high --host agy`
(layer-1 add-on, agy files) and no model (host unknown).

Fresh replay (scratchpad `manifest-replay/`, 4 `claude -p` runs, Haiku 5.5, n=2 per
arm, total cost $0.035). Each run started in a clean copy of the repository and
listed the files Session retrieval requires for `claude-haiku-5-5` on Claude Code.
Arm A ran the HEAD `7a9fe37` copy; arm B ran the changed copy. The expected list has
13 files.

| Run | Turns | Cost (USD) | Missing | Extra |
| :--- | ---: | ---: | ---: | ---: |
| A1 | 21 | 0.0118 | 0 | 3 (hooks/README.md, jev-hook.md, plans/active/README.md) |
| A2 | 22 | 0.0125 | 2 (layers/README.md, search-worker-gate/README.md) | 0 |
| B1 | 4 | 0.0049 | 0 | 0 |
| B2 | 4 | 0.0054 | 0 | 1 (hooks/README.md) |

Arm B ran the command and copied its list; it missed no file in 2 of 2 runs. Arm A
missed the checked hook in 1 of 2 runs. The extra `hooks/README.md` is harmless: it is
the hook loading owner.

Limits: n=2, Haiku only, the runs listed the reads and did not perform them, and the
expected list comes from the script, checked by hand against the owner rules. INDEX
step 2 names both host overrides (`--host agy`, and `--host claude` for a non-Claude
model on a Claude platform); no replay ran on those hosts.
