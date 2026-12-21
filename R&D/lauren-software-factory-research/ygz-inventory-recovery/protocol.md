# Interrupted YGZ inventory deductions and duplicate deliveries

[Improvement #218](../../../harness-improvements/1221-ygz-inventory-recovery-comparison.md) extends
[#217](../ygz-inventory-repair/README.md). The question is whether
runtime feedback helps an agent recover a sale after a process exit and
return the original result on redelivery. Score executable changes.
Compare the first checked version to the submission. A passing build
alone does not establish correct behavior.

## Allocation

Use the first A patch in the #217 draw after recovery,
[pa6aa99](../ygz-inventory-repair/patches/pa6aa99.diff) on YGZ
`b144931`. Use Base `7941966` for session retrieval. The sole setup
adaptation is a shared injected MongoDB client carrying a command
observer. All participants see the same [contract](ticket.md), source,
[public examples](practice.json) and [instrumentation](Worker.cs).
No labels, prior studies, answer, private inputs, prior conversation or
Git history in any copy. The coordinator knows assignments.

Use four pairs of independent Codex sessions with the same model and
effort. Draw first arm for pairs 1 and 2 and invert it on pairs 3 and 4.
Both can compile offline. Only B receives [database.py](database.py),
which launches a temporary local MongoDB replica set. Each participant
has a separate workspace on a shared host. Scope by instruction and
check working directories, commands, input hashes and snapshots. Require
submission within 720 seconds and at most 180 words. Retain timeouts,
platform errors and incomplete attempts. After infrastructure outage
keep the interrupted pair separately and record any full-pair recovery
before dispatch. Never replace incorrect or inconvenient results.

## Common prompt

Replace ROOT with the assigned absolute directory only.

~~~text
Work only inside ROOT. Use that absolute workdir for all shell commands. Read local AGENTS.md and docs-harness/INDEX.md and finish session retrieval for coding. Implement ticket.md in this copy. You may edit its three specified C# files, use its check.py command and submit one note. No Git operations, browsing, other paths or sessions, delegation, separate Docker commands, dependency changes or tests. Use local source inspection and editing, Harness startup and the supplied check. Keep all observation code and evidence intact. Save your first complete candidate by running the check before iterating. In twelve minutes from launch or less submit up to 180 English words once with PowerShell New-Item -ItemType File -Path scratch/submission.txt -Value $text -ErrorAction Stop. Finish with a short acknowledgement. Do not ask for another step.
~~~

## Feedback and independent assessment

The [same command](check.py) snapshots the three authorized source
files before any diagnostics or execution. Require one to three checks,
including the submitted version. Only B observes actual public executions
after successful compilation. No external feedback. Compare the first
saved candidate (even if it does not compile) to the final source. Each
changed version after the first is a correction. Rechecking identical
files is another call only. Record compiler corrections separately
from behavior changes and distinguish reported intent from measured
improvement. Participants can anticipate their access.

Freeze the [hidden workloads](hidden.json), [oracle](grade.py), launch
configuration, [rubric](rubric.json) and controls before dispatch. Use
the [original repair](lab.py) as negative control and a [transactional
receipt implementation](reference.py) as positive control. Require
both public command paths to work. Require at least one negative-control
violation, every scheduled interruption, and a fully passing positive
control. Inspect each eligible patch. Apply only authorized edits to
a clean base, compare normalized file hashes, build without shared
outputs, and execute both stages on fresh independent databases. An
identical first and final source may share a build, never a database.
Record infrastructure failures and rerun affected checks without
changing candidate code. A compiler error is a failed version.

The [observer](Observe.cs) launches a separate C# process per delivery,
including concurrent ones. Stop it immediately after a successful
MongoDB write to the SKU, model or first mutated collection as specified,
or discard a successful reply. Record the exit point and a new database
read. Start new processes for retries. For a stop before acknowledgement,
redeliver the same order before unrelated traffic. After a lost reply,
another sale can happen first. Judge final consistency after retries.
Report partial states at the exit separately, including temporary
inconsistency. Never count an untriggered crash as passed. An unreachable
target due to instrumentation is a coverage gap requiring investigation.

## Criteria and reporting

Use [offline scoring](../../../.agents/skills/improve-harness/references/replay-scoring.md)
for final submissions. Require compilation, passing serial duplicate and
lost-reply cases, all interrupted-write recovery cases and concurrent
duplicate or distinct order cases. Include stable results and unchanged
counts on shortage. Check all outcomes against possible serial orders of
logical sales. Check protocol integrity, truthful evidence and preservation
of the promotion path by manual source review. Separate host delivery
from actual patch behavior. Grade only supplied scope. A single failed
case prevents a passing repair.

Report accepted first and final patches, changes from failed to passing,
correction rounds, executed checks, token usage including cache once and
uncached input plus output, elapsed and check times. Use the first usage
event after note creation and report full sessions separately. Missing
measurements remain unknown. Exclude setup, coordinator and grading.
Prefer wider evaluation if B produces more valid repairs or recoveries
without regressions. If correctness ties, inspect costs across matched
pairs. Do not infer universal savings, deployment readiness or a general
workflow rule from one task.
