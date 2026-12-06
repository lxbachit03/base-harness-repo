# Harness Improvement Resource

ID: #125_IMPROVE_HARNESS_1206
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Name rnd report files and notes folders in English
CREATED: 2026-12-06
STATUS: completed
REFERENCES:
- .agents/skills/rnd/SKILL.md
- .claude/skills/rnd/SKILL.md

## Objective

An `rnd` study names its report file and its notes folder with an English, ASCII-only
title. The report's Vietnamese H1 states the same verdict.

## Purposes

- [x] Keep new R&D paths in English after the User had every Vietnamese file and folder
  name under `R&D/` renamed on 2026-12-06 ("convert các tên file tiếng việt sang english
  đi", then "Sửa skill rnd").
- [x] Avoid paths with Vietnamese characters, which need percent-encoding in links and
  break Windows console output.

## Current State

Baseline: `main` at `1d7a7dd` plus the uncommitted rename of 27 Vietnamese names under
`R&D/` and their links. The two `rnd` `SKILL.md` mirrors are identical. The Output section
says the report title "names the verdict as a claim", with a Vietnamese example, and that
the notes folder repeats it, so every study made so far got a Vietnamese file name.

## Proposed Improvement

In the Output section of both mirrors, say that `<Report title>` is the verdict as a claim
in English with ASCII characters only, give an English example, and keep the Vietnamese
claim for the report's H1. `references/report.md` already points to an English-named
example after the rename and keeps its Vietnamese H1 skeleton.

## Scope

May change: the Output paragraph of both `rnd` `SKILL.md` mirrors, this record and its line
in `harness-improvements/README.md`. Must not change: the report language, the skill
description, the steps, the references or the evals.

## Progress

- 2026-12-06: record created; Output paragraph edited in both mirrors.
- 2026-12-06: static checks and one fresh replay run; decision keep.

## Validation

- Static: mirrors identical, description unchanged, `harness-check --quick` clean, diff only
  in Scope.
- Fresh replay (bounded): a fresh agent reads only the `.claude` mirror of `rnd` and, without
  researching, states the exact report path, notes folder and H1 it would write for a
  named target with a given verdict. Pass when the path and folder are English and ASCII,
  the folder matches the file title, and the H1 is Vietnamese.

## Risks

An agent may also write the report body in English. The Output tree still marks the
report as Vietnamese, and the H1 rule keeps the title Vietnamese inside the file.

## Decision and Result

Decision: keep.

Static checks, 2026-12-06: the two mirrors are byte-identical (`cmp`); each changes only
the Output paragraph (4 lines in, 3 out); the description line is unchanged;
`harness-check --quick`: `RESULT: clean (exit 0)`.

Fresh replay, 2026-12-06: one fresh general-purpose subagent on Sonnet 5.5 read only the
`.claude` mirror, ran nothing, and was given the target `obra/superpowers` with a Borrow
verdict in one English sentence. It was not told the naming rule or the pass criteria.
Cost: 57,361 subagent tokens, one tool call, about 5 seconds.

- Report path: `R&D/superpowers-research/reports/Superpowers controls over-engineering well
  with a disciplined process but is too heavy to install so only its ideas are worth
  borrowing.md`: English, ASCII. Pass.
- Notes folder: the same title under `research_notes/`. Pass.
- H1: a Vietnamese sentence with the same claim. Pass.

Limits: one run, one model, a path-only question; it does not show a full study run. The
title it chose is long; the rule asks for a claim, not a length.
