# Harness Improvement Resource

ID: #258_IMPROVE_HARNESS_1230
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Use targeted Agent Desktop reads on Windows
CREATED: 2026-12-30
STATUS: completed
REFERENCES:
- docs-harness/DESKTOP-CONTROL.md
- .agents/skills/desktop-control/SKILL.md
- benchmarks/agent-desktop-vs-codex-computer-use/README.md

## Objective

Select and verify a known UI target using a focused read on the pinned CLI.

## Purposes

- [x] Reduce repeated UI text while preserving independent outcome checks.
- [x] Check focus without moving it and stop on refusals.

## Current State

BASE main 37548a1 at D:/repos/harness-repos/base-harness-repo had the
Agent Desktop study and research history pending. The guide required repeated
snapshots and used focus-window for verification. Version 1.3.1 advertises
exact search. The earlier 1.4.1 study did not test it on the pinned version.
No registered formal claim found for this guide.

## Proposed Improvement

Keep the selection rule in the host guide. Revert to scoped discovery when
a query cannot establish identity. Revisit if accuracy drops or the CLI changes.

## Scope

Host guide, skill and mirror, Calculator evidence. Keep versions and permissions.

## Progress

2026-12-30 — User requested the guide change and a fresh 1.3.1 benchmark.
2026-12-31 — Finished the alternating pairs and verified Calculator closed.

## Validation

The initial fresh simulation still requested snapshots after a unique match.
After clarification, a second fresh agent used a direct ref, read the changing
display with find and checked focus passively. It chose a scoped snapshot
for ambiguity or truncation, stopped on unresolved identity and stopped
on refusal without escalation. These branches were simulated.

The [live CLI benchmark](../benchmarks/agent-desktop-vs-codex-computer-use/calculator-1.3.1.csv)
on Windows checked 10 pairs per expression. Runtime verification returned
CURRENT PASS for 60 correct displays, 30 complete pairs and lower median
JSON tokens for all three expressions. No focus request was issued.
Two additional snapshot attempts failed during a window loss and lock
timeout. Both remain in the CSV. No live Claude or Antigravity trial.

## Risks

Duplicate names or incomplete results can misdirect a click. Require unique
identity and preserve uncertainty and delivery evidence.

## Decision and Result

Decision: keep. Median raw JSON fell from 22220 to 1090.5 tokens.
Filtered records were similar (132 vs 132.5). This does not establish
model-level savings or faster execution. Keep 1.3.1 pinned.
