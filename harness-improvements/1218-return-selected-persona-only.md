# Harness Improvement Resource

ID: #208_IMPROVE_HARNESS_1218
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Return only the selected chat persona during session retrieval
CREATED: 2026-12-18
STATUS: completed
REFERENCES:
- harness-improvements/1218-top-down-and-bottom-up-retrieval.md
- docs-harness/PERSONA.md
- docs-harness/INDEX.md
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/references/json-output.md

## Objective

Supply the active conversation style in the CLI read list and JSON without
a second read of the persona catalog on the normal path.

## Purposes

- [x] Avoid loading unrelated persona choices while preserving the selected rules, inherited style and Default fallback.

## Current State

The User accepted this part of #203 for phase 2. Base E:/personal/base-harness-repo,
main at a58ccb9, only #207 edits pending.
The manifest printed the persona label and still selected the entire
4,481-character file. The checked Send check style also requires the
underlying STE-lite rules. A short label alone loses that dependency.

Separate working-tree Registry baseline before this change. All six checks
were CURRENT with recorded PASS (worker-authority.tla, .z3, .lean, .rocq,
.replay and harness-permissions.z3). None covers this retrieval behavior.

- `docs-harness/PERSONA.md:12` — "Select exactly one" — Return the selected block with necessary inherited guidance. Fall back to Default for zero or multiple selections.

## Proposed Improvement

Keep the checked source and chat-only scope. Use the existing session step
to display the rules. Preserve the manual path for unsupported layouts
and the no-Python case. Remove extraction if the catalog becomes a single
style.

## Scope

Session reader and JSON guide in both skill trees, INDEX and the
persona catalog format if needed. No change to the selected style.

## Progress

2026-12-18. Confirmed the baseline and listed the record before implementation.
Replaced the unconditional PERSONA read with the selected chat
instructions in the step 3 note. Kept the persona label in JSON and
retained the file read for unresolved formats.

## Validation

Fresh read-only scenario and acceptance criteria. Use the same
paired exercise as #207. Identify the chat-only persona and inherited
writing rules. Inspect single, none, multiple and custom selections
on isolated copies. Count command output as well as required reads.

- Exercised all seven single selections, zero and multiple checks, a
  custom style, an absent parent, an absent Default and an empty catalog.
  All 13 cases selected the intended rules or directed a manual read.
  Zero and multiple selections returned Default. The selected Send check
  included base STE-lite rules and all three additions. No other
  persona catalog entry was required in that session.
- In the paired #207 exercise both readers identified the selected
  chat-only style and inherited rules. The new reader got them inline.
  The #207 table includes this extra command output. It makes no claim
  about the cost of editing or manually inspecting the whole catalog.

The Registry comparison found no affected checks. The six registered
checks remained CURRENT with recorded PASS. No solver rerun or evidence
update. Full Harness Check, record checks and finding citations passed.

## Risks

A missing parent or custom format could drop important guidance.
Preserve a visible manual read when the tool cannot resolve the style.

## Decision and Result

Decision: keep. The normal path now loads one effective style. The fallback
requires reading the source when a selection cannot be resolved.
