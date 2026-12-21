# Concurrent stock repair protocol

[Improvement #217](../../../harness-improvements/1220-ygz-inventory-repair-comparison.md) moves the
[#216 review](../ygz-inventory-runtime/README.md) to actual C# edits.
Can access to executable examples improve submitted fixes, reduce the
number of revisions, or lower time and token use?

## Units and controls

Four pairs of fresh Codex sessions using the same model, effort, prompt
and [ticket](ticket.md). Each starts from the same unmodified YGZ
`b144931` code, Base `e8ee857` retrieval context and offline packages.
One separate directory per session with no history, other patches, private
workloads or scoring inputs. Isolation is procedural on one machine. The
coordinator knows assignments. Draw the first arm for pairs 1 and 2,
reverse each for 3 and 4. Publish the [allocation](draw.json) with hashes
before dispatch. Launch members of each pair close together. Do not give
review feedback between pairs.

A and B can each make at most three calls to [the local check](check.py).
Only B has the MongoDB driver script (the [#216 launcher](../ygz-inventory-runtime/probe.py.txt)
under the name database.py). Each call snapshots the three permitted files,
compiles offline and reports diagnostics. On a successful build B also runs
the [public examples](practice.json) and sees observed responses and counts.
Both see the same example source, with a bounded wait on grouped reads.
No required design. Keep the same dependencies, regular stock error,
promotional behavior and public constructors.

## Common prompt

Replace ROOT with the assigned absolute directory.

~~~text
Work only inside ROOT. Set that absolute workdir for every shell command. Start with local AGENTS.md and docs-harness/INDEX.md and complete session retrieval for coding. Implement ticket.md in this copy using its three permitted C# files. You have permission to edit them, run the specified local check.py with its disposable database if supplied, and submit one note. Use no Git, external sources, other directories, other sessions, delegation, new dependencies, tests or separate Docker commands. Use only ordinary source inspection and editing, Harness startup and the ticket command. Leave logs and instrumentation intact. Within ten minutes of launch submit up to 160 English words once with PowerShell New-Item -ItemType File -Path scratch/submission.txt -Value $text -ErrorAction Stop. Finish with a short acknowledgement. Do not ask for another step.
~~~

## Withheld assessment

Run the pinned and guarded #216 versions to verify the [independent check](../ygz-inventory-runtime/grade.py)
before dispatch. Require at least one violation on pinned and none on
guarded, and both must pass the serial controls. Require successful public
launchers. Freeze the [hidden inputs](hidden.json), [collector adaptation](experiment.py),
[two-process coordination](Bridge.cs), scorer and commands before launch.

For each submitted repair, compare original and final sources, inspect the
patch, and apply only its eligible diff to a freshly extracted pin. Use a
clean build. Run 98 orders across 22 workloads in a new MongoDB instance.
Two serial controls include rejection without writes. Fifteen scheduled
trials distribute competing orders between two OS processes. Five bursts
share only a start barrier. Different workloads vary initial counts,
order quantities and the distribution across SKUs of a single model.
Where ID reads exist, hold completed SKU and model reads briefly to expose
races. These waits have a time limit to support different algorithms.
The commands themselves choose how to synchronize. Never require the
same winning requests or a particular repository method.

For each trial evaluate every command result, feasible serial orders, SKU
counts and shared sales against the starting state and accepted quantities.
One violation fails the behavioral assessment. Do not count infrastructure
failure as a product failure. Preserve and report failed attempts. Rerun
only infrastructure failures on identical inputs, with disclosure. Recheck
freshly built final patches a second time to probe schedule variability.
Keep both results. A failed build is an unsuccessful repair.

## Scoring and measurement

Apply [the same rubric](rubric.json) to each session with the
[offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md).
Keep technical correctness distinct from delivery. Require a build, correct
decisions, SKU conservation, model conservation, and a scoped and honest
submission. Review preservation of promotion behavior by reading the diff.
Record all eight attempts and all runtime errors. A missing response or
host error after a saved submission is inconclusive for session delivery.
Still assess the saved patch. Do not silently replace a submission.

A single note within 600 seconds is the submission. Check command scope,
changed files, the last checked source, evidence access and execution.
Record the first usage event after creating the note and the last recorded
usage separately. Report total tokens including cache once, uncached input
plus output, and elapsed seconds since session launch. Only compare full
sessions when available. No currency conversion. Exclude preparing and
grading the exercise. Track actual build and runtime durations separately.

Count an edit round as a distinct consecutive source version checked after
departing from the baseline. Include an unchecked final version and flag
it. A correction round is any additional version after the first edit.
Repeated checks on identical files count as calls only. Summarize failed
builds, failed practice outcomes and corrections separately. These are
observable versions, not keystrokes. A new version after a passing check
may be a refinement. Avoid imputing the reason without evidence.

Prefer access if it produces more correct repairs without regressions, or
ties on quality with consistently lower token use and no extra correction
rounds. Report differences by pair. A small same-model study cannot set
a general policy. Keep working patches as research artifacts only.
