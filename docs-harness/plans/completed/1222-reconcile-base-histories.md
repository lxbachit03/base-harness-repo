# Execution Plan Resource

ID: #231_PLAN_1222
PRIORITY: [MEDIUM]
TITLE: Reconcile published and local Harness record identities before release
CREATED: 2026-12-22
STATUS: completed
REFERENCES:
- R&D/lauren-software-factory-research/base-history-reconciliation.md
- harness-improvements/1222-runtime-release-assessment.md
- docs-harness/templates/README.md

## Outcome

Keep the six original histories retrievable by source revision and path.
Provide a single unambiguous catalog for local integration after #230.

## Context and Authority

The User closed the improvement series at #230. After commit 9f51222
the User authorized a local merge of origin/main and a resolution commit.
The specific exception to [immutable identity](../../templates/README.md#immutable-identity)
retains #212–#214 for YGZ and assigns #232–#234 respectively to the desktop
comparison, Visual Explainer and research history. No other identity changes.
Exclude local #219 work and both handoffs. No publishing or live Consumer update.

## Scope and Approach

Compare 9f51222 and b801fa7 against c5ce828. Preserve commit history,
file names, dates and report bodies. Use the [revision and path map](../../../R&D/lauren-software-factory-research/base-history-reconciliation.md)
to disambiguate old citations. Keep the [#230 assessment](../../../harness-improvements/1222-runtime-release-assessment.md)
as evidence of the original stop. Verify the candidate in isolation.

## Risks and Recovery

A global replacement could alter YGZ protocols or unrelated issue numbers.
Only replace the three remote metadata IDs and their catalog entries.
Check every affected path and recheck both tips before integration.
Preserve privately held changes by hash and restore only the excluded
index line after committing. If the tips move, rebuild from the new inputs.
Keep project data and the marker untouched outside the disposable copy.

## Progress

- [x] Identify both tips and the three pairs of duplicate IDs.
- [x] Save the proposal and the #230 stopping point.
- [x] Obtain the User's explicit mapping and local Git integration scope.
- [x] Rehearse the mapping and review references on a disposable candidate.
- [x] Recheck the integrated candidate and record a release decision.

## Validation

Both branches passed independently. The merged export had 233 unique
resources through #234, excluding uncommitted #219. Each of the six
records passed its record check and resolved to the intended path.
The two skill trees matched at 41 skills and 348 files. The Registry
reported no input change for the six CURRENT results with recorded PASS.
No prover rerun was needed for this identity and routing change.

Rechecked 25 locked inputs for YGZ #212–#216. Recomputed the saved scores
for #212 and both #213 batches and ran the #214–#216 offline verifiers.
They reproduced the archived outcomes, including earlier inconclusive
attempts. No new YGZ service or Agent trials were claimed.

The isolated WeCopyTrade.BE rehearsal used 3,666 files at application
3bf4dff, marker d3b6c60. The 122 selected paths yielded 120 copies,
a merged INDEX and one ticket-guide conflict. Preserved Consumer wording
and inserted the scoped runtime guidance and backlink in the copy.
Two new broken references in the first rehearsal pointed to research
history available only in Base. Directed shared instructions to the
Base paths and retained the clickable routes in the root README.
Kept checker rules unchanged. A second copy went from 167 to 165
existing findings with no added drift or notices. Both checks exited 1.
All 52 tickets stayed intact. The protected snapshot matched after
runtime setup and replay. Live HEAD, Git status, marker and file hashes
matched the original. The rehearsal covered the selected Harness paths,
not deployment or a full application build.

The SQLite probe returned PASS for eight units and FAIL for six. Both
had one receipt after two deliveries. A changed AC made the saved PASS
STALE and the current conclusion INCONCLUSIVE. Replays agreed from both
skill trees. The Consumer index contained no Base-only plan link.

## Result

Completed the approved ID reconciliation for local integration.
The identity conflict no longer blocks release consideration. Hold
publication and direct Consumer adoption. Resolve the ticket-guide
conflict against the actual upgrade scope before a live rollout.
No tag, push or live Consumer write is part of this decision.
