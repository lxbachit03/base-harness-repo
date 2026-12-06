# Harness Improvement Resource

ID: #126_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the wayfinder and retro skills from mattpocock/skills, adapted to Harness rules
CREATED: 2026-12-06
STATUS: active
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

Decision: pending fresh rerun. Next case: the wayfinder replay under Validation, run
only when the User asks (owner: Bale session). Effectiveness is unverified until then.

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
