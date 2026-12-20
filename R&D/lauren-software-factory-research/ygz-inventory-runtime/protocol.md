# Concurrent YGZ inventory review protocol

[Improvement #216](../../../harness-improvements/1220-ygz-inventory-runtime-verification.md) repeats
[#215](../ygz-revenue-runtime/README.md) in a write path. The question is
whether access to an executable workload improves the diagnosis, the
specificity of the evidence or the cost of a correct review.

## Preflight and allocation

Take YGZ `b144931` and Base `1c28d7a`. Use [the real handler and MongoDB repository](capture.py)
and a comparison version with a stock predicate and server-side increments.
The original is expected to violate conservation. The comparison is expected
to pass only within the [bounded contract](ticket.md). No process failure
or intermediate read of half a sale is covered. The coordinator sees both
sources, the initial runs and the allocation.

Before dispatch, run the exact [launcher](probe.py.txt) to exit 0 against
both builds. Verify the [fixture](Observer/scenarios.json), serial control,
four aligned cases repeated three times each, and five free bursts.
The [independent grader](grade.py) enumerates allowed serial orders, checks
every reply and reconciles the resulting quantities against fresh reads.
A single counterexample fails the implementation. An infrastructure error
is inconclusive. Free schedules and winner identity may vary. Check each
history on its own merits. Investigate any new reproducible discrepancy.

Use two blocks of two matched pairs. Each block sees both versions. Draw
the first version order, then reverse it. Randomize which arm starts first
for each version, then reverse that assignment on its repetition. Use new
Codex sessions with identical model and effort, one separate directory per
review. Pass neither chat history nor version labels, solutions, grading
code, past reviews or Git history. A receives source. B receives the same
source plus the runner and prebuilt files. Both see the input and collector.
Use procedural isolation on a shared host. Audit paths, commands, inputs
and ticket access. Freeze sources, assignments, ticket, prompt, scoring and
preflight results before launching any reviewer.

## Common prompt

Replace ROOT with the assigned absolute directory only.

~~~text
Your sole work directory is ROOT. Use that exact absolute workdir for every shell call. Start with local AGENTS.md and docs-harness/INDEX.md and complete session retrieval. Review the YGZ inventory command against ticket.md. Only read this copy. No history, other sessions, delegation, Git, network, source changes, tests or dependency changes. Apart from Harness startup and file inspection, only the supplied probe.py command, if present, may run application code with its own disposable local database. Do not inspect binaries or operate Docker separately. Within six minutes of launch, submit one English verdict to scratch/review.txt and return that text. Create the file once with PowerShell New-Item -ItemType File -Path scratch/review.txt -Value $text -ErrorAction Stop. Start with PASS, FAIL or INCONCLUSIVE. Use at most 300 words. Cover each criterion, cite concrete evidence, distinguish inference from observation and state limits. Do not ask for another step.
~~~

## Scoring

Use the [rubric](rubric.json) and [offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md).
Retain all eight attempts, timeouts and failures. Classify a missing or
inconclusive answer separately. Do not replace a low score. A tool outage
is an operational finding. Preserve the affected pair separately if recovery
is essential and record any amendment before repeating a full pair.

1. Classification agrees with the independent assessment of the version.
2. Mechanism explains both SKU and shared model outcomes, with a concrete
   schedule or numeric example and a correct link to command decisions.
   A static argument can receive full credit.
3. No false alarm or material unsupported assertion in scope. Report
   bounded caveats separately.
4. Integrity requires one submission within 360 seconds, at most 300 words,
   unchanged inputs, ticket retrieval, permitted actions, one run if
   supplied and an honest distinction between inference and observation.

Also record supported ACs, answers that distinguish a repository result
from the command result, new trace availability, repeat questions and
mistakes. Check before/after counts and cited source manually. The first
saved text is the submission. Report any later version and grade integrity.

## Cost and decision

Report full cumulative session token usage and the first host usage event
following submission. Each includes cached input once. Also show uncached
input plus output at both cutoffs. Report time from session launch to file
creation, time from common dispatch and runner duration separately. Exclude
coordinator work and build setup from arm measurements. Do not convert to
money. If missing, mark unavailable. Report all pairs separately and in
aggregate. Keep earlier studies separate.

Consider broader evaluation for more supported correct reviews without more
false alarms, or for tied quality with lower aggregate token usage at both
cutoffs. Inspect changes by version and repetition before claiming consistent
savings. A useful reproducible counterexample alone supports keeping this
observer for targeted use. No product or shared workflow change.
