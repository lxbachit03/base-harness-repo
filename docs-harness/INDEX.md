# Harness Index

Start here after `AGENTS.md`, before other repository documents.

## Session retrieval

Every session, including workers, runs these steps in order before any
task, even a read-only lookup. Report unreadable files and pause dependent
work. Reuse this INDEX until a workspace switch, loss of routing context
or a User-reported change to a loaded file. Then repeat retrieval.

1. Read and apply [task authority](harness-constraints/0822-user-authority-operation-gate.md)
   and [session role and judgment](harness-constraints/1120-session-role-and-judgment.md).
2. From the repository root, run
   `python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model <id>`
   with the exact model+effort ID, omitting unavailable effort. The host
   defaults to `claude` for Claude models and `other` otherwise. Override
   with `--host` as needed. Use `claude` for Claude Code CLI or desktop,
   `claude-other` for other Claude platforms, `agy` for Antigravity and
   `other` elsewhere. Add `--intent coding` for code changes and
   `--intent prd-research` for PRD research. Pass both for both tasks,
   neither for other work. Open the first answer with RESULT and any drift rows.
   Follow each `read` in order. Without Python 3 or a shell, compare
   `docs-harness/` paths except `templates/` with these routes and select
   files manually.
3. Apply the inline [PERSONA.md](PERSONA.md) style to chat only, never
   repository content or commits. If unavailable, read the file manually.
   Use Default unless exactly one style is selected.
4. Follow [layers/README.md](layers/README.md). Announce each enabled exact
   add-on's path before loading it. Apply checked hooks within their scope.
5. For a Claude model or platform follow [Claude instructions](claude-instructions/README.md).
   On Antigravity follow [its guide](agy-instructions/README.md). For Claude
   on Antigravity load both sets of common rules and use Antigravity dispatch.
   If intent changes, read the relevant host guide's workflow instructions
   before starting that work, even when reusing INDEX.
6. Read [project constraints](project-constraints/README.md) and all Markdown
   under that folder recursively, even unindexed files. Apply active rules.
7. Read only metadata for `plans/active/` (ID, title, status, priority,
   references) and nested `tickets/active/**/ticket.md` (identity, status).

For Deep Research, R&D or independent review of a saved study on any host,
follow `research-history/README.md` in the Base Harness checkout for results and attribution.
For Codex deep research, including repository studies routed by BaleSBH,
apply [researcher selection](RESEARCHER.md) before source collection.
For requested HTML reports use [Visual Explainer](../.agents/skills/visual-explainer/SKILL.md).

Load bodies as needed, including proposals with their ticket or plan.
Read completed history only by request or dependency. Before resuming
an experiment, check its scope and decision. Current policy governs.

## Folder Tree

```text
docs-harness/
├── agy-instructions/
├── harness-constraints/
├── claude-instructions/
│   ├── mods/
│   └── search-worker/
├── domain/
├── formal-verification/
├── layers/
│   ├── layer-1/
│   │   └── agents/
│   └── layer-2/
│       └── hooks/
│           └── search-worker-gate/
├── onboarding/
├── plans/
│   ├── active/
│   └── completed/
├── project-constraints/
├── proposed-constraints/
├── runtime-verification/
├── tickets/
│   ├── active/
│   │   └── 01-sample-ticket/
│   │       └── docs/
│   │           └── prd-research/
│   └── completed/
│       └── TBD-code-graph-pilot-ygz/
│           └── decision/
└── templates/
    ├── {sample-big-ticket}/
    │   ├── {ticket-number}-{ticket-1}/
    │   └── {ticket-number}-{ticket-2}/
    ├── {service-name}/
    │   ├── data-flows/
    │   │   └── {data-flow-name}/
    │   └── schemas/
    └── {ticket-number}-{single-ticket}/
```

Match all shared folders on disk, including template scaffolds, in any
order. Exclude private `formal-verification/local/` and
`runtime-verification/local/` from this tree and index.

## Routing

**Top-Down (default).** Choose by intent. After mandatory session retrieval,
use the owner's README and metadata to select relevant records. Follow
references and dependencies only as far as the task and its checks require.

**Bottom-Up.** If a route is missing or evidence is stale, conflicting,
incomplete or unverified, decide when a targeted search is worth the
extra tokens. Search by identifier or trace the behavior at its source.
For example, if an AC summary conflicts with a linked table, check the
original row, units and revisions. Respect task authority and host search
rules. An unreadable startup INDEX still stops work under AGENTS.md.

