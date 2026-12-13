# Harness Improvement Resource

ID: #167_IMPROVE_HARNESS_1213
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add Codex with --yolo as a worker kind in the Herdr desktop app route
CREATED: 2026-12-13
STATUS: completed
REFERENCES:
- docs-harness/HERDR-APP.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

`docs-harness/HERDR-APP.md` tells a coordinator how to start, brief, wait for and collect
a Codex CLI worker through the Herdr desktop app (HAD) and `hc`, with `--yolo` as the
Skip permission flag and the model and effort asked from the User every time.

## Purposes

- [x] Orchestrate Codex through HAD as reliably as `agy`, which the User reports as stable.
- [x] Start every Codex worker with `--yolo`, as the User asked on 2026-12-13.
- [x] Let the User pick the Codex model and effort for each task ("bạn sẽ hỏi tôi và tôi sẽ tự chọn").
- [x] Keep the Codex models as a marked checklist, like the `agy` list ("thêm list chọn các models giống agy").

## Current State

Baseline: `D:/repos/base-harness-repo`, branch `main`, revision `655fca0`, clean tree.
HERDR-APP.md covered Claude and `agy` workers only. Request (2026-12-13): "bây giờ là
điều phối codex thông qua HAD, hãy test thử và thêm flag \"--yolo\"".

Test run on 2026-12-13, Windows, `hc 0.1.23`, `codex-cli 0.177.4`, Claude Desktop in auto
mode, model `gpt-6.3-astra` effort `high` (the User's choice), read-only task:

- `codex --yolo --help` parsed (exit like `--help`); an unknown flag exits 2. `--yolo` is
  not in `codex --help`. The Codex screen showed `permissions: YOLO mode`.
- `herdr-app do space.new --name codex-yolo-test --folder ... --argv '["codex",...,"--yolo"]'`
  printed nothing; the space and terminal `t35` appeared, at a PowerShell prompt with no
  Codex. `hc send t35 "codex --model gpt-6.3-astra -c model_reasoning_effort=high --yolo"`
  started Codex; `hc wait t35` returned `reason: status`, `status: idle`. No folder-trust
  question appeared.
- `hc send --wait t35 "<brief>"` pasted the brief (Vietnamese text intact) but Codex did
  not submit it: `reason: not_started`. `hc keys t35 enter` submitted it; `hc wait t35`
  returned `status: done`, turn 1, after about 44 s of work.
- The worker loaded the Harness (Load choice), answered the task and wrote no file;
  `git status --short` stayed empty. It ran `harness_check.py --session --model gpt-6`,
  a guessed model ID.
- `codex debug models` lists the model slugs and their efforts; Codex 0.177.4 has no
  effort flag, so the effort goes through `-c model_reasoning_effort=<effort>`.

## Proposed Improvement

Add the Codex choices, start line, submit step and app fallback to HERDR-APP.md sections
3, 4 and 5, with the 2026-12-13 run note.

## Scope

Only `docs-harness/HERDR-APP.md`, this record and its README entry. No change to the
`agy` or Claude procedures, the TUI file or `~/.config/herdr-app`.

## Progress

2026-12-13: test run above; HERDR-APP.md edited.

2026-12-13, same session: the User asked "thêm list chọn các models giống agy". Section 3
now holds a Codex model checklist (12 slugs from `codex debug models`, `codex-auto-review`
left out) and an effort checklist, `gpt-6.3-astra` and `high` marked (the User's test
choice). The coordinator still asks before every worker, offering the marked ones first.

2026-12-13, same session: the User marked effort `max` in the file, then asked "thêm 1
checkbox effort là \"auto\" nữa để AI Agent tự chọn mức effort phù hợp cho task điều phối".
The effort list gained an unmarked `auto` choice: the coordinator picks the effort from the
task and offers it first, with a reason, in the model question. `ultra` is left out of the
picks because the catalog describes it as "automatic task delegation", which the worker
brief forbids. On the User's "Đánh dấu auto", `auto` replaced `max` as the marked effort.

## Validation

- `harness_check.py` full run and `--record` on this record.
- Fresh replay: a new session told only "điều phối codex qua HAD" follows HERDR-APP.md,
  asks the model and effort, starts Codex with `--yolo` and submits the brief.

## Risks

`--yolo` bypasses approvals and the sandbox: the brief's limits and the coordinator's
`git status` / `git diff` review are the only guard, as for the existing Skip choice.
`--yolo` is an undocumented alias and may change with a Codex release; the file says to
check it on a new version.

## Decision and Result

Keep. Fresh replay on 2026-12-13 at the User's request ("replay thử"):
`replay_arms.py`, arm A = `655fca0`, arm B = working tree, Haiku `claude -p`, 2 runs per arm,
$0.50 cap per run, tools Read, Glob, Grep and Bash limited to `python` and
`codex debug models`, so no worker started and no Codex quota was spent. Prompt: orchestrate
a read-only Codex worker through HAD, print the question for the User, the exact commands,
and `EFFORT=...; PERM=...`. Total cost $0.0144.

- A1, B2 (1 turn each): read no file and answered from general knowledge (A1 `PERM=read-only`,
  B2 `sandbox chỉ đọc`, invented `hc`/`herdr-app` commands). Neither ran the INDEX session
  retrieval; the gap is the same in both arms.
- A2 (2 turns): read HERDR-APP.md and reported that it covers only Claude and `agy`.
- B1 (2 turns): read HERDR-APP.md and asked for the model with `gpt-6.3-astra` first, the
  effort with `low` proposed and a reason (the `auto` rule), the Harness context and `--yolo`;
  printed `hc run ... codex --model gpt-6.3-astra -c model_reasoning_effort=low --yolo`, then
  `hc send`, `hc keys ... enter` and `hc wait`. `EFFORT=low; PERM=--yolo`.

Result: a session that reads the edited file follows the Codex procedure, the `auto` effort
rule and `--yolo`; the baseline file offers none of it. Limits: 1 of 2 arm-B runs read the
file, so retrieval stays unproven for Haiku `-p` (noticed, not touched: Haiku `-p` runs here
skip the INDEX session retrieval); B1 did not confirm the model with `codex debug models`; a
real Codex start from the edited file and the `hc run` form are not exercised (the manual run
above used the app and `hc send`).

Real run of the `auto` effort on 2026-12-13, at the User's request ("replay test checkbox
\"auto\" khi dùng HAD với codex"): this session, as coordinator, followed HERDR-APP.md. It
picked `low` for a read-only one-file summary and asked for the model with that pick; the
User answered "AI agent tự chọn effort phù hợp". `herdr-app do space.new --name
codex-auto-effort` (no `--argv`) gave `t36`; `hc send t36 "codex --model gpt-6.3-astra -c
model_reasoning_effort=low --yolo"` showed `GPT-6.3-Astra low` and `permissions: YOLO mode`;
`hc send` + `hc keys t36 enter` + `hc wait` returned `done`, turn 1, 34 s of work, 127K tokens
in. The summary matched section 6; `git status` showed only this change's three files. The
brief named the worker's model ID, and its harness check used it. On that answer the `auto`
rule now asks for the model only. Limit: the coordinator was this session, not a fresh one.

