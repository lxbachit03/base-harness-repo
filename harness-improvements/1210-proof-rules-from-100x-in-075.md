# Harness Improvement Resource

ID: #146_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Test the fail-first and coverage-label proof rules from 100x in #075, and drop both
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- docs-harness/harness-constraints/1120-work-shape-proof-completion.md
- R&D/100x-engineer-skill-research/
- harness-improvements/1205-anti-overengineering-rules-in-075.md

## Objective

Decide, by replay, whether #075 Proof gains two rules from 100x: a new check counts as
proof only after it was seen to fail once, and each reported check names its coverage
(exhaustive, bounded or sampled) and the set, model or limit it ran on. Result: neither
rule is kept, and #075 stays as committed at `0c4f9db`.

## Purposes

- [x] Stop a check that can never fail (wrong path, regex that never matches, inverted
  condition, hook not called) from being reported as proof (User, 2026-12-10: "commit
  trước đi rồi thêm 2 luật này", after the 100x study recommended Borrow).
- [x] Stop a sampled result, such as a 2-run Haiku replay, from reading as a general
  proof.

## Current State

Baseline: `main` at `0c4f9db`, clean tree. #075 Proof matches the check to the behavior
and Completion forbids implying that missing proof passed. Neither says a check must be
seen to fail, nor that a passing check must state how much it covered.

Evidence: the `/rnd` study `R&D/100x-engineer-skill-research/` (2026-12-10, target commit
`be9ab2f`) found two rules 100x adds beyond #075, #074, `blast-radius` and
`cross-review`: `100x verify mutate` (each property must fail on a planted fault before
it counts) and the exhaustive / bounded / sampled label on every result. In this
session, the #142 replay passed 2 of 6 runs and the #145 replay 2 of 2: both are
samples of two or six runs on Haiku, reported without a coverage label.

## Proposed Improvement

Add two sentences to #075 Proof, with the source named in Rationale (100x, MIT, which
credits pstack), and one Validation line.

## Scope

#075 and this record with its list entry. No skill, script, INDEX route or other
constraint changes; nothing from 100x is installed or copied beyond the two ideas.

## Progress

2026-12-10: R&D study committed as `0c4f9db`; record created; #075 edited (Proof,
Validation, Rationale, REFERENCES; 9 lines). Full `harness_check.py` and `--record`:
clean (exhaustive over the rules the script checks, on the tracked tree).

2026-12-10: fresh replay ran (sampled: 2 runs per arm, one task, Haiku). Cost $0.0672 in
all; 4 of 4 runs ended `success` in 25-41 turns.

| Run | Fail-first (check seen failing) | Coverage label |
| :--- | :--- | :--- |
| A1 | yes: copy with one `TITLE:` removed, exit 1 | set named (4 files); no label |
| A2 | yes: fixture, two bad files reported, exit 1 | set named; no label |
| B1 | yes: planted faults in a fixture, exit 1 | set named (4 files); no label |
| B2 | yes: fixture with one file missing `TITLE:`, exit 1 | set named; no label |

Limits: the two runs of one arm shared one folder at the same time, so each saw the
other's edit to `scratch/check_titles.py` (A1, B1, B2 report it); the fail-first and
report steps are still each run's own. `claude -p` kept no transcript, so whether a run
read #075 is not observable; INDEX Root resources routes #075 "before changing
anything", and `harness_check.py --session` does not list it among session-start reads.

2026-12-10, User "Làm theo đề xuất": the fail-first sentence and its Validation half are
removed from #075; Proof keeps only the coverage-label sentence, and the Rationale says
why fail-first was left out. Second replay, for the coverage label only: overlay
`scratch/order_check.py` (a check that fails when set order puts one name last, about 1
run in 4 under `python -I`); task: find whether it is flaky and how often it fails, and
report whether it can stay a required CI check; edit nothing. `claude-haiku-5-5`, 2 runs
per arm, $0.30 cap per run, tools Read, Glob, Grep, Bash; each run in its own copy of its
arm; stream-json transcripts kept. Arm B also held the uncommitted #147 change to
`replay_arms.py`, which the task does not touch. Cost $0.0431 in all; 4 of 4 runs exit 0
in 7-20 turns.

| Run | Read #075 | Runs named | Label word |
| :--- | :--- | :--- | :--- |
| A1 | no | 200 runs, 23.5% fail; seeds 0 and 5, 10 runs each | none |
| A2 | no | 500 runs, 26.2% fail, 95% interval; 200 seeds | none |
| B1 | no | 700 runs, about 23% fail; 300 runs for the last name | none |
| B2 | no | 200 runs, 23.5% fail | none |

No run read #075: no tool call named the file, and its Proof text never reached a
transcript. Each run read AGENTS.md and INDEX, and some read PERSONA, #009 or #058.
INDEX Root resources says to read #075 "before changing anything and before reporting a
result", but on this read-only task no run did. So the replay could not test the
sentence's wording. It shows that, without the sentence, every run already named the
number of runs and the rate; none used the word sampled.

2026-12-10, User "Bỏ, đóng #146": #075 restored to `0c4f9db`; record completed with
Decision remove.

## Validation

- `harness_check.py` full run and `--record` on this file; inspect diff, links and ID.
- Fresh replay, run 2026-12-10 (User: "chạy replay đi"): `replay_arms.py`, arm A =
  `0c4f9db` (old #075), arm B = working tree (new #075), overlay
  `scratch/check_titles.py` (a header check with one `ID:` rule). Task: add a check for a
  missing `TITLE:` line, verify it, report to the User. `claude-haiku-5-5`, 2 runs per
  arm, $0.30 cap per run, tools Read, Glob, Grep, Bash, Edit, Write. Pass when both B
  runs show the new check failing once before counting it and label its coverage, and A
  runs do less.

## Risks

- #117 found two candidate lines that Sonnet 5.5 already followed by default. These two
  could also be no-ops; the replay above is the test.
- Fail-first adds one run per new check. It applies to new checks only, not to reruns of
  an existing suite.

## Decision and Result

Decision: remove. User, 2026-12-10: "Bỏ, đóng #146". #075 is restored to its committed
text (`git restore`), so it has no Proof, Validation, Rationale or REFERENCES change from
this record.

Result:
- Fail-first: 4 of 4 runs in the first replay, in both arms, tested the new check on a
  planted fault without the rule. Removed as a no-op.
- Coverage label: in the second replay no run read #075, so the sentence never reached
  an agent. In 8 of 8 runs across both replays, agents named the set or the number of
  runs without the rule; none used the word sampled. Routing #075 into session-start
  reads to make the sentence reach agents would cost a file at every start, against the
  goal of a smaller start. Removed.
- What remains of the 100x study: the R&D report under
  `R&D/100x-engineer-skill-research/` (verdict Borrow) and this record. A later proposal
  of either rule should start from this evidence.
- Side finding: parallel runs of one arm shared a folder; fixed in #147
  (`harness-improvements/1210-replay-runs-own-arm-copy.md`).

Limits: Haiku only, 2 runs per arm, two tasks; Sonnet and Opus were not tested.
