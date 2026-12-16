# Harness Index

`docs-harness/` is the Harness context workspace. This file is the navigation
hub: it routes the agent to canonical resources without copying their contents.
Start here after `AGENTS.md` and before reading other repository documentation.

## Session retrieval

Every session, including delegated workers, runs these steps in order before
task work or other repository documentation, whatever the request's size: a
one-line question or a read-only lookup runs them too. If a step's file cannot be read,
report the gap and pause the work whose rules it owns. Rerun the steps after a
workspace switch, a compaction that loses routing context, or a User-reported
change to a file they load; otherwise reuse the loaded INDEX.

1. Read and apply [task authority](harness-constraints/0822-user-authority-operation-gate.md)
   and [session role and judgment](harness-constraints/1120-session-role-and-judgment.md).
2. From the repository root, run the read-only alignment check
   `python -I .agents/skills/harness-check/scripts/harness_check.py --quick --session --model <id>`
   with the exact model+effort ID. Use the model ID alone if the runtime
   omits effort. The host defaults to `claude` for Claude models and `other`
   otherwise. If needed, override it with `--host`. Use `claude`
   for Claude Code CLI or desktop, `claude-other` for other Claude platforms,
   `agy` for Antigravity and `other` elsewhere. Open the first answer with the
   RESULT line and any drift rows. Follow each `read` line in order.
   Without Python 3 or a shell, compare docs-harness/ paths (templates/
   excluded) with the routes below and apply these selection rules by hand.
3. Read [PERSONA.md](PERSONA.md) and use the single selected style, or Default
   when the selection is empty or ambiguous. Apply persona to conversation only.
4. Follow [layers/README.md](layers/README.md). Announce each enabled exact
   add-on's path before loading it. Apply checked hooks within their scope.
5. For a Claude model or platform, read [claude-instructions/README.md](claude-instructions/README.md)
   and the files it loads. On Antigravity, read [agy-instructions/README.md](agy-instructions/README.md)
   and every Markdown file below it. Both apply to Claude on Antigravity,
   with Antigravity tools taking precedence.
6. Read [project-constraints/README.md](project-constraints/README.md) and every
   Markdown file recursively under `project-constraints/`, including unindexed
   files; apply active constraints as the guide directs.
7. Discover current work by metadata, not by loading bodies: `plans/active/`
   (ID, title, status, priority, references) and nested `tickets/active/**/ticket.md`
   (identity, status).

Then read only the records the task needs. Retrieve completed history for a named
request or dependency; read task-local proposals with their ticket or plan.
Historical and pending experiment text does not override the current policy
owner; read an experiment's recorded scope and decision before resuming it.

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

