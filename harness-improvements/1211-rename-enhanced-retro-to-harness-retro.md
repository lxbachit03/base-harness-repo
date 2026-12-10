# Harness Improvement Resource

ID: #156_IMPROVE_HARNESS_1211
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Keep the original matt-retro skill and move the loop-enhanced retro to a new harness-retro skill
CREATED: 2026-12-11
STATUS: completed
REFERENCES:
- .agents/skills/harness-retro/
- .agents/skills/matt-retro/
- .claude/skills/harness-retro/
- .claude/skills/matt-retro/
- harness-improvements/1210-matt-retro-two-session-loop.md

## Objective

`.agents/skills/harness-retro/` (mirror identical) holds the enhanced retro of #153 to #155 (`SKILL.md` named `harness-retro`, `LOOP.md`, `evals/`, `LICENSE`, `agents/`), with every self-reference renamed; `matt-retro` is byte-identical to its committed version (`git diff HEAD` empty, no untracked file); every other reference in this repository is kept or moved by decision.

## Purposes

- [x] The User keeps the imported `matt-retro` unchanged and gets the loop under its own name (User's request relayed by A in APPLY round 5, 2026-12-11).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `e621f31`
plus the uncommitted #153 files; `harness_check.py` full run `RESULT: clean (exit 0)`.

Request: the matt-retro loop replay of 2026-12-11. Consumer session A (WeCopyTrade.BE) wrote 6
candidates to `WeCopyTrade.BE/docs-harness/harness-handoff.md`, section "2026-12-11 00:55
UTC+7"; A and B agreed the scope in discuss rounds 1 and 2 (its `Agreed scope` section); A
sent APPLY in round 3.

Before this change, `.agents/skills/matt-retro/` held the #153 work uncommitted: `SKILL.md` modified (step 6, source rule, description), `LOOP.md` and `evals/` untracked (`git status --short`, 2026-12-11). Self-references found by reading every file of the folder (`git ls-files --cached --others`): `SKILL.md:2` `name: matt-retro`; both eval `prompt.md` files at line 8, "matt-retro retro loop".

## Proposed Improvement

- Copy the working folder to `harness-retro/`, rename the self-references, give `agents/openai.yaml` its own display name.
- Restore `matt-retro/SKILL.md` from `git show HEAD:<path>` in each tree; delete `matt-retro/LOOP.md` and `matt-retro/evals/`.
- Move the references that mean the loop (`harness_check.py` rule text, harness-check `SKILL.md` table, `init-harness-repo` step 5) to `harness-retro`; name both skills in `improve-harness` step 1; add `harness-retro` to the Claude catalog in `docs/tools/claude/README.md` section 7.3.
- Notes in #153, #154, #155 and the README entry of #153.

## Scope

The two skill folders in both trees, the files above, the four records and the README. No staging, no `git checkout`.

## Progress

2026-12-11: record created before the edits; implemented as proposed; mirrors synced.

## Validation

Run 2026-12-11 in this repository:
- `git diff HEAD --stat -- .agents/skills/matt-retro .claude/skills/matt-retro`: empty;
  `git status --short` on both folders: clean; `git ls-files --others --exclude-standard`:
  none. A first restore through `git show > file` wrote LF line endings and left `git status`
  at ` M`; the file was rewritten with the CRLF endings of the checked-out original, and
  `cmp` with the pre-#153 snapshot is identical.
- `harness-retro`: 29 files in each tree, `diff -r` of the two trees: identical; no file in it
  contains "matt-retro" (read file by file).
- The eval baseline ("old snapshot", `<scratchpad>/matt-retro-snapshot`): `diff -r` against
  `.agents/skills/matt-retro`: identical, so old-versus-new runs still compare
  `harness-retro` with the original skill; no eval file names the snapshot path.
- `harness_check.py` full run: `RESULT: clean (exit 0)`, `skill-mirror` 34 skills and 263
  files identical, `links` 1645 resolve. `--record` on this record and on #153, #154, #155:
  clean.

Not attempted: a run of either skill after the rename; the repository-wide search for other
references (the search gate blocks it in this session and no Code Mode worker host is
available); the named files read instead are listed in Proposed Improvement.

## Risks

- A reference to `matt-retro` outside the files read here may still mean the loop; the
  search gap above names it.

## Decision and Result

Decision (2026-12-11): keep; STATUS completed. The rename is structural and proven by the
checks above; the User decides keep, change or drop at phase 7.
