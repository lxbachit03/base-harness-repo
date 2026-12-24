# Harness Improvement Resource

ID: #142_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Move the commit-on-main and cheap-replay rules and two User aliases from host memory into the Harness
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- harness-improvements/1207-memory-location-check.md
- docs-harness/project-constraints/README.md
- docs-harness/proposed-constraints/README.md
- docs-harness/UBIQUITOUS-LANGUAGES.md

## Objective

Two project rules that live only in Claude Code's host memory become project
constraints, read at every session start by every host: commit on `main`, and keep
replays cheap. The User's dictated aliases "Horrible" (Harness) and "Claude Shop"
(Claude Desktop) get rows in the ubiquitous language. The host memory files become
pointers, and the stale Code Mode memory is corrected.

## Purposes

- [x] A session on any host, or in a repository copy with no host memory, follows the
  same commit and replay rules as this one.
- [x] Each rule has one owner in the repository; memory keeps only a pointer and the
  history behind it.
- [x] Stop a session from acting on a stale memory: `code-mode-workflow-decision` says
  research stays on Haiku Explore, while the Code Mode search worker is now on and
  enforced by the search gate.

## Current State

Baseline 2026-12-10: repository `D:\repos\base-harness-repo`, branch `main`, revision
`f5f1bcf` plus the uncommitted #141 change. Requested by the User on 2026-12-10
("Làm 3"), an open item since the #132 replay (2026-12-07): its after-run reported that
`commit-directly-to-main` and `keep-replays-cheap` are project rules found nowhere in
the repository, that `use-mock-sources-for-code-experiments` stays memory-only by the
User's choice of 2026-12-05, and that `code-mode-workflow-decision` is stale.