Filesystem folder paths are authoritative; order in this display is immaterial.
Keep every shared folder represented, including template scaffolds.
Consumer data under `formal-verification/local/` stays outside this shared
tree and resource index. See [personal storage](formal-verification/README.md#consumer-setup).

## Routing

Start from the route whose "Read when" fits the intent, then follow its README,
references and code dependencies until evidence answers the task. A missing route
may be reported; it does not block safe read-only discovery. A broad unrelated
survey needs a separate scope. Before creating, moving or reclassifying a
resource, or editing this file, apply
[Routing and proof](templates/README.md#routing-and-proof); read-only work reports
drift without repairing it.

## WARNING: User-owned raw requirements

`docs/raw-requirements/` is the User's single source of truth for what they want
from the repository and its Harness. Read [its README](../docs/raw-requirements/README.md)
when a task touches something a requirement there describes, or when the User asks
whether the repository meets their requirements. Leave its files exactly as the
User wrote them: propose the exact change in the reply and let the User edit it,
unless the User's request spells out the exact result. A mismatch found there does
not by itself authorize changing code.

## Root resources

- [README.md](README.md)
- [Work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md):
  read before changing anything and before reporting a result; it also owns
  self-review (inspect affected routes, metadata, links and diff; disclose
  unattempted proof).
- [Ubiquitous language](UBIQUITOUS-LANGUAGES.md): shared terms and shorthand (for
  example HDA = Herdr desktop app); read when a User's word or abbreviation is not
  defined in a loaded document.
- [Harness status check](../.agents/skills/harness-check/SKILL.md): follow it for
  every User request to check the Harness status or whether the repository meets
  the User's requirements.
- [Outside code reviewers](AGENTS-CODE-REVIEW.md): the other AI providers' models
  and commands that the user-invoked `cross-review` skill calls; read when running it
  or choosing an outside reviewer model.
- [Jev System One configuration manifest](JEV-AI.md): project context, semantic
  scripts catalog and dynamic criteria.
- [Desktop and browser control](DESKTOP-CONTROL.md): which tool drives a web page
  or a Windows app on each host; read when a task drives either through its UI.
- [Herdr TUI orchestration](HERDR-TUI.md): only when the User asks for the Herdr
  TUI, a Herdr pane or the `herdr` command. When the User names only "Herdr", ask
  whether they mean the TUI or the desktop app before reading either.
- [Herdr desktop app and `hc` orchestration](HERDR-APP.md): only when the User asks
  for the Herdr app, the desktop app or `hc`.

## TAG: [CONSTRAINTS]

Read [harness-constraints/README.md](harness-constraints/README.md) and
[project-constraints/README.md](project-constraints/README.md) when the intent
creates, edits, moves or validates files under a known constraint. Session
retrieval steps 1 and 6 load the rest.

- [Risk and proposed response constraint](harness-constraints/0812-risk-proposal-suggestion-cross-link.md) — `#001_CONSTRAINTS_0812`, `PRIORITY: [MEDIUM]`
- [Task authority for local work and explicit external boundaries](harness-constraints/0822-user-authority-operation-gate.md) — `#009_CONSTRAINTS_0822`, `PRIORITY: [CRITIAL]`
- [Session role, evidence and judgment, and documentation ownership](harness-constraints/1120-session-role-and-judgment.md) — `#074_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [Work shape, proof and completion](harness-constraints/1120-work-shape-proof-completion.md) — `#075_CONSTRAINTS_1120`, `PRIORITY: [MEDIUM]`
- [User authority for writing unit tests](project-constraints/1115-unit-test-authority.md) — `#058_CONSTRAINTS_1115`, `PRIORITY: [MEDIUM]`

Proposed, not applied: drafts waiting for the User's approval, read only when the User
reviews them ([proposed-constraints/README.md](proposed-constraints/README.md)).

- [Commit on main; branch or open a pull request only when the User asks](proposed-constraints/1210-commit-on-main.md) — `#143_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`
- [Keep fresh-session replays cheap and state their cost and gaps first](proposed-constraints/1210-cheap-replays.md) — `#144_CONSTRAINTS_1210`, `PRIORITY: [MEDIUM]`

## TAG: [DOMAIN]

Project/domain knowledge marked `[CONFIRMED]` or `[UNCERTAIN]`, in date-prefixed
folders `domain/<MMDD>-<lowercase-kebab-case-name>/README.md`. Read
[the capture and freshness contract](domain/README.md) when the intent depends on
project vocabulary, domain behavior or User-confirmed context. No confirmed or
uncertain domain resources are indexed yet.

## Folder routes

Each folder's README owns its rules and lists its resources.

| Folder | Read when |
| :--- | :--- |
| [harness-improvements/](../harness-improvements/README.md) `[IMPROVE_HARNESS]` | The intent changes Harness guidance, tooling, routing or agent workflow, or names an improvement record. Lists every record from `#015`; legacy plans `#002`–`#014` are in plans/completed/. |
| [formal-verification/](formal-verification/README.md) | Choose checks for a rule, algorithm or workflow change, find models, inspect freshness or register evidence. |
| [plans/](plans/README.md) | The task spans sessions, contributors or dependencies, or needs recovery. |
| [plans/active/](plans/active/README.md) | Resuming or coordinating an unfinished durable task. No active plans are indexed. |
| [plans/completed/](plans/completed/README.md) | Prior execution history is directly relevant. Lists every completed plan with its ID and priority. |
| [tickets/](tickets/README.md) | The User invokes `$ticket-solving` or supplies a ticket source. |
| [tickets/active/](tickets/active/README.md) | Creating, resuming or solving a ticket (the default ticket folder). |
| [tickets/completed/](tickets/completed/README.md) | The User names completed history, or the current ticket depends on it. |
| [layers/](layers/README.md) | Every session (step 4). [Layer 1](layers/layer-1/README.md), its [model add-ons](layers/layer-1/agents/README.md), [Layer 2](layers/layer-2/README.md) and its [hooks](layers/layer-2/hooks/README.md). |
| [claude-instructions/](claude-instructions/README.md) | Claude sessions (step 5). |
| [agy-instructions/](agy-instructions/README.md) | Antigravity sessions (step 5). |
| [onboarding/](onboarding/README.md) | The User invokes `$onboarding` or a task targets one flow workspace; load only that workspace. |
| [templates/](templates/README.md) | Creating a new resource. The README catalogs every template and owns resource IDs and metadata; folder-layout examples there are scaffolding, not records. |
