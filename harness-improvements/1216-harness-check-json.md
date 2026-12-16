# Harness Improvement Resource

ID: #199_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Report Harness checks as versioned JSON (roadmap 200)
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- docs/PHILOSOPHY.md
- harness-improvements/1216-check-prd-ac-dod.md

## Objective

Expose the same read-only checks, exit codes and evidence to people and
programs. Let a caller identify drift, review items and incomplete checks
without interpreting terminal output.

## Purposes

- [x] Preserve existing text commands and session behavior.
- [x] Carry check IDs, severity, paths, evidence and suggested next actions.
- [x] Return one JSON document even when drift or an error stops the check.

## Current State

Clean main at `8f19c88` in E:/personal/base-harness-repo, 29 commits
ahead. The User selected roadmap 200. The resource sequence starts at
199 after the eight completed improvements. Six checks in the pre-edit
Registry report were CURRENT with recorded PASS. None models CLI output.

The checker rejected `--json` with exit 2. The scaffold, sync, Registry
and replay tools already support structured output. A consumer preview
had repeated PRD rows and many issues. Collapsing rows by name would
discard evidence.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `python -I .agents/skills/harness-check/scripts/harness_check.py --json` — "harness_check.py: error: unrecognized arguments: --json" — Add a structured output option to the existing checker.
- `harness-improvements/1216-check-prd-ac-dod.md:79` — "`--ticket` gave these four findings. The full scan of the disposable" — Keep every finding and its location when changing output format.

## Proposed Improvement

Build one report from the current checks and select the renderer at the
boundary. Keep checker semantics in the existing owner. Retire the extra
renderer if an equivalent structured interface replaces the CLI.

## Scope

Both copies of harness-check, the repository guide and this record and
its index. Leave registry evidence, policies and consumer files intact.

## Progress

2026-12-16. Compared existing CLI modes and saved the original checker
and full Registry report for parity checks.
Added `--json` to both checker copies. The same report supplies rows
and exits to both formats. Kept the native session steps, DoD locations,
ticket IDs, PRD counts, domain dependencies, identity proposals and
formal results as structured fields. Linked the format from the skill.

## Validation

**Parity.** Compared the original text command at `8f19c88`, the updated
text command and JSON against the same inputs in 36 cases. All 224
report rows, item messages and process exits agreed. The cases included
26 clean results, six with drift and four incomplete checks. Also
verified single-document errors for invalid options and missing files.
The consumer's repeated PRD rows remained distinct.

**Fresh replay.** A Codex worker used the new guide on a disposable
ticket. It found U1 in an informational handoff row, resolution drift
and an error for an absent target. Added DoD heading locations, retained
failed target paths and corrected the example to include review rows.
The worker confirmed U1 at line 3 and the missing target. It also
identified a PowerShell table formatting issue. Repeated the example
using explicit list formatting and saw U1, its path and the suggestion.
No repeated User questions. All fixture file hashes stayed unchanged.
Four preselected criteria passed through the offline replay scorer.

**Repository.** The quick, record, findings, full formal, ID, link,
mirror and diff checks passed. All six recorded checks stayed CURRENT
with PASS and no changed inputs. No solver rerun was needed.

## Risks

Reports can contain private project details. Keep diagnostic files local
and share only the minimum evidence needed.

## Decision and Result

Decision: keep. JSON exposes the existing check results. Some aggregate
items have no individual line number. Use the typed locations when
available and consult the cited source for the underlying decision.
No change to ticket acceptance, Registry initialization or formal proof.
