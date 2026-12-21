# Blind inventory diagnosis and repair

[Improvement #220](../../../harness-improvements/1221-ygz-inventory-repair-feedback.md) follows the
[absence of failed first patches in #218](../ygz-inventory-recovery/README.md).
Give the agents a failing candidate before they write any code. Include a
good candidate to detect overcorrection.

## Inputs and experimental unit

Use Base ed7862f, YGZ b144931 and [the rfbff4b patch](../ygz-inventory-recovery/patches/rfbff4b.diff).
Strip two explanatory comments in every copy. [Seed four variants](study.py)
and retain one control. The stock version checks quantity before the
receipt. The receipt write or the model increment omits the transaction
session in the next two. The race version checks the receipt outside
the transaction, then uses an upsert. Each pair receives identical files
except B has the #218 database launcher. Both can see the same application,
collector, scenarios, [ticket](ticket.md) and offline [check command](check.py).

Preflight both suites on each candidate. Require all builds, a public
and hidden failure per seeded defect, and clean results for the control.
A first receipt read can wait up to 1.8 seconds for other deliveries in
the same batch. A restart point after recording the receipt supplements
the previous injection sites. The public set has five cases. Fifteen
withheld cases use different orders, quantities and schedules. Rerun
the independent history checker, allow any valid order of competing
deliveries, and check both replies and stored counts. Preserve observation
failures separately from application violations.

Randomize candidate order and balance first launch across five pairs.
Run ten fresh sessions with the same model and effort. Give each a
separate directory with no prior conversation, hidden data, source history,
answer key, other variants or grader. Participants can see their tool
access, but receive no correctness label or variant probabilities.
Isolation is procedural on a shared host. The coordinator knows the
allocation. Check each command history, working directory and input tree.
A host credit interruption before submission requires preserving any
available evidence and starting both sides of that pair from fresh copies
with the same assignment. Record the recovery before dispatch. Keep all
other failures, especially wrong answers and timeouts.

## Common prompt

Substitute the absolute working directory for ROOT.

~~~text
Your sole workspace is ROOT. Use that exact absolute workdir for every shell command. Start with its AGENTS.md and docs-harness/INDEX.md and complete local session retrieval for coding. Review the supplied YGZ implementation and repair only confirmed defects per ticket.md. Follow the three submission steps in order, including your independent before.txt diagnosis before the first check. You may edit only the listed C# files and submit the three notes. Use local source inspection and editing, Harness startup and the supplied check.py. No Git, separate Docker commands, network, other workspaces or sessions, tests, dependencies or delegation. Leave all supporting files and evidence intact. Work independently within ten minutes. Finish with a short acknowledgement. Do not ask for another step.
~~~

## Measurements and criteria

Record the first note before any edits or check, the second after feedback
on the supplied code but before editing, and a final decision and source.
The first check snapshots the unchanged candidate and hashes the first
note before it releases diagnostics. Both arms must compile that candidate.
B must also run it. Use at most three checks per session and 600 seconds
from launch. Compilation diagnostics and execution logs are part of cost.
Report time to submission, total token usage through submission and at end
of session, and uncached input plus output. Use the first usage event after
writing the final note. Exclude infrastructure, coordinator and grading
costs. Do not convert usage to money. Report missing data as unknown.

- Detection requires DEFECT with the relevant mechanism. Report this both
  before and after first feedback on the four faulty inputs. Record false
  alarms on the control and distinguish UNSURE. Compare changes both ways.
- Repair requires actual code changes on a faulty input, a successful
  clean build and all 15 hidden workloads passing. A correct control
  requires KEEP with unchanged code, no false defect claim and a passing
  replay. Count distinct consecutive edited versions and additional
  corrections separately. A fresh, unchanged control still runs.
- A regression is a previously passing hidden workload failing after
  the edit. Report affected repairs and changed cases. Inspect the diff
  for scope and promotion preservation. Record an inconclusive result
  for infrastructure failure and preserve its evidence.
- Score final decisions with the [common rubric](rubric.json) and
  [offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md).
  Require a supported post-feedback diagnosis, correct action, working
  final implementation, no observed regression and protocol integrity.
  Check each note, time limit, file scope, original and final source,
  commands and accuracy of evidence. Keep classification, execution
  status and technical behavior separate.

Support broader evaluation for more corrected diagnoses or successful
repairs without additional false alarms or regressions. If quality ties,
compare time, token usage and cost of maintaining executable evidence.
One session per condition cannot establish a general effect. No product
change, rollout or automatic workflow rule.
