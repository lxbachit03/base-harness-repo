---
name: harness-check
description: Report Harness drift and proposed fixes. Include formal evidence status or a raw requirements comparison when requested.
disable-model-invocation: true
---

# Harness Check

Keep status checks read-only. Check structure by default. Include formal
evidence status or a requirement comparison when the User asks for it.

## 1. Run the script

From the repository root:

```text
python -I .agents/skills/harness-check/scripts/harness_check.py
```

For automation or a large report, add `--json` to the same command.
See [JSON fields and examples](references/json-output.md). Preserve
repeated rows, review items and exit 2 even when other checks passed.

Exit 0 is clean, 1 is drift, 2 is an error to report verbatim. The output opens
with one line per row and the RESULT line, then each row's items under
`[<status>] <check> items:`. A host may cut a long output and save no file for a
failing run, so send a full run to a file (`... harness_check.py > <scratch file>`)
and read that file. Each row names its check, its result and the owner of the
rule it enforces; `info` rows give context and are not drift. `--quick` runs
only INDEX's session-start alignment check. `--session --model <id>` adds
the [session read list](../../../docs-harness/INDEX.md#session-retrieval)
without changing RESULT. Include effort only if the runtime reports it. Override the
default host with `--host claude|claude-other|agy|other` as INDEX directs.
The list selects enabled exact add-ons and checks hook scope separately.
A Claude model on Antigravity gets both sets of instructions.
`--next-id KIND [--slug SLUG]` runs only the `ids` row and its own row, for a
writer creating a resource. `--record PATH` runs only the `record-*` rows, for
one improvement record.

### One ticket

Use `--ticket "<path>"` for a ticket folder or its `ticket.md` under
`docs-harness/tickets/active/` or `completed/`. Add `--check-resolution`
to evaluate resolution while the ticket is still in progress.
Follow the [ticket guide](../../../docs-harness/tickets/README.md#automated-ticket-checks)
for timing, defaults and interpretation. This mode checks the selected
workspace and its links without running the full inventory. Report
blocking IDs, optional items and evidence gaps. Leave acceptance,
status changes and closure to the authorized ticket workflow.

### PRD or FRD research

Use `--prd "<ticket-folder>"` for a focused comparison of Markdown,
HTML and open User questions. Follow [PRD report consistency](../../../docs-harness/tickets/README.md#prd-report-consistency).
The normal full check and `--ticket` include this comparison for tickets
with research. Identify the report, AC, question and DoD IDs involved.
Report a skipped DoD comparison separately. A matching pair can still
omit the same BA criterion.

### Domain knowledge

Run `python -I .agents/skills/harness-check/scripts/harness_check.py --domain`
from the repository root for a focused review. Follow
[change selection and interpretation](../../../docs-harness/domain/README.md#check-metadata-and-change-impact)
for committed changes, explicit paths or an export. Report invalid
records and recorded stale claims separately from candidates for
revalidation. Name each source or dependency and the next claim to
check. A read-only review leaves tags, policy and freshness untouched.

### Formal evidence on request

When asked about registered models, stale evidence or formal status,
add `--formal` to the normal command. Add `--full` for every check and
`--baseline FILE` for impact since a supplied registry report. Both
options can be used together. See
[Harness status](../../../docs-harness/formal-verification/README.md#harness-status).
Keep the quick session check unchanged.

Follow the status path in [$formal-verification](../formal-verification/SKILL.md).
Use the rows to separate freshness, recorded verdicts and changes since
baseline. State which claims the catalog covers. A clean report or empty
impact leaves unregistered behavior unassessed. Name affected claims
and propose the smallest rerun in dependency
order. A current failure still needs attention. Report unavailable proof
as inconclusive. Leave solvers, repairs and evidence updates out of status
checks. Handle an explicit request for new proof separately.

For a consumer, report each `formal-git` exposure separately from freshness.
Ignored personal files are expected. Use
[consumer setup](../../../docs-harness/formal-verification/README.md#consumer-setup)
to propose a private copy or restore. Keep status read-only. Leave
tracked files and the Git index untouched.

Without Python 3, run the checks in the table below by hand and report the
script run as unattempted.

Done when you hold the RESULT line, every row and every item list.

## 2. Compare the raw requirements when asked

Run this step only when the User asks whether the repository meets their
requirements; a plain status request skips it. Run the script with
`--requirements` to print `docs/raw-requirements/` after its rows, then apply
[its README](../../../docs/raw-requirements/README.md): for each node whose
text states something the repository must have or do, find the
implementation evidence. Script rows, the session-start context and targeted
lookups supply most of it.

Done when every such node is backed by evidence or listed as a mismatch with
its file, node title and quoted text.

## 3. Report

Lead with the RESULT line. Take every count and class from the rows and their
items; a link problem comes from a `links` item, not from a scan or resolver of
your own. Then list each drift row, the `links` info row for files outside
`docs-harness/` (each file may sit on another branch or be gone), and each
requirement mismatch when step 2 ran, with a concrete proposal, as the
[risk and proposal constraint](../../../docs-harness/harness-constraints/0812-risk-proposal-suggestion-cross-link.md)
requires; summarize the passing checks in one line; and name every
unattempted check, including a requirement comparison step 2 skipped.
Proposals wait for the User's decision, and
`docs/raw-requirements/` stays exactly as the User wrote it.

Done when every finding carries a proposal and every gap in proof is named.

## Checks

| Check | Verifies | Rule owner |
| :--- | :--- | :--- |
| `routing` | Every `docs-harness/` file with an `ID:` line is linked from INDEX, directly or through a folder README.md that INDEX links (templates excluded) | INDEX.md > Session retrieval |
| `index-links` | Every local INDEX link and anchor resolves; in a consumer repository (git does not track `docs-harness/`) a missing target under a base-only path (`harness-improvements`, `docs/raw-requirements`, `docs/tools`, `Lessons`, `R&D`) is `info` | INDEX.md > Session retrieval |
| `folder-tree` | Shared folders on disk and in INDEX's Folder Tree match both ways. Personal Registry data stays outside the tree. | INDEX.md > Session retrieval |
| `base-revision` | In a consumer only, an `info` row: the first line of `docs-harness/.base-revision` that the last sync wrote, or "base revision unknown" | harness-retro LOOP.md > 5. Sync to the consumer |
| `ids` | IDs are unique, sequence numbers unreused, and the name prefix and CREATED match the ID date | templates/README.md > Immutable identity |
| `metadata` | Required fields, PRIORITY, plan lifecycle, ticket identity, creation date, source and status in active and completed folders. Scoped checks show `ticket-lifecycle`. | templates/README.md > Common metadata and tickets/README.md > Work and lifecycle |
| `domain-metadata`, `domain-freshness` | Canonical paths, both classifications, identity, evidence fields and recorded validation state | domain/README.md > Check metadata and change impact |
| `domain-impact`, `domain-review` | Changed paths, dependent domains and manual review gaps. A match selects claims to inspect. | domain/README.md > Freshness after changes |
| `ticket-records` | Ticket links, folder README, decision index and dated records, applicable artifact manifests, populated Acceptance Criteria and Validation for resolution and completion | tickets/README.md > Ticket records and decision history |
| `ticket-dod` | Unique User item IDs, open priorities and defaults, closed outcomes and dates, required blockers and optional closeout | tickets/README.md > Ticket DoD |
| `ticket-prd`, `prd-review` | Paired report entries, quoted AC text, question links and pending questions against open User items. Scope notes identify any excluded reports or missing ticket. | tickets/README.md > PRD report consistency |
| `ticket-review` | Informational IDs, recorded defaults and unchecked criteria that need review. Check what the evidence establishes. | tickets/README.md > Evidence and handoff |
| `index-entries` | Each ID entry in INDEX and in the folder READMEs it links matches its file's ID and PRIORITY, once per route | templates/README.md > Routing and proof |
| `links` | Local links and anchors in Markdown resolve, with exact letter case (`.claude/skills`, `docs-harness/templates`, `mock-sources` and personal Registry data skipped); base-only targets in a consumer as in `index-links`; in a consumer, a missing file outside `docs-harness/` linked from inside it is one `info` row that lists every such link; each item names `file:line` | templates/README.md > Routing and proof |
| `skill-mirror` | `.agents/skills` and `.claude/skills` are byte-identical | docs/tools/claude/README.md > 7.1 |
| `folder-readmes` | Every `docs-harness/` folder outside template scaffolds has README.md; a folder that a ticket `docs/README.md` manifest links, and every folder inside it, is exempt and listed in an `info` row | docs/raw-requirements/skills/init-harness-repo.json > Yêu cầu 1.6 |
| `formal` | With `--formal`, check registered inputs and recorded verdicts. List exceptions, or all checks with `--full`. | docs-harness/formal-verification/README.md > Harness status |
| `formal-git` | Report tracked or addable files under the consumer's personal and previous registry locations and records outside personal storage. | docs-harness/formal-verification/README.md > Consumer setup |
| `formal-impact` | With `--formal --baseline FILE`, show affected checks and dependents separately from existing drift. | docs-harness/formal-verification/README.md > Harness status |
| `requirements` | With `--requirements`, every `docs/raw-requirements/` JSON file parses; its text is printed for step 2 | docs/raw-requirements/README.md > JSON format |
| `next-id` | With `--next-id`, prints the next ID (max + 1), CREATED in Asia/Bangkok and, with `--slug`, the file name; a lowercase-kebab-case slug whose file is free passes | templates/README.md > Immutable identity |
| `record-metadata` | With `--record`, the record sits directly in `harness-improvements/`, is named `MMDD-kebab-case.md`, has every metadata field, an `IMPROVE_HARNESS` ID, TAG and a valid PRIORITY | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-sections` | With `--record`, every `##` section of `templates/harness-improvement.md` in order, `Purposes` directly after `Objective` with a `- [ ]` or `- [x]` item | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-listed` | With `--record`, one entry in `harness-improvements/README.md` with the file's ID and PRIORITY | improve-harness SKILL.md > 1. Preserve the baseline |
| `record-status` | With `--record`, `completed` has a Decision and Result that does not open with "pending"; `active` names a pending proof or choice | improve-harness SKILL.md > 4. Decide and report |
| `record-backup` | With `--record`, each `~/.harness-backup/<stamp>/` the record names has `RESTORE.md` and holds each backup copy's SHA-256 there; `info` when it names none | improve-harness SKILL.md > 2. Change the owning contract |
| `findings` | With `--findings`, each `- ` line on stdin has the review finding shape, and its quote matches the cited file within 2 lines; a command source is taken as given | improve-harness SKILL.md > 1. Preserve the baseline |

The `--quick` mode runs the first four rows. The `--findings` mode runs only its
own row, for `improve-harness` review findings.