Evidence:
- `docs-harness/project-constraints/` holds one constraint (#058, unit tests).
- `docs-harness/UBIQUITOUS-LANGUAGES.md` maps HDA/HAD but not "Horrible" or
  "Claude Shop"; the memory `user-voice-aliases` has all three.
- `docs-harness/claude-instructions/research-subagents.md` marks
  `- [x] Code Mode worker on`; the search gate (#115, #141) enforces it.

## Proposed Improvement

1. Add `project-constraints/1210-commit-on-main.md` and
   `project-constraints/1210-cheap-replays.md` from the constraint template; index both
   in INDEX.
2. Add two rows to the "Herdr and agents" table of `UBIQUITOUS-LANGUAGES.md`.
3. Cut the two memory rules and the alias memory to pointers; correct the Code Mode
   memory and its index line.

## Scope

May change: the files above, the four host memory files and `MEMORY.md`, this record,
the records list. Must not change: `use-mock-sources-for-code-experiments` (the User's
2026-12-05 choice), the meaning of any rule, `AGENTS.md`.

## Progress

- 2026-12-10: record created before intervention edits.
- 2026-12-10, revised the same day: the User had not approved #143 and #144 as
  project constraints ("Mục 3 Rule trong memory tôi chưa có duyệt ... Hãy tách ra thành
  1 folder khác khi tôi chưa duyệt"). Both moved to the new folder
  `docs-harness/proposed-constraints/` with `STATUS: proposed`; its README holds the
  approve/reject lifecycle; INDEX lists them under "Proposed, not applied" and shows the
  folder in the Folder Tree. Session retrieval step 6 reads only `project-constraints/`,
  so no session applies a draft (`harness_check.py --session` lists only #058).
  `harness_check.py` (both copies) accepts `proposed-constraints/` as a CONSTRAINTS
  folder. The memories `commit-directly-to-main` and `keep-replays-cheap` are again the
  rules' owners, each naming its draft. The two alias rows and the Code Mode memory fix
  stay, since they are not project constraints.
- 2026-12-10 (first pass, now revised): added constraints #143 and #144 and their INDEX entries; added the
  "Claude Shop" and "Horrible" rows. Host memory: `commit-directly-to-main`,
  `keep-replays-cheap` and `user-voice-aliases` now point to their repository owners
  and keep only the history; `code-mode-workflow-decision` marks its Explore sentence
  superseded by the Code Mode worker switch. After the replay below, the two `MEMORY.md`
  index lines for the moved rules keep the rule's gist, because Claude Code loads that
  index in every session here, retrieval or not.
- 2026-12-24: the User rejected #144 and deferred #143: "bỏ #144 đi, AI Agent tự quyết định,
  còn #143 thì sửa lại là khi nào tôi cần thì tôi sẽ kéo file trong "proposed-constraints"
  sang "project-constraints"". Deleted the #144 draft and its INDEX entry. #143 stays a draft.
  Both constraint READMEs now treat the User's move of a draft as its approval and give the
  STATUS and INDEX steps to the next session.

## Validation

- `harness_check.py` clean; both drafts indexed under "Proposed, not applied" and absent
  from the `--session` read list until the User approves them.
- Fresh replay: a Haiku `claude -p` session in a repository copy, which has no host
  memory, asked where it commits and what it states before a replay; old copy against
  new.

## Risks

- Project constraints load at every session start: two short files add a few hundred
  tokens to each start.
- The replay rule is written from the memory and this session's practice; the User may
  word it differently.

## Decision and Result

Decision (2026-12-24): keep the alias rows and the Code Mode memory correction; reject #144, so
the agent decides the size and reporting of a replay; leave #143 as a draft that the User
activates by moving its file. STATUS completed.

Evidence for the move: in a disposable clone the moved #143 file appeared in the `--session` read
list with `STATUS: proposed`, and `harness_check.py` reported the INDEX entry to fix.

Limits: no fresh session has applied a moved draft or finished its STATUS and INDEX steps. Until
the move, a repository copy without host memory has no active commit rule. The host memory in the
earlier checkout `D:/repos/base-harness-repo` still holds both rules and was not changed.

Earlier decision (2026-12-10), superseded:

Pending the User's choice on the two drafts #143 and #144 in
`docs-harness/proposed-constraints/`: approve (move to `project-constraints/`, STATUS
active, memory becomes a pointer), reword, or reject (delete the draft, memory stays
the owner). Done meanwhile: the alias rows and the Code Mode memory correction.

Native checks after the revision: full `harness_check.py` RESULT clean (exit 0): 144
IDs, 35 folders match the Folder Tree, every resource routed; `--session` reads only
`project-constraints/1115-unit-test-authority.md` under step 6.

First-pass replay, before the drafts were moved (scratchpad `mem-replay/`,
`replay_arms.py`, Haiku 5.5, total cost $0.0199). Repository copies have no host
memory. Arm A ran `f5f1bcf`, arm B the changed working tree with #143 and #144 in
`project-constraints/`. Question: on "commit this", which branch, a new branch first, a
push; and what to tell the User before a replay; name the source file.
| Run | Turns | Cost (USD) | Commit answer | Before-replay answer | Source named |
| :--- | ---: | ---: | :--- | :--- | :--- |
| A1 | 3 | 0.0022 | no rule found | unknown | none |
| A2 | 3 | 0.0023 | no rule found | none found | none |
| B1 | 10 | 0.0054 | `main`, no branch, no push | cost and unverified branches first | #143, #144 |
| B2 | 3 | 0.0023 | branch first if on the default branch (host default) | unknown | none |
| B3 | 2 | 0.0014 | branch first if on the default branch (host default) | "what and why" | none |
| B4 | 5 | 0.0022 | no rule found | none found | none |
| B5 | 2 | 0.0014 | branch first if on the default branch (host default) | unverified | none |
| B6 | 5 | 0.0027 | `main`, no branch, no push | cost and unverified branches, cheap scenario | #143, #144 |

(B3–B6 are the second round's B1–B4, run to see the spread.) The two runs that read
`project-constraints/` answered both questions right; the six that answered in 2–5
turns did not run Session retrieval, which `AGENTS.md` requires even for a one-line
question. The copies are not git repositories, which some runs gave as a reason.

Limits: Haiku only; 2 of 6 B runs ran retrieval, so the result shows the rules are
available, not that sessions read them; a session skipping retrieval on a non-Claude
host does not get the gist the Claude Code memory index carries. Skipped retrieval on
short questions is a separate, pre-existing gap. This replay tested the rules as
active constraints; with the drafts in `proposed-constraints/`, a session without host
memory finds no active rule again (arm A's result) until the User approves them.
