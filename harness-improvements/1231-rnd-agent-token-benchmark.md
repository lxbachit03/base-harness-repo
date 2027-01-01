# Harness Improvement Resource

ID: #259_IMPROVE_HARNESS_1231
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Benchmark token usage for AI agent tools in RnD
CREATED: 2026-12-31
STATUS: completed
REFERENCES:
- .agents/skills/rnd/SKILL.md
- .claude/skills/rnd/SKILL.md
- .agents/skills/rnd/references/report.md

## Objective

Run and report a token benchmark whenever RnD studies a tool for AI agents.

## Purposes

- [x] Show the cost of using a tool without requiring a separate request for each study.

## Current State

Base Harness at D:/repos/harness-repos/base-harness-repo, main 8e613c9.
Browser research and history changes were already present. The User requested
token counts for both Agent Desktop and browser tools. Step 5 covers loaded
context, but the trial has no per-task measurement requirement. No registered
formal input or claim was found for this skill.

## Proposed Improvement

Make measurement part of the trial and carry the result into the report.
Context size alone cannot establish task usage. Retire this guidance if a shared
trial protocol covers the same measurements.

## Scope

Both RnD skill trees and this record and index only. Preserve installation
authority, existing studies and unrelated targets.

## Progress

2026-12-31. User requested automatic benchmarking within RnD.

## Validation

A fresh worker should apply the updated skill to an MCP study without an
explicit benchmark request, distinguish real usage from text counts, handle
unavailable measurements and leave a human-only tool outside the requirement.

The fresh worker retrieved the skill and report reference. Given simulated
MCP usage it counted 120 and 160 tokens including cached input once, reported
2/3 successes and a median of 140, and separated the failed 50-token attempt.
It labeled tokenizer counts as proxies and missing access as blocked. It
proposed no benchmark for the human-only editor. Its assumption about needing
human evidence is scenario-specific. No new approval for a benchmark was asked.
This checks instruction interpretation only. No live tool was installed or run.

Both skill files and both report references matched byte for byte. Their
local links resolved with UTF-8 reads. Full Harness check and diff check passed.

## Risks

Misleading totals could influence adoption. Separate research, context,
observed text and host usage, and identify missing evidence.

## Decision and Result

Decision: keep. RnD now includes a benchmark for agent tools in new and repeated studies.
