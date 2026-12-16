# Harness Improvement Resource

ID: #197_IMPROVE_HARNESS_1216
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Generate and verify the initial Harness scaffold from interview answers
CREATED: 2026-12-16
STATUS: completed
REFERENCES:
- .agents/skills/init-harness-repo/SKILL.md
- .agents/skills/init-harness-repo/scaffold.md
- docs/raw-requirements/skills/init-harness-repo.json
- harness-improvements/1003-init-harness-repo-skill.md
- harness-improvements/1215-private-consumer-verification.md

## Objective

Use the four interview answers to preview, generate and independently
check the minimal Harness. Report exact conflicts and verification gaps.

## Purposes

- [x] Keep path and content generation consistent across agents.
- [x] Preserve existing files and the User's choices about conflicts and Git.
- [x] Check both directions of routing, the import and toggle rules on disk.

## Current State

Clean main at `b8e4f7c` in E:/personal/base-harness-repo, 27 commits
ahead. The User selected #197 after #196. All six registered checks
were CURRENT with recorded PASS before edits. None covers initialization.

Both copies of init-harness-repo consist of instructions and a Markdown
reference. A previous replay produced eight files and 18 links. The
agent had to rebuild the output and verify it manually. A nested Harness
folder was untested. The base already has its own working Harness.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 1,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1003-init-harness-repo-skill.md:208` — "The coordinator re-ran file listings, link resolution, placeholder search and" — Run the checks in a reusable command.
- `harness-improvements/1003-init-harness-repo-skill.md:233` — "`{{TO_ROOT}}` was exercised only with a one-segment harness folder." — Derive the depth from the selected folder and check nested output.

## Proposed Improvement

Read the existing fenced templates directly from scaffold.md. Let the
skill own interviews, conflict decisions and follow-up. Replace the
generator if the same templates gain an equivalent native renderer and
validator.

## Scope

The two copies of init-harness-repo, root guide, this record and its
index. Exercise generation only on disposable targets. Leave the base
instructions, personal data, Registry and Git settings untouched.

## Progress

2026-12-16. Checked the User's requirements, template inventory, prior
replays and current working tree.
Added `scripts/scaffold.py` in both copies of the skill. Preview runs by
default. The operator supplies the exact approved paths to keep. Only
`--write` creates files. It checks the proposed routes, uses exclusive
creation and verifies the result from disk. `--check` repeats verification
without writing. Both text and JSON reports distinguish kept files.
Added encoded link targets for custom names while preserving display text.

## Validation

**Default result.** A clean target produced eight files, 18 local links
and zero missing targets. All eight contents matched independent
substitution of the templates at `b8e4f7c`. Both mindsets, the import and
the two toggle rules remained present. A nested folder, spaces, Vietnamese
text, parentheses, a percent sign, a hash sign and a custom routing name
also passed. Both copies gave identical check results.

**Conflict handling.** Preview and check preserved target hashes. A
file added between planning and writing stopped the write before any
creation. Keeping AGENTS.md produced seven new files and 12 links.
Keeping both roots and an internal README created the other five files.
The existing files, personal and former Registry data, ignore rules and
base revision marker kept their bytes. A repeated write without new keep
decisions reported conflicts. Keeping every file wrote nothing.

**Refusals and drift.** Corrected an early preview that accepted a root
instruction filename as a folder. Rechecked both root names, traversal,
absolute paths, reserved names, protected stores, a file blocking a
directory, a case collision and a Windows junction. All stopped before
writing. The disk check caught a missing target, an incorrect backlink,
a missing import, broken toggles, a placeholder and a changed goal.
Altered template copies with an extra destination, unknown token or
broken route, toggle or import also failed before creation.

**Fresh replay.** A new worker used the updated skill with supplied
interview answers in a disposable Git repository. It kept AGENTS.md,
created seven files in the root and a nested Harness, independently
resolved all 12 links and found the manual merge text. A second preview
reported eight conflicts without changing any bytes or timestamps.
No repeated questions or real User prompts.

**Git.** The worker found that ignore reporting missed kept AGENTS.md.
Included kept files and labeled them separately. Repeated preview,
creation and verification on a second target. The worker rechecked
the original target against `git check-ignore -v`. Both identified
AGENTS.md and the two layer READMEs as ignored. A negated rule restored
CLAUDE.md. A non-Git folder reported unavailable ignore checks.

**Repository.** Record, findings, ID, routing, link, mirror and diff
checks passed. All six formal checks remained CURRENT with recorded
PASS. No registered input changed and no solver rerun was needed.

## Risks

A kept entry point may leave the Harness unreachable. Provide the
generated text for manual merging and identify unverified routes.
After an interrupted write, inspect the listed files and preview again.
The generator does not undo earlier creations or overwrite existing work.

## Decision and Result

Decision: keep. The generator checks the initial scaffold. The skill
retains the interview, cancellation and ignore decisions. The replay
used supplied answers. No live consumer was initialized, no manual
merge or Git rule edit was performed, and no later agent session inside
the generated Harness was evaluated.
