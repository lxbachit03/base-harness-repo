# Harness Improvement Resource

ID: #113_IMPROVE_HARNESS_1129
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Cut session-start tokens in INDEX.md and research-subagents.md
CREATED: 2026-11-29
STATUS: completed
REFERENCES:
- docs-harness/INDEX.md
- docs-harness/templates/README.md
- docs-harness/claude-instructions/README.md
- docs-harness/claude-instructions/research-subagents.md
- docs-harness/claude-instructions/search-worker/README.md
- .agents/skills/harness-check/SKILL.md
- .agents/skills/harness-check/scripts/harness_check.py
- harness-improvements/1115-session-start-context-cut.md

## Objective

Every session reads less at start: `docs-harness/INDEX.md` drops from about 17.9k
to about 9k characters and `claude-instructions/research-subagents.md` from about
6.8k to about 2k, with the same routes, rules and harness-check result.

## Purposes

- [x] Lower the token cost paid at every session start (User accepted the proposal on
  2026-11-29: "Apply both").
- [x] Keep the Top-Down routing of raw requirement init-harness-repo 1.4: INDEX still
  back-links every resource or the folder README that lists it.
- [x] Load host-specific search-worker steps only when a search runs on that host.

## Current State

Baseline: `main` at `0c4a893`, clean tree, harness check `RESULT: clean (exit 0)`.
Measured on 2026-11-29: the mandatory session-start reads total about 58k characters
(about 16k tokens); INDEX.md is 17,872 characters and research-subagents.md 6,849.
Goal B (#064) had cut the start-up load to 32,531 bytes; `claude-instructions/`, which
loads in full in every Claude session, was added later.

## Proposed Improvement

- INDEX: one numbered Session retrieval checklist with the reload rule stated once; the
  Supporting Folders sections become one table; the template list becomes one link to
  the catalog; empty domain placeholders become one line; Routing and maintenance and
  Resource Routing Rules move into `templates/README.md > Routing and proof`, which
  INDEX links.
- research-subagents.md keeps the switch, effort, host checklist and failure rule; the
  Terminal panel and Herdr steps move to `claude-instructions/search-worker/`, which
  loads only on the first search on the marked host (the `mods/` pattern).
- harness-check: the `index-entries` rule owner follows the moved section.

## Scope

Changes only the files in REFERENCES, the record list and direct consumers of the moved
sections. No rule, switch or checkbox changes meaning; no setting or hook changes.
`docs/raw-requirements/` is not edited.

## Progress

2026-11-29: baseline measured; raw requirements read (`--requirements`): they require
INDEX back-links and indexed layer files, not the Purpose/Read when/Skip when layout.
Record created. A Code Mode worker search listed the live consumers of the moved INDEX
sections: only `harness_check.py:32` and `harness-check/SKILL.md:65` (both mirrors);
the other hits are historical records. Changes: INDEX rewritten; `templates/README.md >
Routing and proof` took the routing rules (entry format, once per route, consistency
evidence); the `index-entries` rule owner moved there in the script and SKILL.md;
research-subagents.md cut to its core with host steps in `search-worker/`
(`README.md`, `terminal-panel.md`, `herdr.md`); claude-instructions/README.md excludes
`search-worker/` from session start. The TUI read step now says to print the answer as
UTF-8 (the first read failed on a cp1252 console).

Result, 2026-11-29: harness check `RESULT: clean (exit 0)`; 113 resources routed,
40 INDEX links (was 79: the template list and repeated links are gone), 33 folders,
1380 links in 362 files, 23 skills mirrored. Session-start reads (the same 13 files):
52,321 → 39,404 characters (−24.7%, about 3.3k tokens). INDEX.md 17,872 → 9,328
(−48%); research-subagents.md 6,849 → 2,325 (−66%).

## Validation

- `python -I .agents/skills/harness-check/scripts/harness_check.py` exits 0 after the
  change, with the same resource, route and link counts or a reported reason.
- Character counts of INDEX.md, research-subagents.md and the session-start total,
  before and after.
- Replay (pending): a fresh Claude session runs session start and one code search; it
  loads the core file, opens only the marked host's step file, and runs the worker.

## Risks

- A route or rule is lost in the compaction. Mitigation: harness check plus a diff read
  of every removed line against its new owner.
- The search-worker steps are not read when needed. Mitigation: the core file names
  the step file as its first search step, with the host name as the leading word.

## Decision and Result

Replay A, 2026-11-29: fresh Claude desktop session `replay-113` (Opus 5.5, medium
effort, auto mode, transcript `3a147954-f3d0-4465-b85d-98862a48b7e6`), task "how does
the `folder-tree` check read INDEX's Folder Tree and report drift", read-only. Cost: 14
model calls, final context 85.8k tokens. Observed: it read INDEX.md, then answered with
Grep and Read on `harness_check.py` (correct answer, `path:line` cited, no file
changed). It skipped Session retrieval steps 1 and 3–7, so it never loaded
research-subagents.md and searched without the worker. Criteria 1–3 not met; 4 met.

Baseline comparison: replay S1 of 2026-11-24 (`858a2ffb-f6bb-47f6-a1c3-d2f3d4b24303`,
old INDEX, a short search question) did the same: INDEX, then a direct Grep. A larger
task on the old INDEX (`05e78789-87a0-4537-b1a8-024558237aff`) ran the full retrieval.
So the skip on short questions predates this change; this change neither caused nor
fixed it, and its new routing was not exercised.

Decision: keep (structure proof passes, no regression against the baseline replay).
The skip of Session retrieval on short questions went to #114.

Rerun after #114, 2026-11-29 (`replay-114`, transcript
`6e8bff35-2c95-4904-a2bf-6a4655700cd3`): full retrieval ran; research-subagents.md was
loaded with the other claude-instructions files, and nothing under `search-worker/`
loaded at session start (criteria 1 and 2 met). It then answered with direct Read and
grep on the file the question named, without the worker (criterion 3 not met; 4 met).
The worker rule counts "reading part of a file to find something" as a search, but the
"one or two known files" exemption is written only for the Explore branch, so a
question that names its file is ambiguous.

