# Execution Plan Resource

ID: #231_PLAN_1222
PRIORITY: [MEDIUM]
TITLE: Reconcile published and local Harness record identities before release
CREATED: 2026-12-22
STATUS: active
REFERENCES:
- R&D/lauren-software-factory-research/base-history-reconciliation.md
- harness-improvements/1222-runtime-release-assessment.md
- docs-harness/templates/README.md

## Outcome

Prepare one release candidate with both histories, unambiguous record
identities, working references and a reproducible Consumer rehearsal.
Keep each original commit and the meaning of all six colliding records.

## Context and Authority

The User closed the improvement series at #230 and requested a separate
active plan and detailed R&D proposal for additional work. This plan
authorizes no implementation. The remote main and local main forked from
2.1.0. See the [collision map and steps](../../../R&D/lauren-software-factory-research/base-history-reconciliation.md)
and [release assessment](../../../harness-improvements/1222-runtime-release-assessment.md).
The [identity rule](../../templates/README.md#immutable-identity) reserves
the resolution of ambiguous collisions to the User.

## Scope and Approach

The Base maintainer should refresh the two tips and pending local paths,
then present the exact mapping and its effect on references for a User
decision. Rehearse an accepted mapping on disposable exports. Preserve
the original identities in their historical context. Recheck routing,
mirrors, registered inputs and the selected Consumer paths. Keep any
live Git integration, publication or Consumer change separately authorized.

## Risks and Recovery

A numeric reference can silently change meaning. Classify each by source
revision and named record before updating any link. Hold ambiguity for
review. Stop if either tip, the working scope or the approved mapping
changes. Use a fresh export, leaving original refs and local work intact.
Do not propagate this Base plan into a Consumer's active plan list.

## Progress

- [x] Identify both tips and the three pairs of duplicate IDs.
- [x] Save the proposal and the #230 stopping point.
- [ ] Get a decision on identity policy and the exact integration scope.
- [ ] Rehearse the mapping and review references on a disposable candidate.
- [ ] Recheck the integrated candidate and record a release decision.

## Validation

Require unique full IDs and numeric sequences, six retrievable histories
and verified references, matching skill trees, clean candidate checks,
reviewed formal impact and no added drift on a separate Consumer copy.
Compare the real Consumer's paths and Git state before and after.

## Result

Open for a future decision. Neither history has been reconciled.
This plan is outside the completed improvement series.
