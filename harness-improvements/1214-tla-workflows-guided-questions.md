# Harness Improvement Resource

ID: #170_IMPROVE_HARNESS_1214
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Ask guided questions when starting TLA+ workflows
CREATED: 2026-12-14
STATUS: completed
REFERENCES:
- .agents/skills/tla-workflows/SKILL.md
- harness-improvements/1214-tla-workflows-skill.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md

## Objective

Let a user start with `$tla-workflows` alone. Ask for the next missing decision
until the agent can follow the selected workflow.

## Purposes

- [x] Let users give short answers without writing a detailed prompt or repeating known information.

## Current State

On 2026-12-14 the User asked for guided questions after seeing long example
prompts. At `D:/repos/base-harness-repo`, `main` at `6e3e630` was three commits
ahead of origin/main. The index of improvements had a local change. The two
skill copies, record #169 and six research files were untracked. Both skill
copies matched. The quick check passed with 169 resources.

The [previous pilot](1214-tla-workflows-skill.md) exercised specific assignments.
It left the opening interaction with an empty request untested.

Navigation 0, checks 0, rules 1, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `.agents/skills/tla-workflows/SKILL.md:8` — "Choose the path that matches the request. Resolve files relative to this skill." — Give users a first choice when the request supplies no goal.

## Proposed Improvement

Let the [skill entry point](../.agents/skills/tla-workflows/SKILL.md) collect
one decision at a time. A complete request already selects a path. Skip
questions the conversation or project rules resolve. Remove any question
whose answer cannot affect the next step.

## Scope

Edit the two mirrored skill entry points, this record and its listing.
Keep the scripts, example model, host settings and authority rules unchanged.

## Progress

2026-12-14. Captured the request and baseline. Added a three-way opening
question, short follow-ups and a direct path for complete requests in
both copies of `SKILL.md`. Kept the existing references for execution.

## Validation

A fresh Codex agent read the skill and both references. The bare invocation
produced one Vietnamese question with three choices. A partial comparison
asked about logs or a trial. A complete model request went straight to input
inspection. No question repeated the opening choice.

The first replay still asked for a temporary path after the user specified
synthetic data in a temporary directory. The responses to `1` and `2` also
left the next step open-ended. Revised the guidance to select disposable
paths locally and offer concrete examples users can choose by number.

A second fresh agent offered numbered workflow and task choices, accepted
`2 và 3` together and prepared a proposal without asking for a scratch path
or dispatching workers. It selected model inspection directly for the
fully specified request. Its custom task option still requested a full brief,
and its comparison response assumed a new order before choosing evidence.
Revised these branches to accept a short task name and distinguish existing
observations from a new trial.

On replay with the revised skill, the worker task and custom task prompts
each requested only a name or short phrase. The comparison asked for a
choice between existing logs and a new authorized trial. Neither replay
asked for the user's full prompt. The agent sometimes used a short free-text
question instead of a list for the task name.

Both copies passed `quick_validate.py` and all nine file pairs matched.
Reviewed the diff, metadata and local links. The findings, record and full
Harness checks passed with 170 routed resources and 35 mirrored skills.

## Risks

A menu choice could be mistaken for permission to launch workers. Keep
delegation and the allowed scope explicit before dispatch.

## Decision and Result

Keep the guided entry point. Two independent Codex sessions simulated
the conversation up to the next question or action. The exercise covered
text and option selection. It did not exercise a live question widget,
recheck the model or dispatch workers for the simulated assignments.