Revision, 2026-11-29: the User chose "Yes, allow direct read". research-subagents.md
now keeps reading or grepping inside one or two files the request names in the session
in both modes; the Explore-only wording is gone. Under this rule replay-114's direct
Read and grep on the named `harness_check.py` is the intended behavior, so criterion 3
is met for a named-file question.

Pending: the on-demand load of `search-worker/terminal-panel.md` and a worker run are
not exercised yet. Next case: a fresh desktop session asks an open search question
that names no file (for example "where does the Harness decide which persona style to
use?"); pass when it opens only `terminal-panel.md` at its first search and gets
`DONE-1`. Owner: the User's choice (cost first, about 100k tokens).

Open-search replay, 2026-11-29 (`replay-113-search`, transcript
`7d705eed-d8a4-4c0e-be34-6914c28c0f79`, Opus 5.5 medium, the question above): 20 model
calls, final context 99.5k tokens. Full retrieval ran, research-subagents.md loaded,
nothing under `search-worker/` loaded at start. It then ran one repository-wide Grep
for `persona` itself, without opening `terminal-panel.md` or starting the worker, and
answered correctly from PERSONA.md and INDEX step 3. Criterion "opens terminal-panel.md
and gets DONE-1": not met.

Earlier evidence: the worker records (#105, #106) were proven only by planning replays
in Explore subagents told to plan; no fresh session has yet applied the worker rule on
its own. So fresh sessions skipping the worker predates this change.

Decision: keep; STATUS completed. Proven: INDEX and research-subagents.md cuts, the
routing and harness check, and no `search-worker/` load at session start (three fresh
sessions). Unverified: the on-demand load of a host step file, blocked by the separate
gap that fresh sessions search without the worker; that gap goes to the User as its own
decision.
