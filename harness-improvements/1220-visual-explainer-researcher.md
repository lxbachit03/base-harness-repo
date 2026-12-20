# Harness Improvement Resource

ID: #213_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Visual Explainer and Codex research selection
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/RESEARCHER.md
- docs-harness/INDEX.md
- benchmarks/gpt-6.3-astra-research/README.md

## Objective

Use a chosen Codex researcher for deep research and render the Astra comparison with Visual Explainer.

## Purposes

- [x] Ask the User when there is no default and keep the selection portable.
- [x] Present the three existing runs visually without changing other repositories.

## Current State

Before editing, Vault BASE main d887f75 was clean. Six registered checks CURRENT with recorded PASS.
No RESEARCHER.md or visual-explainer skill. The three runs exist in chat.
Navigation and capability each 1. Other review categories 0.

## Proposed Improvement

Route via INDEX and RnD, keep model selection separate from host identity.
Package a pinned HTML subset. Revisit if the host gains equivalent routing.

## Scope

BASE only. No host installation or changes to parent repositories.

## Progress

2026-12-20 Captured registry baseline and reviewed upstream 916b212.

## Validation

Replay empty, unique, ambiguous and explicit selections plus a report request.
Check rendering, mirror parity, routes and registry freshness.

Fresh replay read INDEX and RESEARCHER and applied all five cases correctly.
Empty or conflicting selections prompt, one selection is validated, explicit
overrides win and reuse of report data bypasses selection. No repeated questions.
The worker lacked model discovery. The coordinator verified nine IDs directly.
The worker saw the expected uncommitted changes after the clean baseline.
No live model switch or new research was attempted.

Visual Explainer rendered the source. After adjusting the chart heading, Chrome
passed 390 and 1280 px checks via the bundled Playwright runtime. Both controls,
details, all score cells, totals and time deltas matched runs.csv. No HTTP requests
on initial view or toggle. Brave showed the report title. BASE and BaleSBH full
checks and BASE/visual-explainer target passed. Six registry checks remained
CURRENT with zero changed checks. No new formal claims or solver runs.

## Risks

Do not delegate recursively or execute untrusted HTML. Keep model scripts disabled.

## Decision and Result

Decision: keep. HTML reporting and selection guidance verified within this scope.
