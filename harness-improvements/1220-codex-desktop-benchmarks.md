# Harness Improvement Resource

ID: #212_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Codex desktop routing and comparative benchmarks
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- docs-harness/DESKTOP-CONTROL.md
- benchmarks/README.md
- benchmarks/agent-desktop-vs-codex-computer-use/README.md

## Objective

Run agent-desktop from Codex and compare it with Codex Computer Use.

## Purposes

- [x] Preserve the requested tool and measure verified UI outcomes consistently.

## Current State

Clean main c5ce828 lacked a Codex row. Previous live trials confirmed direct
CLI access, a snapshot storage issue and new tab success despite failed focus.
Registry baseline CURRENT. No desktop-specific check identified.

## Proposed Improvement

Document the Windows route and provide a repeatable comparison protocol.

## Scope

BASE desktop guide, mirrored skill, local benchmark materials and record.

## Progress

2026-12-20: Captured the prior Calculator pilot and its limitations.
Separated the shared benchmark index from the desktop comparison. Each
benchmark owns its instructions, data and scripts in a dedicated folder.

## Validation

Replay a new Brave tab request and an explicit comparison in a fresh session.
Require CLI isolation, separate focus evidence and honest token accounting.
Check pilot aggregation, registry impact and full Harness checks.

Fresh Codex replay retrieved the guide, selected CLI only and preserved the
new tab after simulated focus failure. It separated the two benchmark tools
and left unknown token counts blank. No new UI trials ran. The summarizer
read all 12 historical observations. BASE and parent full checks passed.
All six registered checks stayed CURRENT with zero changed inputs.

## Risks

Preserve only sanitized measurements. Recheck the CLI guide after upgrades.

## Decision and Result

Keep. The route and comparison protocol are usable independently. Live
performance on other applications remains unmeasured.