Stop when the evidence answers the question or relevant permitted sources
are exhausted. Report unresolved gaps with their sources. Ask the User
before acting on a missing decision. Separate unrelated surveys.
Apply [Routing and proof](templates/README.md#routing-and-proof)
before editing INDEX or creating, moving or reclassifying a resource.
Read-only work reports drift without repair.

## WARNING: User-owned raw requirements

[Raw requirements](../docs/raw-requirements/README.md) are the User's source of
truth. Read that guide when work touches a requirement or the User asks
about compliance. Leave the files to the User unless they specify the
exact edit. Otherwise propose the exact change in the reply. A mismatch
alone grants no authority to edit code.

## Root resources

- [README.md](README.md)
- Read [work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md)
  before any change and before reporting results, including self-review.
- Look up unfamiliar terms and abbreviations in [Ubiquitous language](UBIQUITOUS-LANGUAGES.md).
- Follow [harness-check](../.agents/skills/harness-check/SKILL.md) for Harness
  status or User requirements checks.
- Use [outside reviewers](AGENTS-CODE-REVIEW.md) for `cross-review` or reviewer selection.
- See [Jev](JEV-AI.md) for project context, semantic scripts and criteria.
- Read [UI controls](DESKTOP-CONTROL.md) before driving a web page or Windows app.
- Only on request, use [Herdr TUI](HERDR-TUI.md) for the TUI, a pane or `herdr`,
  and [Herdr desktop](HERDR-APP.md) for the app or `hc`. If the User says only
  "Herdr", clarify which before reading either.

## TAG: [CONSTRAINTS]

Before creating, editing, moving or validating constrained files, consult
[Harness rules](harness-constraints/README.md) and [project rules](project-constraints/README.md).

- [Risk and proposed response constraint](harness-constraints/0812-risk-proposal-suggestion-cross-link.md) — `#001_CONSTRAINTS_0812`, `PRIORITY: [MEDIUM]`
- [Task authority for local work and explicit external boundaries](harness-constraints/0822-user-authority-operation-gate.md) — `#009_CONSTRAINTS_0822`, `PRIORITY: [CRITIAL]`
- [Session role, evidence and judgment, and documentation ownership](harness-constraints/1120-session-role-and-judgment.md) — `#074_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [Work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md) — `#075_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [User authority for writing unit tests](project-constraints/1115-unit-test-authority.md) — `#058_CONSTRAINTS_1115`, `PRIORITY: [MEDIUM]`

Read [proposals](proposed-constraints/README.md) only for User review.
They await approval and do not apply.

- [Commit on main; branch or open a pull request only when the User asks](proposed-constraints/1210-commit-on-main.md) — `#143_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`
- [Keep fresh-session replays cheap and state their cost and gaps first](proposed-constraints/1210-cheap-replays.md) — `#144_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`

## TAG: [DOMAIN]

Read [capture and freshness](domain/README.md) for project vocabulary,
domain behavior or User-confirmed context. No `[CONFIRMED]` or
`[UNCERTAIN]` entries yet.

## Folder routes

| Folder | Read when |
| :--- | :--- |
| [harness-improvements/](../harness-improvements/README.md) `[IMPROVE_HARNESS]` | Changing Harness guidance, tools, routing or workflows, or locating a record from `#015`. See completed plans for `#002`–`#014`. |
| [formal-verification/](formal-verification/README.md) | Selecting checks for a rule, algorithm or workflow, finding models, reviewing freshness or registering evidence. |
| [runtime-verification/](runtime-verification/README.md) | Checking an environment or a measured effect, replaying saved observations or reviewing their freshness. |
| [plans/](plans/README.md) | Work spans sessions, contributors or dependencies, or needs recovery. |
| [plans/active/](plans/active/README.md) | Resuming or coordinating work. None indexed. |
| [plans/completed/](plans/completed/README.md) | Relevant execution history. |
| [tickets/](tickets/README.md) | `$ticket-solving` or a supplied ticket source. |
| [tickets/active/](tickets/active/README.md) | Creating, resuming or solving tickets. Default location. |
| [tickets/completed/](tickets/completed/README.md) | Named history or a ticket dependency. |
| [layers/](layers/README.md) | Step 4. [Layer 1](layers/layer-1/README.md) and [add-ons](layers/layer-1/agents/README.md), [Layer 2](layers/layer-2/README.md) and [hooks](layers/layer-2/hooks/README.md). |
| [claude-instructions/](claude-instructions/README.md) | Claude model or platform, step 5. |
| [agy-instructions/](agy-instructions/README.md) | Antigravity, step 5. |
| [onboarding/](onboarding/README.md) | `$onboarding` or one flow. Load only that workspace. |
| [templates/](templates/README.md) | Creating resources, choosing templates or checking IDs and metadata. Exclude example scaffolds from records. |
