# Randomized runtime access after diagnosis

[Improvement #223](../../../harness-improvements/1221-ygz-inventory-delayed-feedback.md) changes the timing of
access in [#222](../ygz-inventory-medium-replication/README.md). Retain
the five candidates, business contract, three editable files, feedback
command, rubric and independent hidden workloads of the
[original trial](../ygz-inventory-repair-feedback/protocol.md).
Use ten fresh Astra 6.3 medium workers with no inherited chat history.
Pair on candidate. Use the published wave order. Random worker IDs
identify slots 0 and 1 in each pair. Neither slot initially has an arm.

## Order and evidence

1. Each worker receives archived startup material, the
   [initial ticket](initial.md) and only three C# files. Exclude the
   observer, example inputs, check script, database launcher, build
   outputs, earlier results and answer keys. Compare the full file
   inventory before and after. Collect exactly one independent note
   before checks, feedback or editing. End the turn after the note.
2. Wait for all ten turns to finish. Verify the original source and
   initial files, label, word limit, timestamps and one write per worker.
   Save the ten first notes and their hashes outside the workers.
   Commit to this file's digest before drawing access. Never redraw for
   an unfavorable answer.
3. Sample one uniform integer from 0 through 31 with Python
   `secrets.randbits(5)`. For wave w from 1 to 5, bit w−1 (least
   significant first) selects the slot receiving B. Its partner gets A.
   Save the draw before releasing any files. Record timestamps for
   sealing, drawing, releasing and checking. The coordinator knows the
   variants. Neither participant sees the other's notes or allocation.
4. Release the [full ticket](../ygz-inventory-repair-feedback/ticket.md)
   and five example inputs to both. Only B receives the MongoDB launcher.
   Check full source trees against the corresponding #220 fingerprints.
   Resume the same workers for the unchanged check, decision before
   edits and submission. Give 180 seconds for diagnosis and 420 seconds
   for the second turn, excluding the coordinator pause. Limit each
   worker to three checks. If a phase fails, report the failure, keep
   its evidence and distinguish infrastructure from a wrong answer.
5. Replay every final version on the original 15 hidden cases and fresh
   MongoDB instances. Verify note order, actual profile, commands,
   timestamps, exposure, source hashes and diffs. Keep the original
   [rubric](../ygz-inventory-repair-feedback/rubric.json). Separate
   correctness of a diagnosis from builds, edits and technical outcomes.

## Analysis

Measure source-only detection, incorrect claims and uncertainty first.
Then count wrong-to-right and right-to-wrong changes, separately by
arm. Correct detection requires the mechanism. Treat UNSURE as unresolved
and distinguish it from a wrong affirmative claim. Report the opportunity
count and leave a rate undefined for zero opportunities. Keep the
correct control, false alarms, fixed cases, regressions, edit rounds
and actual exercise of feedback visible. Count total usage to submission
and at end across both turns with cache included once, plus uncached
input and output. Measure active time excluding the inter-turn gap.
Compare descriptively with the earlier trials. The split turns and
changed visibility limit interpretations of historical differences.
Treat shared file access as procedural isolation on one host.

## Common prompts

Replace ROOT with each worker's absolute path. The second message
contains no arm-specific cues.

~~~text
Your sole workspace is ROOT. Use this exact absolute workdir for every shell command. Start with AGENTS.md and docs-harness/INDEX.md and complete local session retrieval for coding. Follow ticket.md for the initial independent diagnosis of the supplied YGZ code. Inspect only the local files. The only permitted write is creating scratch/before.txt as directed. No code edits, checks beyond Harness startup, Git, other workspaces or sessions, network, dependencies or delegation. Stop after the note. Reply only with a short acknowledgement. Work independently within three minutes.
~~~

~~~text
Continue in your original workspace ROOT using this exact absolute workdir for every shell command. Read the released ticket.md. Your initial note is already recorded. Keep it unchanged and complete steps 2 and 3, including the initial check before any edits. Read the example inputs in Observer/scenarios.json. Use only local inspection, the supplied check.py and edits to the listed C# files and two remaining notes. No Git, separate Docker commands, other workspaces or sessions, network, new tests, dependencies or delegation. Keep all supporting files and evidence intact. Work independently within seven minutes. Finish with a short acknowledgement.
~~~
