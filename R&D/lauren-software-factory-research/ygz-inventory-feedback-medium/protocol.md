# Astra 6.3 effort replication for blinded YGZ inventory repairs

[Improvement #221](../../../harness-improvements/1221-ygz-inventory-feedback-medium.md) compares medium effort
with the saved max-effort results of [#220](../ygz-inventory-repair-feedback/README.md).
Use the [entire original protocol](../ygz-inventory-repair-feedback/protocol.md),
including the ROOT-substitution prompt, [ticket](../ygz-inventory-repair-feedback/ticket.md),
three ordered notes, 600 seconds, at most three checks, source scope, scoring
and interruption rules. All ten new sessions use gpt-6.3-astra with the
explicit medium effort setting. Verify actual profile and note any drift.

## Match before dispatch

Pair by original variant, arm and wave. Use fresh anonymous directories
and independent sessions without chat history or baseline reports.
Keep the same candidate and arm order as the completed #220 pairs.
Use the original Base retrieval material from ed7862f, the same pinned
YGZ source, [candidate generator](../ygz-inventory-repair-feedback/study.py),
[check script](../ygz-inventory-repair-feedback/check.py), dependency set,
runtime image and both datasets. Check the full input tree (excluding
build outputs and scratch) against each original worker fingerprint.
Use the original audited controls as reference. Rebuild and grade the
new submissions on fresh local databases. Do not present control or
held-out results to participants. No new skill or product policy.

## Analysis fixed in advance

- Compare medium A versus medium B first. Then match medium versus max
  for each arm and report all four cells. Also show medium B versus max A
  as an operational comparison of two different configurations.
- Report correct initial and updated diagnoses, direction of changes,
  correct edits, preservation of the good implementation, regressions,
  failed or missing evidence, edit rounds and additional corrections.
  Use #220 denominators, including 43 passing cases on the four faulty
  inputs and 15 per submission. Report session and technical outcomes
  separately.
- Report cumulative token use to submission and to session end, including
  cache once, uncached input plus output, and mean time to submission.
  Exclude coordinator work, grade runs and interrupted attempts from
  completed-arm totals. Give the paired directions. The max reference
  is historical, not a contemporaneous randomized effort assignment.
  Keep cache, launch order, shared host load and sample size visible.
- Evaluate whether observed correctness holds at lower total usage and
  whether runtime access changes a diagnosis or prevents a regression.
  No equivalence claim from one pair per variant. Inspect and document
  discrepancies before recommending a default.
