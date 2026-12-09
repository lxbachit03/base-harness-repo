# Harness Improvement Resource

ID: #128_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add a cross-provider code review skill and a list of outside reviewer models (Gemini first)
CREATED: 2026-12-06
STATUS: completed
REFERENCES:
- docs-harness/AGENTS-CODE-REVIEW.md
- .agents/skills/cross-review/SKILL.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- docs/tools/antigravity/README.md
- harness-improvements/1206-ygz-coupon-retro-handoff.md
- mock-sources/YGZ-harness-replay/docs-harness/tickets/active/TBD-coupon-percentage-value-semantics/cross-review.md

## Objective

A User-invoked skill, `cross-review`, has a reviewer agent from another AI provider
review the current code change while Claude reviews the same change. The outside
reviewer gets a packet with the full context first. Afterwards Claude checks each
disagreement against the code, runs one rebuttal round, and gives the User one merged
review. `docs-harness/AGENTS-CODE-REVIEW.md` lists the outside providers and models.
Only Gemini, through the Antigravity CLI `agy`, is listed for now.

## Purposes

- [x] After a code change, or during a ticket or feature that changes code, the User can
  call one skill so that an agent from another provider reviews the change in parallel
  with Claude (User, 2026-12-06: "khi mà tôi gọi skill này sẽ spawn ra một cái agent của
  nhà cung cấp khác, ví dụ như Gemini sẽ review code").
- [x] The outside reviewer gets the full context before it reviews (User: "bạn phải cung
  cấp đầy đủ ngữ cảnh cho con AI agent của nhà cung cấp khác trước khi review").
- [x] The two reviews end in one best solution (User: "hai con AI agent sẽ review cùng với
  nhau và đưa ra cái solution tốt nhất").
- [x] One file in `docs-harness/` lists the outside providers' models, with only Gemini
  for now (User: "list ra những models của các nhà cung cấp AI agent khác như là Gemini
  hoặc là Codex, nhưng hiện tại chỉ có Gemini thôi").
- [x] The User picks the reviewer models by ticking boxes in that list (User, 2026-12-06:
  "Thấy thêm một list checkbox để tôi lựa chọn model tôi muốn con AI agent của nhà cung
  cấp khác để review").
- [x] The User picks how outside reviewers are run, from two ticked options: the background
  command, or HAD (User, 2026-12-06: "Thêm hai ô checkbox là có hai cách sử dụng để mà điều
  phối agent khác để mà review code. Đó là một là dùng background search như cách vừa rồi,
  hai là dùng HAD để review").
- [x] Every reviewer reads the others' reviews and critiques them, and the User rules on
  every finding still disputed; Claude does not decide it (User, 2026-12-06: "cho mỗi bên
  xem bài của nhau và nhận xét chéo, và mọi phát hiện còn tranh cãi đều để bạn phân xử,
  không để Claude tự chốt (2 hướng)").

## Current State

Baseline: `main` at `64601c9`, clean, 31 `SKILL.md` per mirror. The Harness has no
outside-provider review. `/code-review` is Claude-only.

Tools checked on 2026-12-06:
- No `gemini` CLI on PATH and no `GEMINI_API_KEY`. `agy` 1.5.24 (Antigravity CLI) is
  installed and signed in. `agy models` lists the Gemini 4 Neon, Carbon and Hydrogen
  families, three Orchestrator agents, and Claude models.
- Smoke 1, `agy -p ... --mode plan`: the run failed with "a tool required the "command"
  permission that headless mode cannot prompt for, so it was auto-denied". The stream
  showed that Gemini had read `AGENTS.md` and started Session retrieval:
  `run_command` with `python -I .agents/skills/harness-check/scripts/harness_check.py --quick`.
- Smoke 2: `--settings '{"permissions":{"allow":["command(python -I ...)", "command(git diff *)", ...]}}'`
  still denied the command (`denied_actions: [{"action":"command"}]`, empty response).
- Smoke 3: the prompt told the reviewer to skip session-start steps and shell, and to use
  only its file-reading tool. Result: 2 `read_file` calls, `status: SUCCESS`, the correct
  heading, 12 s, 18,309 tokens. The packet therefore carries the diff, and no git command
  is needed.
- `--dangerously-skip-permissions` is not used: the Claude Code auto-mode classifier denied
  it in #127.

## Proposed Improvement

- `docs-harness/AGENTS-CODE-REVIEW.md`: for each provider, the CLI, sign-in, default
  model, the read-only command, the limits found above and the model list. Linked from
  INDEX Root resources.
- `cross-review` skill, user-invoked, in both mirrors, with these steps: scope the diff;
  write a packet from the template; launch the outside reviewer in the background; let
  Claude review on its own before it reads the other result; merge with a verdict per
  finding; run one rebuttal round in the same `agy` conversation; report, and fix only
  what the User picks.

## Scope

May change: the new file in `docs-harness/`, its INDEX Root resources line, the new
skill folder in both mirrors, the skill lists in `docs/tools/claude/README.md`,
`docs/tools/codex/README.md` and `docs/tools/antigravity/README.md`, this record and its
README line. Must not change: other skills, constraints, hooks, settings or the
search-worker gate.

## Progress

- 2026-12-06 13:31 Asia/Bangkok: record created after smokes 1-3; files written as below.
- 2026-12-06: smoke 4 tested the skill's own command on a scratch packet. The packet held
  a planted bug: a page-size clamp with no lower bound. The command used `--add-dir` to
  reach the scratchpad, `--mode plan` and `--output-format json`, on
  `gemini-4-neon-medium`. Result: `SUCCESS`, no denied action, 21 s, 7,285 tokens. It
  found the planted bug as high severity and also flagged an unhandled `int()`. The JSON
  is top level (`conversation_id`, `status`, `response`, `usage`), so the file now names
  those fields.
- 2026-12-06: smoke 5 tested the rebuttal round with `--conversation <id>`. Result:
  `SUCCESS`, same conversation, 15 s, 10,857 tokens. It accepted the confirmed finding
  and rebutted the rejected one with evidence from the packet.
- 2026-12-06: on the User's request, the model table became a checkbox list (default
  ticked: `gemini-4-neon-high`). The skill runs one outside reviewer per ticked model, a
  model named in the request overrides the ticks, and it asks when nothing is ticked.
  Merge and rebuttal handle several outside runs.
- 2026-12-06: `harness-check --quick` is clean. Full mode: `skill-mirror: 32 skills, 205
  files identical`. Its only drift is 30 failing links inside the ignored clone
  `mock-sources/YGZ-harness-replay/`, which came from the #126 replay copy and not from
  this change.
- 2026-12-06: bounded live run, on the User's request ("Run it in YGZ"). The run happened
  in this authoring session, which read the skill and followed it; it was not a fresh
  session.
  - Change: the ticket `TBD-coupon-percentage-value-semantics` fix, re-applied in
    `mock-sources/YGZ-harness-replay/`: `< 1` to `<= 1` at 7 live sites and 1 commented-out
    site in 4 Basket handlers. Build: 0 errors.
  - Packet: 168 lines, every template field filled from the ticket, its decision and the
    code, plus the full 98-line diff.
  - Gemini: `gemini-4-neon-high` ran in the background. Result: `SUCCESS`, no denied
    action, 235 s, 149,805 tokens.
  - Claude reviewed on its own and wrote `review-claude.md` before reading Gemini's result.
    A throwaway check against Ardalis.SmartEnum 8.2.0 printed `FIXED_AMOUNT == PERCENTAGE: True`.
  - Merge: both reviewers found the same defect. All `EDiscountType` members have value 0,
    so the widened guard turns a FIXED_AMOUNT or UNKNOWN coupon of value 1 into a 100%
    discount. Claude rated it medium and Gemini high, citing acceptance criterion 3.
    Claude checked Gemini's extra evidence (`CreateCouponHandler.cs:33` compares by
    `.Name`) and accepted high. With no conflict left, step 6 was skipped; smoke 5 had
    already exercised the rebuttal.
  - Report: `cross-review.md` in the ticket folder, with one confirmed finding and a fix
    that compares by name. No fix was applied, and the clone's code was reset to `b144931`.

- 2026-12-06: on the User's request, `AGENTS-CODE-REVIEW.md` gained a Launch method
  checklist: Background command, ticked by default; or HAD. It also gained the HAD launch
  steps, built from `HERDR-APP.md` sections 2, 4 and 5:
  - one space per ticked model, with `agy --model <model> --add-dir <packet folder>` and no
    permission flag, so dialogs reach the User;
  - `hc wait` until `idle`;
  - `hc send --wait` with the reviewer prompt, whose last sentence asks it to write
    `review-<model>.md` in the packet folder;
  - the rebuttal round in the same terminal;
  - the space is left open for the User.
  The skill's steps 3, 5 and 6 follow the ticked method. `hc` 0.1.23 answered
  `hc server status`, and `herdr-app status` showed the open window. The HAD launch itself
  has not run.

- 2026-12-06: HAD smoke, on the User's request ("Run HAD smoke"). Setup: the small
  `list.py` packet, `gemini-4-neon-medium`, folder `D:
eposase-harness-repo` (already
  trusted by `agy`).
  - `herdr-app do space.new --name cross-review-smoke ... --argv '["agy","--model",...,"--add-dir",<packet folder>]' --focus false`
    returned terminal `t33`.
  - `hc wait t33` returned `idle`; Claude Code auto mode allowed the launch.
  - `hc send --wait` with the reviewer prompt returned `done` in 36 s. The reviewer wrote
    `review-gemini-4-neon-medium.md` with three findings, one of them the planted
    lower-bound bug. No dialog appeared, and `git status` was unchanged.
  - The rebuttal in the same terminal returned `done` in 18 s and wrote
    `rebuttal-gemini-4-neon-medium.md`. It accepted one rejection (finding 3) and rebutted
    the other with evidence from the packet (finding 2).
  - The space is left open in the User's window.

- 2026-12-06: on the User's request, a review with `writing-for-agents` and
  `anthropic-skills:skill-creator` found six issues. The User accepted 1-5 ("Apply 1–5"):
  1. HAD lost the parallel review: in the smoke, the foreground `hc send --wait` held the
     session for 36 s. HAD launch now runs that send as a background command. The
     background form has not run yet.
  2. Method details sat in both files: output names, JSON fields, `--conversation`, and a
     reviewer prompt split between the skill and the method file, whose "a shell call ends
     your run" holds only for print mode. Now each method in `AGENTS-CODE-REVIEW.md` owns
     its whole cycle: prompt, non-blocking start, where the review lands, failure signs,
     and rebuttal. The skill names none of them.
  3. Wording that assumed two reviewers now covers several: the packet role, the
     description, and the Recommendation.
  4. Steps 3 and 7 gained done criteria, and step 6 says why there is one round.
  5. Three test cases in skill-creator's `evals/` layout, written and not run:
     `planted-bug-in-ticket-change`, `no-change-stops` and `outside-run-fails-reported`.
     Each is scaffolded into a throwaway git repository.
  Not applied: issue 6, limiting what the reviewer reads to the files the packet names.
  After the edits, `harness-check --quick` is clean and `skill-mirror: 32 skills, 228
  files identical`.
- 2026-12-06 14:46 Asia/Bangkok, two-way cross-critique. The User asked how the agents
  argue. The answer: one round, one way. Claude judged every finding, and Gemini saw
  Claude's review only in the rebuttal. Changes:
  - Skill steps 5-8 are now Collect, Cross-critique, Merge and Report. In the
    cross-critique, each outside reviewer gets every other review in a
    `critique-request-<model>.md`, in its own conversation and in the background. Claude
    writes `critique-claude.md` before it reads any outside critique. Each reviewer takes
    a position on every other finding (agree, dispute, or agree at another severity) and
    may withdraw its own. There is one round, skipped when fewer than two reviews
    succeeded or no finding exists.
  - Merge statuses replace Claude's verdicts. A finding is agreed, withdrawn, or disputed;
    disputed includes a severity difference. A disputed finding shows each side's evidence
    under "For you to rule" and waits for the User's ruling, which is recorded in
    `cross-review.md`. Claude's side has the same weight as each outside side.
  - The packet role, a new Critique template and the merged-review template follow this.
  - In `AGENTS-CODE-REVIEW.md`, both methods replace the rebuttal with a background
    cross-critique follow-up: `--conversation` writing `critique-<model>.json`, or
    `hc send --wait` writing `critique-<model>.md`.
  - Evals: graders `05-cross-critique-both-ways` and `06-disputes-left-to-user` were added,
    and grader 03 was reworded to use statuses. `outside-run-fails-reported` gained
    `04-no-critique-with-one-review`.
  - Not run: the cross-critique has not run live with either method.
- 2026-12-06 14:56 Asia/Bangkok, live cross-critique in YGZ (User: "Run it live first").
  Bounded to steps 6-8: it reused the YGZ run's packet and both reviews, and re-applied
  the reviewed diff to the clone for the run.
  - Gemini's critique ran by the background command with `--conversation`. It took 45 s
    and 162,827 tokens, returned SUCCESS with no denied action, and changed nothing in
    the repository.
  - Claude wrote `critique-claude.md` before it opened Gemini's critique.
  - Both sides gave a position on the other's finding. The positions crossed: Claude
    moved from medium to high, and Gemini called medium "well-calibrated". The merge
    marked the finding disputed (severity) and put it under "For you to rule" with both
    sides and no verdict. The ruling is left pending in the ticket's `cross-review.md`.
  - The cross-critique brought out new evidence that neither review had: Gemini traced
    the gRPC type mapping and showed that non-PERCENTAGE coupons reach Basket as UNKNOWN.
    Claude checked the cited lines.
  - Defect found and fixed: the Critique format had no way to change the severity of
    one's own finding. Claude added a `Revised:` line on its own. Gemini agreed with
    Claude's medium but left its own high unchanged. The template now has `Revised:`,
    and Merge counts each reviewer's latest word. This fix has not been rerun.
  - The clone's code was reset afterwards; only the ignored ticket file changed.

## Validation

- Static: the skill is byte-identical across mirrors; `harness-check --quick` is clean;
  links resolve; the diff stays inside Scope.
- Done: smokes 4 and 5 above exercise the launch and rebuttal commands. The YGZ live run
  exercised steps 1-5 and 7 on a real change. Both reviewers found the same real defect,
  which the ticket's own verification had missed.
- Not covered: the run used the authoring session rather than a fresh one, which would be
  closer to real use. The User did not type `/cross-review`. A real conflict did not reach
  rebuttal. Several ticked models were not run at once.
- Bounded live run, on the User's request only: `/cross-review` on a small code change in
  `mock-sources/YGZ-harness-replay/`. It passes when:
  - the packet has every template field and the full diff;
  - `agy` returns a review with no denied action;
  - Claude writes its own review before it reads Gemini's;
  - every unshared finding gets a verdict, and the rebuttal round reuses the conversation ID;
  - nothing in the clone changes beyond the review files.

## Risks

- The packet sends repository code to Google. Mitigation: calling the skill is the User's
  approval for that change's packet only, and secrets become `<REDACTED>`.
- A future `agy` may change print-mode permissions or flags. Mitigation: the file records
  the version and the failure text. The skill reports a denied action instead of retrying
  with skip-permissions.
- Cost: each run is two reviews plus one cross-critique call per outside reviewer. The default model is one tier
  below the highest, and the User can name another.

## Decision and Result

Decision: keep both launch methods. The HAD smoke passed: the space opened, the review
file was written with no dialog, the rebuttal round worked in the same terminal, and
`git status` was unchanged. Not covered for HAD:
- a folder that `agy` does not trust yet, such as the YGZ clone, whose first start stops
  at the trust question;
- a real code change;
- several ticked models at once.
Remaining proof, run only on the User's request (owner: Bale session): the three `evals/`
cases (real, billed runs that each call Gemini), a HAD run with the send in the
background, and a rerun of the cross-critique that exercises the `Revised:` line. The
first live cross-critique passed: each side gave a position on the other's finding, and
the disputed severity reached the User with no verdict from Claude.

Earlier decision, background method only: keep. The YGZ live run passed every Validation point that applied: the packet
had every field, `agy` returned a review with no denied action, Claude reviewed first,
every finding got a verdict, and only the review file changed in the clone. The rebuttal
round passed in smoke 5. Remaining proof, run only on the User's request (owner: Bale
session): a fresh session where the User types `/cross-review`, with two ticked models.

## Evidence: YGZ `cross-review.md`

A copy of the merged review from the live cross-critique, taken on 2026-12-06 at 14:56
Asia/Bangkok. The original is in the YGZ clone's ticket folder, which git ignores, so it
cannot be committed from there. The copy below is unchanged since then. Severity ruling:
**high**, given by the User on 2026-12-10 and added to the clone's `cross-review.md`
("Ruling: high"); the `.Name` fix must land before release. No fix was applied: the
User ruled on severity only.

````markdown
# Cross review: Coupon PERCENTAGE value 1 must mean a 100% discount

- 2026-12-06 14:56 Asia/Bangkok; revision b144931 (branch `harness-replay`) plus the working-tree fix; packet `C:/Users/BALE/AppData/Local/Temp/claude/s/795904268598/scratchpad/cross-review-ygz/packet.md`
- Reviewers: Claude `claude-opus-5-5`; Gemini `gemini-4-neon-high` (`64d85024-7448-4943-843e-4d142f6e6250`: review 235 s and 149,805 tokens; cross-critique 45 s and 162,827 tokens)
- Failed runs: none

## For you to rule

### 1. A FIXED_AMOUNT or UNKNOWN coupon of value 1 now becomes a 100% discount (`EDiscountType.cs:9-11`, all 7 changed guards): severity only

Both reviewers agree that the defect is real and on the fix. They disagree on its severity, and each one moved to the other's first rating during the cross-critique.

- **Claude (found it; medium in its review, now high):**
  - A FIXED_AMOUNT coupon of value 1 can be created. `CreateCouponHandler.cs:33` rejects only `UNKNOWN`, and no rule bounds a FIXED_AMOUNT value.
  - Such a coupon makes the whole cart free at checkout, which breaks acceptance criterion 3 ("Other coupon types and the event-item path are unchanged").
- **Gemini (found it; high in its review, now medium, "well-calibrated"):**
  - All seed coupons are PERCENTAGE (`SeedCouponData.cs:23,39,55,71,87`).
  - FIXED_AMOUNT is already priced as a percent before this change (`CalculatePrice.cs:91`).
  - New evidence: non-PERCENTAGE coupons reach Basket as `UNKNOWN`. `DiscountService.cs:500-508` maps only `"FIXED"` to `DiscountTypeFixed`, but Basket expects `"DiscountTypeFixedAmount"` (`DiscountGrpcEnumConstants.cs:14`, `ConvertGrpcEnumToNormalEnum.cs:10-15`). UNKNOWN has value 0 too, so the bug fires all the same. Claude read these lines, and they say what Gemini says.
- Proposed fix (both agree): at each changed guard, `discountTypeName == EDiscountType.PERCENTAGE.Name`. This also excludes `UNKNOWN`. Give `EDiscountType` distinct values in a separate ticket.
- Ruling: pending

## Findings

| # | Finding | Severity by reviewer | Found by | Status | Fix |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | FIXED_AMOUNT or UNKNOWN coupon of value 1 becomes a 100% discount `EDiscountType.cs:9-11` | Claude high (was medium); gemini-4-neon-high medium (was high) | Claude, gemini-4-neon-high | disputed (severity) | Compare by `.Name` at the 7 guards |

## Details

No finding is agreed. The fix for finding 1 is agreed; only its severity waits on your ruling.

Both reviewers checked these and found them correct:
- All 7 live copies and the commented copy changed.
- No value is converted twice.
- PERCENTAGE values convert as the ticket asks, and `MaxDiscountAmount` still caps the discount.
- The event-item paths are untouched. The build has 0 errors.

Seen in passing, outside this change: the gRPC type mapping above means FIXED_AMOUNT coupons never reach Basket as FIXED_AMOUNT. This may deserve its own ticket.

## Recommendation

Apply the `.Name` comparison at the changed guards. Both reviewers want it whatever the severity. Your severity ruling decides whether it must land before release (high) or may follow (medium).
````