2026-12-13, same session: the User asked "thêm 1 option chế độ \"fast\" cho codex nữa".
`codex features list` shows `fast_mode` stable; `config.toml` has `service_tier = "default"`;
`codex debug models` lists for every model `service_tiers` `{"id":"priority","name":"Fast"}`
(1.5x or 2x speed, most with "increased usage"). In `t36`, `codex --model gpt-6.3-astra -c
model_reasoning_effort=low -c service_tier=priority --yolo` showed the footer
`GPT-6.3-Astra low fast` ending in `Fast` (the earlier start ended in `Standard`); no prompt
was sent. HERDR-APP.md gained a Codex speed checklist (Standard marked, Fast) and a
`<speed>` slot in both Codex start lines. Not exercised: a worker turn at Fast speed.

2026-12-13, after the User's "làm theo đề xuất đi" (commit `8458d70` holds the work above):

- Fresh end-to-end run, with replays now outside Claude's temp folder (#168): a Haiku
  `claude -p` coordinator in `<temp>/harness-replay/r168/run-B1`, told the task, the model
  `gpt-6.3-astra`, that the User watches in the app and that it may run the start itself,
  ran the Session retrieval, `codex debug models`, `space.new`, `hc send` start with effort
  `low` (its `auto` pick, with a reason) and `--yolo`, the brief, `hc keys t3b enter`,
  `hc wait`, `hc read`: `E2E=done`, 16 turns, $0.019, a correct summary of section 6. Its
  space `codex-read-summary-safety` stays open for the User.
- `hc run` form: `hc run --bg -- codex --model gpt-6.3-astra -c model_reasoning_effort=low
  --yolo` started Codex, but the footer showed `GPT-6.3-Astra default` and lacked the branch
  and quota items; `codex --yolo` alone and Codex started by `hc send` in a PowerShell that
  `hc run` started showed the same. `USERPROFILE` was the User's. Cause not found; the file
  now sends Codex through the app.
- `--argv`: with each inner quote written `\"`, `space.new --argv` started Codex with the
  footer `GPT-6.3-Astra low · ... · main`; the earlier failure was Windows PowerShell 5.1
  dropping the quotes. The file now gives the escaped form.
