# pstack 0.15.51: full trial

Run on 2026-12-26 against [`cursor/plugins@3f7f415`](https://github.com/cursor/plugins/tree/3f7f415a493a0d5d42c8a178469f0146e8e7f6a1/pstack), the generated Claude Code tree, on Windows 11 and in an Ubuntu 24.04 container. Trial agents ran Sonnet 5.6 (the User's choice for coding sessions) in seven disposable copies of this repository at `25ade21`, with no remote. The human side was simulated and is marked so. Skills were read and followed from disk, because 59 of 60 refuse automatic invocation.

"Value" is the judgment of the agent that ran the feature, compared with what it would have done without it. Only the `leasequeue` comparison had a control arm.

## 1. Install and hosts

| Host | Result |
|---|---|
| Claude Code | Plugin installed in a temporary config folder. `claude plugin details` projects 3,598 always-on tokens, but it also counts skills whose description never loads. 59 of 60 set `disable-model-invocation: true`; the visible text is one skill and two agents, 836 bytes. |
| Codex, OpenCode | Not documented by pstack. Not installed. |
| Antigravity | `agy plugin validate` reports a Claude Code plugin and skips `poteto-agent`: "Invalid model tier claude-opus-5-5-xhigh-fast". |

`setup-pstack` ran with a redirected home. It writes a 644-byte rule that every later Claude Code session loads. Under a Claude parent model the "judge from another vendor" can never run, and the panel of three collapses to two; setup does not say so.

Name clash with this repository's skills: only `blast-radius`, which is already an adapted copy.

## 2. Controlled comparison on one task

Task: check a 120-line Python lease queue against six written guarantees. Three defects were seeded: a late `ack` completes a later claim (G2), revoked work restarts under a new grant (G3), and float rounding in a budget split (G6). Four Sonnet 5.6 agents, one run each, same prompt, different skills. The answer key stayed outside their folders. All four ran as subagents of one session, so their isolation rests on instructions.

| Arm | Defects found | What found them first | Evidence for the guarantees that hold |
|---|---|---|---|
| No skill | 3 of 3 | Plain reading | Own induction script and a search of the real class (60,999 states) |
| pstack `create-formal-verification-skill` | 3 of 3 | Plain reading | TLC within bounds (7,795,267 states) and a state comparison between model and class |
| This repository's local skills | 3 of 3 | Plain reading | Lean proofs over every call history for one job (reduction argued by hand), TLC, and a state set identical to the real class (13,109 states) |
| agent-formal-verify | 3 of 3 | Plain reading | TLC within bounds; Lean model matched production on 3,011 vectors |

- No checker found a defect that reading had missed. pstack's generated-input test did find a smaller failing case for G6, below the size where reading had expected failures.
- One run per arm and a ceiling score: this says nothing about which method finds more defects on harder code.
- pstack was the only arm that left a reusable project skill with a sync commit, and the only one then tested on a changed version.

`maintain-formal-verification-skill`, on a planted `>=` to `>` change in lease expiry (not blind: the same agent wrote the change): noticed through the diff and through the failing conformance script. TLC alone still passed, because the model has no clock. The stale script printed "G2 holds", which was false. The skill's rule to read the diff before judging prevented a wrong conclusion.

## 3. Verification family

| Feature | Status | Result |
|---|---|---|
| create-verification-skill | ran | Made a verify skill for `harness_check.py`. Its rule to run the recipe once before hand-over caught two faults in the draft: a clone that fails on long Windows paths, and an expected message that the program never prints. It proves only one feature, and it writes to `.claude/skills` only, which breaks this repository's mirror check. |
| maintain-verification-skill | ran; PR step needs a remote | Found a planted renamed flag and a planted regression, and kept them apart: map fixed, product bug reported. It missed a mutant that ignores line numbers, since no recipe probes that. |
| create-formal-verification-skill | ran | See section 2. |
| maintain-formal-verification-skill | ran | See section 2. |
| statechart, TLA+ | ran | Native Windows, TLC 1.7.4. WorkerAuthority: 30,487 states, all rules hold, 5 s. A deliberately weakened check: broken in 4 steps, 6 s, 29,515 states, with a readable path. EpochRegrant: 19-state chart. A `--view` file gave a 4-state diagram with Vietnamese labels. |
| statechart, [issue #1434](https://github.com/cursor/plugins/issues/1434) | not reproduced | The reporter's nine-line example (extends FiniteSets, Sequences, TLC) and a similar model worked on Windows and Linux with TLC 1.7.4. |
| statechart, Lean | ran in Linux only | Lean 4.34.1. Two theorems of this repository's Permission Epoch proof: exit 0 in 25 s and 22 s (plain `lean`: 4 s). A proof with `sorry`: exit 1 with "1 unproven path". Lean 4.36.0, this repository's version, is refused with exit 2, and no pinned Windows download exists. |
| blast-radius | ran | High value. It showed that a small "simplification" let findings written with `*` or numbered bullets pass unchecked, which the verify skill had missed. The local copy is better here: it covers documentation and skill copies and forbids unrequested tests. The one extra upstream part is a review by several models. |
| interrogate | ran, 2 seats of 3 | The best step of the bug-fix run. It proved a regression that the fix itself had introduced and that a 16-case comparison had missed. About 5 minutes and 160,000 tokens for two reviewers. |
| prove-it-works, show-me-your-work | ran | The old-against-new comparison on the real program found one defect. The decision log had modest value; its transcript audit and other-vendor review could not run. |
| benchmark-checklist | ran | `harness_check.py --quick`: warm median 0.849 s and 0.818 s (n=10 twice), 2.9 s cold. The first single measurement alone would have been 3.4 times too high. The commands it names (`uptime`, `strace`, `perf`) are missing on Windows. |
| tdd | ran to its skip path | No test suite, and this repository forbids unrequested unit tests. |

## 4. Rules and habits

| Feature | Status | Result |
|---|---|---|
| correct | ran | Mined 262 commits, found four in which `.agents/skills` and `.claude/skills` drifted apart, and built a commit check that fails on all four and passes on the current commit, 0.4 s. |
| no-prose | ran | Cut three instruction files from 23,746 to 20,763 bytes. The first pass deleted the only route to two project constraints, and a literal reading would have deleted text that a check reads. The blinded comparison (one run per arm instead of three) hit a ceiling and shows nothing. |
| reflect | ran without transcripts | Two useful lines. Weaker than `harness-retro`. |
| automate-me | partial | Drafted from Git history only; transcripts were off limits. It repeats rules already written here. |
| typescript-best-practices | ran | No finding on the one TypeScript file. |
| no-comments | ran | Nothing to flag, 67,000 tokens. It has no early exit for a diff without comments. |

## 5. Understanding and writing

| Feature | Status | Result |
|---|---|---|
| how, why, teach | ran | Good. `how` found real false denials and bypasses in this repository's search hook. `teach` gave the clearest answer, by growing one diagram a part at a time. `why` makes the agent state what the record does not answer. |
| sharpen, reframe | ran | `sharpen` adds an outside check and a stop condition to a prompt. `reframe` is too large for a small question. |
| bro, in-your-own-words, ketchup, poteto-help | ran | Little or nothing beyond a plain request. `poteto-help` recommends duplicates of local skills. |
| recall | partial | Git only; transcripts and trackers were off limits. |
| figure-it-out | ran, design only | Moderate. |
| technical-writing, unslop | ran | English-only rules. On Vietnamese text only the structural ones apply. |

## 6. Workflow and delegation

| Feature | Status | Result |
|---|---|---|
| poteto-mode: bug-fix | ran | Fixed a real defect: the Z3 helper printed only the first of several answers. Reproduction first, the old-against-new comparison and `interrogate` earned their cost. `why`, `tdd`, comment review and delegating a 30-line edit did not. |
| poteto-mode: investigation, refactoring | ran | Low, and low to moderate. Pinning the behaviour first was the useful part. |
| architect, arena, swarm | ran | `arena` merged two attempts at a 20-line script, each with one defect the other lacked, for about 250,000 tokens. `swarm` repeated what the link check already does. Its cloud workers map to worktrees of the session's repository, which would be the wrong repository when the target is elsewhere. |
| ketchup-video | ran with a substitute | Animated PNG, because no `ffmpeg` was on the path. |
| worktree-cleanup | audit only | `worktree-audit.sh` cuts paths at a space and never sees Claude Code chats, so it can call a worktree in use `safe` ([#1580](https://github.com/cursor/plugins/issues/1580)). |
| visual-parity | partial | Byte comparison of two renders. The control skill it calls ships in another plugin that is not offered for Claude Code. |
| opening-a-pr | text only | Needs a GitHub remote. |
| babysit, shipping, autopilot-full, autopilot-stack, watch-pr | not run | Need a GitHub remote with pull requests, `bun`, and for the autopilots Cursor cloud agents. |
| make-bot-ui | not run | Needs a Cursor or Grok Bot account, a webhook key and Tailscale. On Claude Code the adapter skips the steps that would create them. |
| benny | not run | Cursor Automations, Slack and a tracker. Not in the Claude Code build. |

## 7. The other playbooks

| Playbook | Status | Result |
|---|---|---|
| perf-issue, hillclimb | ran | `harness_check.py` in the copy: 2.33 s to 1.90 s (median, n=11, no overlap), identical output. The target of 25% was missed. Measuring one change at a time rejected three of four changes that looked right on reading. |
| feature | ran | Added a flag that runs one named check. Output without the flag stayed identical. Delegation cost about 105,000 tokens. |
| prototype | ran | Two throwaway summaries; the result was to build neither. |
| multi-phase-plan | ran, plan only | Its prototype step showed that `python -I` cannot import a neighbouring package. It counts a pull request as verified only when a unit test box is ticked. |
| authoring-a-skill | ran with a substitute | It calls `create-skill`, which exists only in Cursor. The local `writing-for-agents` is the stronger guide. |
| pause-safely, session-pickup, autonomous-run | ran | A fresh agent resumed from a 12-line note. It proved that the one "broken link" of `harness_check.py` was false: the file exists at a 263-character path that Windows calls cannot open. |
| trace-forensics, runtime-forensics | ran on own samples | One function held 96.7% of the time; two containers grew without limit. The agent had written both samples, so this tests the method only. |
| eval | partial | Used for the `no-prose` comparison in section 4. |
| Principles | 7 files opened in this run | One changed a choice. |

## 8. Deviations by the trial agents

- One agent tried `git push` in a copy without a remote, against its brief. The host blocked the command and nothing left the machine.
- One agent and one of its helpers read files, and ran two read-only checks, in the real checkout instead of the copy. `git status` there stayed clean.
- A spending limit stopped several agents. All main runs were resumed; one delegated edit was finished by its parent.
