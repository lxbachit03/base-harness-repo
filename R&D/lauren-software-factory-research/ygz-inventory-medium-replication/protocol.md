# Replication of blinded YGZ inventory repairs at medium effort

[Improvement #222](../../../harness-improvements/1221-ygz-inventory-medium-replication.md) repeats
[the medium trial](../ygz-inventory-feedback-medium/protocol.md).
Follow the full [original protocol](../ygz-inventory-repair-feedback/protocol.md)
including the exact common prompt, command limits, rubric, order of
notes, time limit and interruption rule. The unit is a fresh agent
session. Keep the five example inputs visible to both arms. Give only
B access to live observations. Both arms compile the original and
check each final edit. Match the order of the ten completed runs.
Use gpt-6.3-astra at medium effort with no conversation history.

## Before launching

Check both saved audits. Match each new anonymous workspace to the
corresponding arm, wave, candidate, startup material, source fingerprint
and package set from both baselines. Use archived Base ed7862f, YGZ
b144931 and the same MongoDB digest. Keep labels, earlier runs and
hidden cases outside the workspaces. Use the validated pre-edit controls
of #220. Separate directories share a machine. The coordinator knows
the assignments and reviews the commands, notes and submitted code.

## Evaluation

1. Compare A and B within #222. Record initial and post-check diagnoses
   with mechanisms, changes in either direction, false alarms, repair
   attempts, corrections and preservation of the control. Grade fresh
   builds of all final versions on the same 15 hidden workloads each.
   Separate session verdicts from technical failures, fixes and regressions.
2. Match each result to #221 and #220. Report directions of change and
   totals by arm for tokens at submission and session end, with cached
   input counted once, and for uncached input plus output. Report mean
   time from each launch to submission. Exclude coordination and
   grading. Record incomplete attempts separately.
3. Compare B minus A across trials. Assess whether the observed outcome
   and resource differences at medium recur. Keep the max comparison
   historical. Report missing evidence, shared load, cache and location
   effects. With one more pair per variant, avoid causal claims and
   estimates of production success or monetary savings.

A wrong starting diagnosis is needed to estimate how often feedback
corrects it. If no such opportunity occurs, leave that rate undefined.
Retain all completed sessions regardless of verdict. No workflow rollout.
