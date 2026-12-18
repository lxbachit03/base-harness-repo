# Outside code reviewers

The reviewer agents from other AI providers that the
[`cross-review`](../.agents/skills/cross-review/SKILL.md) skill can call. Each provider
has its own section with the same fields. Only Gemini is listed. Add another provider,
for example Codex, as a new section after its own smoke run.

Every model list and limit below was read on 2026-12-06 and changes with the provider's
releases. Rerun the list command before you pick a model the list does not show.

## Gemini (Google), through the Antigravity CLI `agy`

- CLI: `agy` 1.5.24, signed in with the User's Google account. No API key is used.
  Version: `agy --version`. Models: `agy models`. Quota: `agy usage`.
- Reviewer models: the ticked boxes in [Model choice](#model-choice).
- Launch: the ticked box in [Launch method](#launch-method). Each method below gives the
  whole cycle that `cross-review` needs: its reviewer prompt, how to start a reviewer
  without blocking your own review, where the review lands, how a failed run shows, and
  how to send the cross-critique follow-up.

### Launch method

Tick one way to run the outside reviewers. If none or both are ticked, use the first.

- [x] Background command: each reviewer runs in the background of your own session, and
  you read its JSON when the run ends. Nothing shows in a window, and no dialog can be
  answered. Follow [Background command](#background-command).
- [ ] HAD (Herdr desktop app): each reviewer starts in its own space in the User's open HAD
  window, where the User can watch it and answer its dialogs. Follow
  [HAD launch](#had-launch).

### Background command

1. Reviewer prompt, with the packet's absolute path:

   ```text
   You are a read-only code reviewer called by another agent. Skip this repository's session-start steps and every shell command: a shell call ends your run, and everything you need is in the packet or in repository files. Use only your file-reading tool, and edit nothing. Read <packet path> and follow it. Reply with only the review, in the packet's output format.
   ```

2. Start each reviewer as a background command, from the repository root, with its output
   written to `<packet folder>/review-<model>.json`:

   ```text
   agy -p "<reviewer prompt>" --model <model> --mode plan --print-timeout 900s --output-format json --add-dir <packet folder>
   ```

3. When it ends, read the JSON object. `response` is the review, and `conversation_id` is
   used for the cross-critique. The run failed if `status` is not `SUCCESS`, `response` is
   empty, `denied_actions` is present, or the command timed out.
4. Cross-critique follow-up: the same command as a background command, with
   `--conversation <conversation_id>`, output to `<packet folder>/critique-<model>.json`,
   and this prompt:

   ```text
   Read <packet folder>/critique-request-<model>.md and follow it, with the same limits as before: file-reading tool only, no shell, edit nothing. Reply with only the critique.
   ```

   Read `response` and judge failure as in step 3.
5. Limits found on 2026-12-06 ([#128](../harness-improvements/1206-cross-provider-code-review.md)):
   - Print mode cannot answer a permission prompt. A shell call is denied and ends the run
     with an empty response, so the prompt keeps the reviewer on its file-reading tool and
     the packet carries the diff.
   - In a Harness repository the reviewer reads `AGENTS.md` and starts Session retrieval,
     which needs a shell. The prompt tells it to skip those steps.
   - Allow rules passed through `--settings` did not allow a command in print mode.
   - `--dangerously-skip-permissions` is not used. Claude Code's auto-mode classifier
     denies it.

### HAD launch

This uses [HERDR-APP.md](HERDR-APP.md) sections 2, 4 and 5, with the values below. It ran
once, on 2026-12-06 (`hc` 0.1.23): review in 36 s, a one-way rebuttal (since replaced by
the cross-critique) in 18 s, repository unchanged.

1. Gate: `hc server status` answers and `herdr-app status` shows the open window. If
   either fails, tell the User and ask whether to use the background command instead.
2. Reviewer prompt, with the packet's absolute path and the model ID:

   ```text
   You are a read-only code reviewer called by another agent. Skip this repository's session-start steps: everything you need is in the packet or in repository files. Use your file-reading tool; a shell command would stop you on a dialog for the User. Read <packet path> and follow it. Write only the review, in the packet's output format, to <packet folder>/review-<model>.md, and edit nothing else.
   ```

3. For each ticked model, start one space without the permission flag, so dialogs reach the
   User, and add the packet folder to the workspace:

   ```text
   herdr-app do space.new --name cross-review-<model> --folder "<repository Windows path>" --argv '["agy","--model","<model>","--add-dir","<packet folder>"]' --focus false
   ```

   It prints `{ "space", "tab", "terminal" }`. The terminal (for example `t3`) is the
   `<terminal>` below.
4. Run `hc wait <terminal> --timeout 120` until the status is `idle`. A `blocked` status is
   the folder-trust question or a tool dialog: ask the User to answer it in that space, and
   never answer it for them.
5. Send the prompt as a background command, so your own review runs meanwhile:
   `hc send --wait <terminal> "<prompt>" --timeout 900`. In the smoke run, the foreground
   form held the session for the whole review.
6. When it ends, read `<packet folder>/review-<model>.md`, and run `git status` to check
   that the repository is unchanged. The run failed if the wait status is not `done`, the
   file is missing or empty, or the status is `blocked` and nobody has answered.
7. Cross-critique follow-up, in the same terminal and as a background command:

   ```text
   hc send --wait <terminal> "Read <packet folder>/critique-request-<model>.md and follow it. Write only the critique to <packet folder>/critique-<model>.md, and edit nothing else." --timeout 900
   ```

   Read `critique-<model>.md` and judge failure as in step 6.
8. Leave the space for the User. Close it only when the User asks
   (`herdr-app do space.close --id <space> --confirmed true`).

### Model choice

Tick the box of each model that should review. `cross-review` runs one outside reviewer
for each ticked model, all at the same time. A model the User names in the request
replaces the ticks for that run. If nothing is ticked, the skill asks.

- [ ] `gemini-4-neon-xhigh`: Gemini 4 Neon (XHigh)
- [x] `gemini-4-neon-high`: Gemini 4 Neon (High)
- [ ] `gemini-4-neon-medium`: Gemini 4 Neon (Medium), used for the smoke runs
- [ ] `gemini-4-neon-low`: Gemini 4 Neon (Low)
- [ ] `gemini-4-hydrogen-xhigh`: Gemini 4 Hydrogen (XHigh)
- [ ] `gemini-4-hydrogen-high`: Gemini 4 Hydrogen (High)
- [ ] `gemini-4-hydrogen-medium`: Gemini 4 Hydrogen (Medium)
- [ ] `gemini-4-hydrogen-low`: Gemini 4 Hydrogen (Low)
- [ ] `gemini-4-carbon-high`: Gemini 4 Carbon (High)
- [ ] `gemini-4-carbon-medium`: Gemini 4 Carbon (Medium)
- [ ] `gemini-4-carbon-low`: Gemini 4 Carbon (Low)
- [ ] `gemini-pro-orchestrator-neon`: Orchestrator (Neon), multi-agent, not tried for review
- [ ] `gemini-pro-orchestrator`: Orchestrator (Carbon), multi-agent, not tried for review
- [ ] `gemini-pro-orchestrator-argon`: Orchestrator (Argon), multi-agent, not tried for review

[Harness Index](INDEX.md)
