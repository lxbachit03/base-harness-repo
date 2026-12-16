# Harness Improvement Resource

ID: #191_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Select session reads by host and model
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- harness-improvements/1209-session-start-manifest.md
- docs-harness/INDEX.md
- docs-harness/layers/README.md
- docs/raw-requirements/layers/layers.json
- docs-harness/layers/layer-2/hooks/README.md
- docs-harness/claude-instructions/README.md
- docs-harness/agy-instructions/README.md
- .agents/skills/harness-check/scripts/harness_check.py

## Objective

Have `harness_check.py --quick --session` list only the applicable hook
guides, exact model add-ons and platform instructions for a known session.

## Purposes

- [x] Save context on every main and worker session outside Claude Code.
- [x] Retain required instructions when the model and host differ.
- [x] Make the selection repeatable without relying on an agent's guess.

## Current State

Clean main at `8cb79cb` in E:/personal/base-harness-repo, 21 commits
ahead. The User chose the session retrieval improvement from the review
of #190. Saved 14 CLI results and the pre-edit Registry report. All five
worker-authority checks and harness-permissions.z3 were CURRENT with
recorded PASS. Their claims do not cover session routing.

For GPT-6 on the default host, INDEX and the seven selected files
totaled 31,564 characters with LF line endings. The checked search
hook accounted for 2,795 of them. Claude on Antigravity selected the
same hook but omitted all six required Claude guides. Passing the name
of the rationale log as a model also selected it as an add-on.

Navigation 1, checks 1, rules 1, always-loaded text 1, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `docs-harness/agy-instructions/README.md:14` — "When an Antigravity session runs a `claude-*` model and also reads" — Select both instruction sets in host precedence order.
- `docs-harness/layers/layer-1/agents/README.md:11` — "Like this README, it never matches a model identifier and never loads." — Exclude the rationale log from eligible add-ons.
- `docs/raw-requirements/layers/layers.json:50` — "Dùng checklist như là 1 công tắt bật/tắt cho user xài để xem user có quyết định dùng instruction này không" — Give the two existing add-ons an enabled checkbox and preserve exact matches in older copies.
- `docs-harness/layers/layer-2/hooks/search-worker-gate/README.md:3` — "Applies to Claude Code sessions (a Claude model on the Claude Code CLI or desktop app)" — Filter the hook at selection time when the session is outside its scope.

## Proposed Improvement

Let the existing manifest use the hook's declared scope, model identity
and host. A checked hook alone cannot establish host applicability.
Keep generic hooks available and retain the guide when its scope cannot
be decided. The hooks guide owns the scope convention. Retire the filter
if all hosts acquire the same hook requirements.

## Scope

Session selection and its instructions, both harness-check trees, this
record and its index. Preserve User switches, role and authority rules,
installed hooks, required project reads, the quick checks and exit codes.

## Progress

2026-12-16. Captured the pre-edit selection on local files. Commands
represent different sessions without launching any vendor CLI.

Updated [Session retrieval](../docs-harness/INDEX.md#session-retrieval)
and the [checker](../.agents/skills/harness-check/scripts/harness_check.py)
in both skill trees. Kept the existing default host inference. Added
`--host claude-other` for Claude platforms outside the CLI and desktop.
Claude guides follow model or platform. Antigravity guides follow host.
The search hook declares its narrower scope in its Activation section.

Added enabled switches to the Gemini and DeepSeek prompts, preserving
the earlier exact matches. Older prompts without a switch still load on
an exact match. The User's two existing hook settings stayed unchanged.

## Validation

**CLI selection.** Ran 22 combinations with `--quick --session`, including
the 14 baseline cases. Compared read paths with the owner files and
folder inventories. No missing, extra or duplicate paths. All retained
the common instructions. The 14 paired runs kept authority, persona,
project and active-work output unchanged.

The measurements count INDEX once plus each selected file, in Unicode
characters with LF line endings. They exclude AGENTS.md and CLI output.

| Model and host | Before | After | File count |
| --- | ---: | ---: | ---: |
| GPT-6, other | 31,564 | 27,938 | 8 → 7 |
| Gemini 3.8 Flash high, Antigravity | 47,529 | 43,982 | 14 → 13 |
| DeepSeek V4.1 Flash max, other | 33,198 | 29,651 | 9 → 8 |
| Claude Opus 5.5, Claude Code | 45,893 | 45,082 | 14 → 14 |
| Claude Opus 5.5, Antigravity | 45,901 | 56,604 | 13 → 18 |

The last case restores six Claude guides and omits one inapplicable
hook. Antigravity tools take precedence. A Claude model on a third-party
host also regains the Claude guides. Neither case runs the Claude Code hook.

**Disposable checkout.** A disabled exact add-on stayed out. A legacy
exact match and a checked generic hook stayed in. An unchecked gate
stayed out even on Claude Code. Absent, unknown or duplicate scopes
kept the checked guide visible. A missing activation checklist prompted
inspection. With an unlisted folder, both quick modes reported exit 1.

**Fresh readers.** The first Codex worker read only the six common
files after INDEX, then distinguished desktop, web and Antigravity in
four CLI comparisons. It asked the coordinator about unavailable effort.
Moved the model-only fallback into step 2. A second fresh worker resolved
GPT-6 there unaided and compared Gemini high and max on Antigravity,
Claude on Antigravity and GPT-6 on Claude Code. Only high selected the
Gemini prompt. No routing errors or repeated User questions.

**Repository.** The finding and record checks, links, folder tree,
ID routing, mirrors and diff checks passed. The Registry reported zero
changes from baseline. All six checks retained CURRENT and recorded PASS.

## Risks

An omitted host override can select the wrong guides. INDEX lists the
overrides and the manifest prints the resolved host and model. Recheck
the selection after a host switch.

## Decision and Result

Decision: keep. GPT-6 startup text dropped by 3,626 characters (11.49%).
The mixed-host cases restored required context. These are local selection
results. Actual token cost and native Claude and Antigravity sessions
were not measured. No formal solver rerun was needed.
