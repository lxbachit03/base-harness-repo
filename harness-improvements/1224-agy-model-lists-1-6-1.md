# Harness Improvement Resource

ID: #237_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Match the Gemini model lists to agy 1.6.1 and record the User's new picks
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- docs-harness/HERDR-APP.md
- docs-harness/HERDR-TUI.md
- docs-harness/AGENTS-CODE-REVIEW.md
- docs-harness/agy-instructions/coding-subagent.md
- docs-harness/UBIQUITOUS-LANGUAGES.md
- docs/tools/antigravity/README.md
- harness-improvements/1224-prompt-audit-fixes.md

## Objective

Every Gemini model checklist holds exactly the IDs that `agy models` lists, and each marked box names a
model that exists.

## Purposes

- [x] A worker or outside reviewer starts on the User's marked model without stopping on a missing ID.
- [x] The four checklists agree, so the same name means the same ID in each guide.

## Current State

Baseline: `main` at `135583b`, with #236 and the Opus 5.6 study uncommitted. The prompt audit behind #236
flagged that the lists differed; it left them until `agy models` could be read.

`agy` 1.6.1 on 2026-12-24, two runs, same result: `gemini-4-hydrogen-{low,medium,high,xhigh}` and
`gemini-helium-{low,medium,high,xhigh}`. Neon, Argon, Carbon, the Orchestrators, Gemini 3.8 Flash, Claude
and GPT-OSS are no longer listed. Two marked boxes named missing models: `gemini-3.8-flash-high` in
`HERDR-TUI.md` and `gemini-4-neon-high` in `AGENTS-CODE-REVIEW.md`. The fallback `gemini-3.8-flash-low` in
`HERDR-TUI.md` was missing too. No edited file is a registered formal input.

## Proposed Improvement

Replace the four checklists with the listed IDs, date them, and make the TUI fallback the first entry.
Marks, by the User on 2026-12-24: `gemini-helium-high` for the outside reviewer and for the TUI worker.
The marks in `HERDR-APP.md` and `coding-subagent.md` stay on `gemini-4-hydrogen-xhigh`, which is listed.

## Scope

The six documents in REFERENCES before #236, this record and its README line. Left as they are: dated run
notes that name older models, the add-on `layers/layer-1/agents/gemini-3.8-flash-high.md`, and the
Orchestrator condition in `coding-subagent.md`, which has no effect without such a session.

## Progress

2026-12-24: `agy models` read twice, the User picked both marks, lists edited, checks run, one
Helium smoke run.

## Validation

- The IDs in each of the four checklists were compared by script with the live `agy models` output: equal
  sets, one marked box in each, and each marked ID listed.
- `harness_check.py` full and `--record`: clean.

No fresh agent replay: the edit changes list entries, not routing or a rule, and the script checks them.

- Smoke run, 2026-12-24, at the User's request: the background command of `AGENTS-CODE-REVIEW.md` with
  `gemini-helium-high` (`agy` 1.6.1, print timeout 580s) on a scratch copy of the `cross-review` sample
  `planted-bug-in-ticket-change`. `status` was `SUCCESS` after 15 s, with no `denied_actions`, 21,343 total
  tokens and no edit by the reviewer. It found the planted defect (no lower bound, `api/list.py:3`, high) and
  an unhandled `int(size)` error (medium), in the packet's format; both hold against the code.

Not run: Helium in a Harness repository or on a real change, the cross-critique follow-up, the HAD launch and
a Herdr TUI worker. One easy sample does not measure review quality. The other limits in
`AGENTS-CODE-REVIEW.md` were found on `agy` 1.5.24 and not repeated on 1.6.1.

## Risks

- The list depends on the account and release, so it can change again. Mitigation: each guide says to
  confirm the ID in `agy models` before a start.
- The marked Helium model has one smoke run here. Mitigation: a failed run is reported by each guide's own steps, and
  the User can change the mark.

## Decision and Result

Keep. The lists match `agy` 1.6.1 and the marks are the User's.
