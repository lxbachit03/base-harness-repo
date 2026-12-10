# Harness Improvement Resource

ID: #152_IMPROVE_HARNESS_1210
TAG: [IMPROVE_HARNESS]
PRIORITY: [NORMAL]
TITLE: Exempt raw-evidence and source-copy folders that a ticket docs manifest lists from the folder README check
CREATED: 2026-12-10
STATUS: completed
REFERENCES:
- .agents/skills/harness-check/scripts/harness_check.py
- .agents/skills/harness-check/SKILL.md
- docs-harness/tickets/README.md
- docs/raw-requirements/skills/init-harness-repo.json
- harness-improvements/1115-folder-readmes.md

## Objective

`check_readmes` does not count a folder without README.md when the folder, or a folder above it inside the same ticket `docs/` folder, is linked from that `docs/README.md` manifest; an `info` row lists every exempted folder. `tickets/README.md` states the same exemption. `docs/raw-requirements/` is unchanged.

## Purposes

- [x] Copied source trees and raw evidence folders stop needing generic READMEs that carry no information (handoff candidate 5; User decision relayed by t1d on 2026-12-10).

## Current State

Baseline: repository root `E:/personal/base-harness-repo`, branch `main`, revision `1c76164`, status `?? .claude/launch.json` (not touched). `harness_check.py` full and quick runs: `RESULT: clean (exit 0)`.

Request: a `matt-retro` handoff written in the consumer repository WeCopyTrade.BE
(`E:/lfglobaltech/harness-v8/WeCopyTrade.BE/docs-harness/harness-handoff.md`, 2026-12-10 10:15 UTC,
revision `825b93eeb` on `feature/payment-gateways-reconciliation`) listed 7 candidates from a
harness-check cleanup session (240 broken links and 65 folders without README brought to
`RESULT: clean`). This base session and the consumer session (terminal t1d) rechecked each candidate
against this repository in three read-only rounds; t1d then sent "APPLY ... with the User's approval"
for the agreed scope.

Handoff candidate 5 (No-ops / Automated checks): 65 of 215 folders had no README.md, for example `e2e-evidence/.../api`, `RiskAssistant_v2.0_source/RiskAssistant/{App,Core,...}`, `one-phase-mt5/docs/flows/.../evidence-images/local`. The agent wrote 65 generic READMEs ("Artifact folder X under Y. It holds reference or evidence files ...") that satisfy the check and carry little information.

The User decided (relayed in the APPLY message): exempt the raw-evidence or source-copy folders under a ticket `docs/` that its `docs/README.md` manifest lists; implement it as a `check_readmes` exemption only; leave `docs/raw-requirements/` (User-owned) unchanged and describe the exemption here so the User can update requirement 1.6 text.

## Proposed Improvement

- `check_readmes`: exempt a folder without README.md when it or a folder above it, below the nearest `docs/` folder under `docs-harness/tickets/`, is the target of a link in that `docs/README.md`. An `info` row lists every exempted folder.
- `tickets/README.md`: the folder README sentence names the exemption.
- `SKILL.md` `folder-readmes` row names it. Mirror synced.

Text for the User to place in `docs/raw-requirements/skills/init-harness-repo.json` > Yêu cầu 1.6, if they want the requirement to match: "Ngoại lệ: thư mục chứa bằng chứng thô hoặc bản sao mã nguồn nằm trong `docs/` của một ticket, được manifest `docs/README.md` của ticket đó liệt kê (bằng link), cùng mọi thư mục con của nó, không cần README.md."

## Scope

The script, `SKILL.md` and its mirror, `tickets/README.md`, this record and its list entry. `docs/raw-requirements/` stays as the User wrote it.

## Progress

2026-12-10: record created before the edits; implemented as proposed; checked in this repository and a scratch consumer copy.

## Validation

Proof run 2026-12-10, this repository: `harness_check.py` full run `RESULT: clean (exit 0)`; `.agents/skills/harness-check` and `.claude/skills/harness-check` byte-identical (`cmp`). Scratch consumer copy (`AGENTS.md`, `docs-harness/`, `.agents/`, `.claude/skills/` copied into a fresh `git init` folder; git tracks nothing, so `consumer()` is true), with fixtures, checked by the HEAD script (`1c76164`) and the new one with `--root`:
- The manifest `T-3-code/docs/README.md` links `src/` and `evidence/`: `src`, `src/App`, `src/Core`, `evidence`, `evidence/api` (5 folders) move from `folder-readmes` drift (old: 6 of 38) to the new `info` row; `docs/unlisted` stays drift (1 of 38).
- This repository: `folder-readmes` ok, no exempt folder.

Not attempted: a fresh agent replay of ticket intake with a source copy.

## Risks

- The script cannot see whether a listed folder holds raw evidence or a source copy; the manifest row's Type states it. A folder of AI-written artifacts that the manifest links is exempt too.
- `docs/raw-requirements/skills/init-harness-repo.json` > Yêu cầu 1.6 still says every folder; the User updates it with the text in Proposed Improvement if they want the requirement to match.

## Decision and Result

Decision (2026-12-10): keep; STATUS completed. Proven by the check runs above as in #116; requirement 1.6 text left to the User.
