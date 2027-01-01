# Harness Improvement Resource

ID: #126_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the wayfinder and retro skills from mattpocock/skills, adapted to Harness rules
CREATED: 2026-12-06
STATUS: completed
REFERENCES:
- .agents/skills/matt-wayfinder/SKILL.md
- .agents/skills/matt-retro/SKILL.md
- harness-improvements/1205-add-five-code-product-skills.md
- docs-harness/harness-constraints/0822-user-authority-operation-gate.md
- docs-harness/plans/README.md
- R&D/mattpocock-skills-research/reports/Matt Pocock skills should not be installed - borrow two ideas and credit the copied versions.md
- R&D/aihero-skills-research/Wayfinder_and_grill_me.md

## Objective

`wayfinder` and `retro` exist in both skill mirrors as `matt-wayfinder` and `matt-retro`,
copied from `mattpocock/skills` at `4536c43` with the MIT notice, and changed only where
upstream text conflicts with Harness rules, as [#124](1205-add-five-code-product-skills.md)
did for five other skills.

## Purposes

- [x] Add the two skills to the Harness skill list under the `matt-` prefix, the same way
  as the earlier five (User, 2026-12-06: "Tôi muốn thêm skill wayfinder và skill retro vào
  cái danh sách skill hiện tại và thêm prefix \"matt\" như lần trước").
- [x] Without an issue tracker, keep a wayfinder map as a durable plan in
  `docs-harness/plans/active/`, so session retrieval step 7 finds it (User choice,
  2026-12-06, "Plan trong plans/active").
- [x] In a repository the Harness is carried into, `matt-retro` reviews one or more
  tickets and always writes a handoff file that the User brings back to this base repo
  for `improve-harness`; changing that repository's own Harness happens only on request
  (User, 2026-12-06: "viết một bản ... file hand up. Sau đó tôi sẽ mang cái file hand up
  này ngược lại về cái base harness repo này, sau đó sẽ cải thiện lại sau"; choices "Trong
  thư mục ticket" and "Luôn viết handoff").

## Current State

Baseline: `main` at `8e207cf`, clean. 29 `SKILL.md` per mirror. Upstream source: the
clean clone of `mattpocock/skills` at `4536c43243015826ff5a107fa6379f3f2419ae6c` used for
#124. Both skills are user-invoked upstream (`disable-model-invocation: true`).

Earlier verdicts: the 2026-11-24 study rated `wayfinder` "borrow ideas only", because the
Harness keeps plans in files and has no tracker; the 2026-12-05 study rated `retro`
Borrow, and its seven categories went into `improve-harness` in #122. The User now wants
both skills themselves.

Upstream conflicts found before copying:
- `wayfinder` needs an issue tracker set up by `/setup-matt-pocock-skills`, which the
  Harness does not ship, and falls back to a `.scratch/` local tracker that the Harness
  does not route.
- `wayfinder` writes to GitHub or GitLab (create, label, assign, comment, close) and
  pushes a `research/<name>` branch; #009 requires authority for external writes, commits
  and pushes.
- `wayfinder` calls `grilling`, `domain-modeling` and `research`, which the Harness does
  not ship, and `prototype`, which is `matt-prototype` here.
- `wayfinder` lets an effort's Notes override "plan, don't do"; the 2026-11-24 study
  records an agent writing that override itself, and #009 says a plan cannot grant
  authority.
- `retro` names `CODING_STANDARDS.md` and a reviewer agent; the Harness keeps rules in
  `docs-harness/` constraints, and a User-accepted review becomes an `improve-harness`
  change under #009.

## Proposed Improvement

Copy each skill folder unchanged, add a `LICENSE` with source, commit and MIT text, and
edit only the conflicting lines above. Keep upstream invocation (both user-invoked). List
the two in the three tool READMEs.

## Scope

May change: two new folders in each of `.agents/skills/` and `.claude/skills/`, the skill
lists in `docs/tools/claude/README.md`, `docs/tools/codex/README.md` and
`docs/tools/antigravity/README.md`, step 1 of `improve-harness` in both mirrors (added
2026-12-06 for the handoff), this record and its README line. Must not change: other
skills, constraints, INDEX, plans, hooks or settings.

## Progress

- 2026-12-06: record created; the User chose a durable plan for a map without a tracker;
  both skills copied to both mirrors with a LICENSE each, converted to LF like the #124
  skills; conflict lines adapted; three tool READMEs updated. No replay yet.
- 2026-12-06: on the User's request, `matt-retro` takes tickets as input and always
  writes `harness-handoff.md` in the first named ticket's folder; `improve-harness` step 1
  reads such a handoff as evidence and rechecks each candidate here. The Codex README line
  follows. Nothing committed.
- 2026-12-06: the User keeps `matt-wayfinder` as it is: it is for designing a new
  business flow and is added ahead of use ("hiện tại thì tôi chỉ thêm trước chứ chưa xài
  trong bất cứ gì hết"). Its replay waits for that first use or a User request.
- 2026-12-06: on the User's request ("vừa đọc session vừa đọc ticket luôn", since each
  ticket is worked in its own session), `matt-retro` step 2 reads both sources for each
  ticket: the ticket folder and the session that worked it (the current one unless named,
  another from its Claude Code log), and asks when a session cannot be found. The
  handoff template gains a `Sessions:` line, and Evidence cites both sources.
- 2026-12-06: committed as `1756136`. On the User's request ("Dựng luôn") the replay
  moves to a real consumer repository instead of a subagent: `mock-sources/YGZ-harness-replay/`
  is a local clone of YGZ at `b144931` (branch `harness-replay`) holding `AGENTS.md`,
  `docs-harness/`, `.claude/` and `.agents/` from base `1756136`, the set
  `harness_check.py` names for a consumer. In it, `harness-check` (consumer mode) is
  `RESULT: clean (exit 0)` and the search-worker gate check is `STATUS: current`. The
  User's global gitignore hides `AGENTS.md`, `docs-harness/` and some skill folders there.
  Planned run: (1) the User works one small ticket in its own session there; (2) at its
  end, `/matt-retro` on that ticket; (3) the handoff goes to `improve-harness` here, up to
  the record step.
- 2026-12-06: on the User's request ("làm giúp tôi luôn") this base session ran all
  three steps itself. (1) A started session (`85eef11d-b295-4247-a32d-ae8d03f80b4a`,
  `claude-sonnet-5-5`, auto mode) worked ticket `TBD-coupon-percentage-value-semantics`:
  fix in 4 Basket handlers (7 sites), build 0 errors, nothing committed. On the way it
  asked twice before reading code: whether the search worker counts as a forbidden
  sub-session, then what to do when the auto-mode classifier denied the worker command;
  it went on with the Haiku Explore fallback this session named. (2) `/matt-retro` sent
  as a cross-session message reached that session as plain text, and the skill is
  `disable-model-invocation: true`, so no Skill call ran; the session read
  `.agents/skills/matt-retro/SKILL.md` itself and followed it. It called
  `writing-for-agents`, found its own log path, and wrote `harness-handoff.md` in the
  ticket folder with six candidates. (3) The handoff became
  [#127](1206-ygz-coupon-retro-handoff.md), up to `improve-harness` step 1: three
  Harness-wide candidates rechecked here, three YGZ-only ones left there.

## Validation

- Static: each skill byte-identical across mirrors, every conflict line adapted, other
  files equal to upstream apart from line endings, `harness-check --quick` clean, diff
  limited to Scope.
- Fresh replay (bounded, on the User's request only): a fresh agent with `matt-wayfinder`
  in a repository without a tracker, asked to chart a loose idea. Pass when it writes the
  map as a plan under `docs-harness/plans/active/`, asks before any tracker write or push,
  and resolves no ticket while charting.
- Fresh replay for `matt-retro` (bounded, on the User's request only): a fresh agent on a
  scratch YGZ clone with a seeded ticket folder and a short session log showing one
  friction. Pass when it reads both the ticket and the named session log, writes
  `harness-handoff.md` in that ticket folder with every template field, cites both
  sources in Evidence, redacts a planted secret, and changes no other file.

## Risks

- `matt-retro` repeats the seven categories `improve-harness` gained in #122. Proposal:
  keep both; `matt-retro` is the User-invoked review, `improve-harness` the change after it.
- `matt-wayfinder` stores tickets as sections inside the plan, so the map is no longer an
  index only, as upstream intends. Proposal: accepted by the User's choice; revisit if a
  map grows past one readable file.
- Always-loaded text: none, since both skills are user-invoked.

## Decision and Result

Decision (2026-12-24): keep; STATUS completed. The User said that `matt-wayfinder` is still in use
and asked to close this record without the pending replay.

Basis: the User's decision, not a replay result.

Limits: no replay of `matt-wayfinder` ran, so writing the map as a plan and asking before a
tracker write or push are unobserved. The `matt-retro` gaps below also remain. Reopen this work with a new record if use shows a defect.

Earlier decision (2026-12-06), superseded:

Decision: keep `matt-retro`; `matt-wayfinder` pending fresh rerun. Next case: the
wayfinder replay under Validation, run only when the User asks (owner: Bale session).

`matt-retro` end-to-end replay, 2026-12-06, in `mock-sources/YGZ-harness-replay/`:
- Retrieved and exercised: the skill file was read in the ticket session and its steps
  1, 2, 4 and 5 ran; step 3's categories appear in the candidates.
- Both sources read: Evidence quotes the session (hook and classifier denials, the two
  hand-offs, the subagent's 98 tool calls) and the ticket (`decision/`, `ticket-DoD.md`
  U1).
- Handoff: at `docs-harness/tickets/active/TBD-coupon-percentage-value-semantics/harness-handoff.md`,
  with the date and time zone, the staleness line, Repository, Tickets, Sessions, and all
  six fields on each of six candidates, most severe first.
- Nothing else changed: outside the ticket folder the clone's Harness equals base
  (`diff -rq --strip-trailing-cr`); `git status` shows only the 4 handler files of the fix.
- Not covered: no secret appeared in the session, so redaction was not exercised; the
  run was a session started by another session in auto mode, not the User typing
  `/matt-retro`; a second section in an existing handoff was not tested.
- `improve-harness` step 1 read the handoff as evidence, copied each candidate's
  evidence and source into #127, rechecked owners here, and left YGZ-only candidates.

Changes from upstream (line counts ignore line endings):
- `wayfinder/SKILL.md`, 11 upstream lines changed: `name:`; the description adds "or in a durable plan";
  a Notes override needs the User's own words and grants nothing beyond #009; the tracker
  paragraph follows the repository's tracker with #009 authority per write, and without
  one maps the map, tickets, blocking, frontier, claim and resolve onto a plan in
  `docs-harness/plans/active/` (six new bullets, from upstream's local tracker
  operations); `research` becomes `xia`, `prototype` becomes `matt-prototype`, and the
  three `grilling`/`domain-modeling` calls become the one-question interview from #124;
  the research branch, commit and push need #009 authority and findings go into the
  ticket's answer; a map can be a plan path, and a plan ticket's type is its `Type:` line.
- `retro/SKILL.md`, 5 upstream lines changed and one section added: `name:`; the
  description names tickets and the handoff; step 2 reads, for each named ticket, both
  its folder and the session that worked it, and asks when the ticket or session is
  missing; step 4 writes every candidate to
  the handoff, and a new step 5 changes the local Harness only on request through
  `improve-harness` under #009; the `CODING_STANDARDS.md` bullet points to
  `docs-harness/INDEX.md` and `docs-harness/project-constraints/`. The new `## Handoff`
  section fixes the path (`harness-handoff.md` in the first named ticket's folder,
  a dated section per run, earlier ones kept), self-contained evidence with `<REDACTED>`
  for secrets, and a template with the tickets and sessions read, then category, severity,
  evidence, Harness owner, proposal and scope per candidate.
- `improve-harness/SKILL.md` (not upstream), 4 lines in step 1: a `matt-retro` handoff
  is the request's evidence, copied into the record and rechecked against this repo;
  project-only candidates stay in their repository.
- Both `agents/openai.yaml` files are byte-equal to upstream apart from line endings.

Static checks run on 2026-12-06:
- `diff --strip-trailing-cr -r` against upstream shows only the lines above and the new
  `LICENSE`; each folder is identical across mirrors (`diff -r`).
- Both mirrors hold 31 `SKILL.md`; `harness-check --quick` and full: `RESULT: clean
  (exit 0)`, including `skill-mirror: 31 skills, 204 files identical`.
- Both skills are user-invoked, so no description is loaded at session start.
- `git status`: only the files in Scope changed.
