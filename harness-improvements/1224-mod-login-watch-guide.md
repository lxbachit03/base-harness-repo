# Harness Improvement Resource

ID: #263_IMPROVE_HARNESS_1224
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add the mod-login-watch guide to the Claude Code mods
CREATED: 2026-12-24
STATUS: completed
REFERENCES:
- docs-harness/claude-instructions/mods/README.md
- docs-harness/claude-instructions/mods/login-watch.md

## Objective

The session-start mod check covers `mod-login-watch`, and a guide holds its install, update
and remove steps.

## Purposes

- [x] Warn the User before the claude.ai login ends, on each machine that uses the Harness.
- [x] Keep the finding that use does not extend a login, so no later session builds a ping mod.

## Current State

Baseline: `main` at `838e072`, clean. The User asked for a mod that pings Claude to avoid
new login prompts. The Claude Code authentication documentation says "Using Claude Code
doesn't extend the login", so the User accepted a warning mod. `mod-login-watch` 0.1.0 is in
`lxbachit03/claude-mods` (commit `1fddd06`) and installed at user scope on this machine. The
mods README did not list it, so other machines would not be offered it.

## Proposed Improvement

Add `login-watch.md` and one `[x]` line in the mods README.

## Scope

The two files above, the User guide in `docs/claude-mods/` (a page and its README row, which
the User approved), this record and its README entry. No change to other mods, rules or the
session-start steps. No formal claim is affected.

## Progress

- 2026-12-24: the User approved the push, the install and this guide.

## Validation

- Mod: `claude plugin validate` passed and `claude plugin test` passed 11 of 11 on the published
  folder. `claude plugin list` shows `mod-login-watch@claude-mods` 0.1.0 enabled.
- Fresh replay, 2026-12-24: one `claude -p --model haiku --tools Read` session, told to skip
  other session retrieval. Scenario: the mod is the only one missing and the marketplace is
  already known. Criteria: ask once before installing; update the marketplace, then install
  and check the list; decline a ping mod with the reason. The session read the guide and met
  all three. It ran no command, so the replay does not test the commands themselves; the
  update and install commands were run by the main session.
- Not tried: an install on another machine, and the Update and Remove steps.
- `harness_check.py` full and `--record`: clean.

## Risks

- The README line loads at every session start. Mitigation: two lines; details stay in the
  guide.
- The status line, toast and notification were seen only with simulated dates. Proposed
  response: check them on screen from 2027-01-12, 7 days before the current end date.

## Decision and Result

Decision: keep. The README offers the mod and the guide leads a fresh session to the right
steps.

Noticed during the work: a script that read `harness-improvements/README.md` through the
`REPL` `file().text()` helper got `mod-read-router` notes instead of the file, and writing
the result back replaced the file. It was restored from `HEAD` before any commit. Proposed
response, not applied: change files with exact-string edits, and keep project files whole
with `/mod-read-router files project off`.
