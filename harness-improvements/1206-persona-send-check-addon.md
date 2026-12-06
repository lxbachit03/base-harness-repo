# Harness Improvement Resource

ID: #129_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Add a Plain / Controlled (STE-lite) + Send check persona with three rules borrowed from Caveman
CREATED: 2026-12-06
STATUS: completed
REFERENCES:
- docs-harness/PERSONA.md
- R&D/caveman-research/reports/Caveman cuts chat prose but saves little in agent sessions - borrow its rules, do not install.md
- harness-improvements/1124-persona-plain-ste-lite.md

## Objective

`PERSONA.md` offers a new persona option, "Plain / Controlled (STE-lite) + Send check",
in the same "select exactly one" list and format as the others. It applies every
STE-lite rule plus three add-on rules: a pre-send check, bounded status lines during
tool runs, and full sentences for security warnings, irreversible actions and questions
to the User. The "Plain / Controlled (STE-lite)" option and the current selection stay
unchanged.

## Purposes

- [x] Take the three rules the Caveman study found new beyond STE-lite, without
  installing Caveman or its hooks (User request, 2026-12-06).
- [x] Offer them as a persona the User selects like the others, next to an untouched
  STE-lite option (User clarification, 2026-12-06).

## Current State

Baseline: repository root `D:\repos\base-harness-repo`, `main` at `27c092f`, untracked
`R&D/caveman-research/` and `R&D/gsap-research/` (other R&D sessions). `PERSONA.md`
lists six personas, STE-lite selected. The Caveman `rnd` study (verdict Borrow) found
that STE-lite already covers Caveman's sentence rules; the new parts are the pre-send
check, bounded tool-run status and the explicit list of moments that need full
sentences (`skills/caveman/SKILL.md` at Caveman commit `c1b12c1`, Apache-2.0).

## Proposed Improvement

Add one persona entry after STE-lite. Its description points to the STE-lite rules
instead of copying them, then lists the three add-on rules. Leave it unchecked: the
User chooses the selection.

## Scope

Changes: `docs-harness/PERSONA.md`, this record, `harness-improvements/README.md`. Not
changed: the STE-lite text, the selection, the scope, safety boundary and fallback
rules of `PERSONA.md`, report or file writing rules.

## Progress

2026-12-06, first form: an add-on section outside the persona list with a `[x]` Send
check checkbox, and a fallback rule changed to count persona options only.
2026-12-06, revised at the User's request: the add-on section is removed and the
fallback rule restored to its original text; the rules now live in the new persona
option, unchecked.
2026-12-06: the User selected the new persona (STE-lite unchecked, text unchanged) and
asked for the replay; replay run and recorded below.

## Validation

- `harness_check.py` (quick and full) on the repository.
- Diff review: STE-lite text and the selection unchanged; the first form fully removed.
- Fresh replay (pending): two fresh read-only agents answer the same Vietnamese question
  that needs a short multi-step tool run, one with a scratchpad copy of `PERSONA.md`
  where STE-lite is the only `[x]`, one where the new option is the only `[x]`. Compare:
  no opener that announces the plan, no recap closer, one status line per phase, facts
  and paths equal.

## Risks

- Host rules (for example a desktop app's wrap-up or progress prompts) may ask for
  status text. Mitigation: the rule bounds chatter between tool calls and keeps any
  status line the host asks for.
- The new description depends on the STE-lite entry; a later edit there changes both.
  This is intended: one source for the shared rules.

## Decision and Result

**Keep.** `harness_check.py --quick`: clean. Full run: 129 unique IDs, 129 index
entries match; the only drift is 30 pre-existing broken links inside
`mock-sources/YGZ-harness-replay/` (noticed, not touched).

Replay, 2026-12-06: two fresh read-only Sonnet subagents started from this session at the
User's request, run in parallel. A read a scratchpad copy of `PERSONA.md` at `HEAD`
(STE-lite the only `[x]`); B read the changed file (the new option the only `[x]`). Same
Vietnamese question: where `rnd` writes its output, how many studies `R&D/` holds, and
what to watch before deleting an old study; sources limited to `.agents/skills/rnd/SKILL.md`
and an `ls` of `R&D/`. Each returned its user-facing text verbatim, labelled before,
between and after tools.
- Both: no opener that announces the plan, no text between tool calls, the same core
  facts (output layout, 22 entries: 19 `*-research` folders and 3 loose `.md` files,
  SKILL.md has no deletion rule), paths exact, STE-lite sentence rules followed.
- A (STE-lite): about 520 words; listed all 19 folder names; ended with an offer of
  more help ("Nếu bạn muốn, tôi có thể tìm giúp ...").
- B (STE-lite + Send check): about 330 words, roughly 35% shorter, with no fact from A's
  core answer lost; ended with the offer turned into a full-sentence question ("Bạn có
  muốn tôi tìm các liên kết ...?").

Result: the option was retrieved and exercised; replies got shorter while facts stayed.
Limits: one question, one model, subagent context rather than a main session; the
tool-run rule was not differentiated, because neither arm wrote text between tool calls;
the closing-offer rule is ambiguous where an offer is phrased as a question, which the
full-sentence rule then keeps (Caveman's own text has the same overlap). The User
decided on 2026-12-06 to keep the rule as written; a closing offer phrased as a question
stays allowed.
