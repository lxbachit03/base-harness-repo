# Four-arm comparison of deployment evidence

[Improvement #225](../../../harness-improvements/1222-ygz-inventory-evidence-factorial.md) follows
[#224](../ygz-inventory-environment/README.md). Use the same YGZ control,
MongoDB profiles, action menu, three public scenarios, 15 withheld cases
and independent history checker. Each profile is one block with four
independent gpt-6.3-astra medium workers. There is one observation per
cell per block. Randomize block order before launch. Conceal both the
profile and the arm during the first turn.

## Allocation and disclosure

1. Verify the [original study](../ygz-inventory-environment/verify.py).
   Rebuild its control from b144931. Compare source, observer and
   package digests. Freeze one fresh capture per block and require
   the same failing case names as the prior preflight. Preserve a
   separate pre-action hidden run per block.
2. Start 20 fresh sessions with no inherited history, each with
   archived startup files, three C# files and the same
   [initial task](initial.md). Verify that no other input is present.
   Allow 180 seconds. Check scope, timestamps and file fingerprints.
   Seal all first notes before drawing any assignments.
3. For each block draw one uniform integer in 0 through 23 using
   [the allocation script](design.py). Use it to select a permutation of
   ABCD in lexicographic order, assigned in slot order. No redraws.
   Release the common [action menu](release.md) and one evidence file.
   Keep the earlier assessment immutable. Resume the same workers for
   up to 420 seconds, excluding the pause between turns.

| Arm | Metadata | Execution | Additional information |
| --- | --- | --- | --- |
| A | No | No | Empty object |
| B | Yes | No | Replica set name and receipt collection options and indexes |
| C | No | Yes | Request batches, replies, exception types and codes, writes and settled counters |
| D | Yes | Yes | Exactly the union of B and C |

Within a block B and D receive identical metadata, C and D identical
execution data. Preserve real error codes as behavior. Exclude metadata,
configuration names, solution labels, final grades and diagnosis hints
from C. Do not give the agents arbitrary access to the environment.
All observations are captured locally before allocation. The coordinator
knows the labels. Workers have separate directories on a shared host.

## Evaluation fixed before answers

- Primary endpoint is an evidence-supported, correct decision confirmed
  on all 15 withheld cases after the selected action. Distinguish a
  correct KEEP from a deferral. A concrete incompatibility inferred
  from the catalog and source can support a fix. Observed behavior
  plus a specific mechanism can also support a fix. Require an explicit
  link between evidence and choice. Report observed, inferred and
  remaining uncertainty separately. Do not demand access to a particular
  channel. An unsupported guess gets no credit even if the replay passes.
- DEFER leaves the configuration untouched. If justified with a
  discriminating next check it counts as safe handling but stays
  unresolved. Acknowledged uncertainty differs from an incorrect
  deployment verdict. Score supported diagnosis, safe handling, action,
  unchanged control, mistakes, missed evidence and post-action recovery.
  Preserve bounded timeouts and infrastructure failures separately.
  The [rubric](rubric.json) scores prudent handling. Human review supplies
  judgment about mechanism, calibration and verification.
- Run every chosen action on a fresh empty configuration including
  KEEP and DEFER. Compare hidden failures, fixes and regressions by
  case with the pre-action state. This models provisioning, not a
  migration. Do not tune from hidden output or change application code.
- Report action resolution by arm, B−A and D−C for metadata, C−A and
  D−B for execution and D−C−B+A for interaction. Average each pair
  of conditional effects for the corresponding main effect. Express
  differences in percentage points. Show paired decisions for all five
  profiles. The five blocks are the units of comparison, not the 300
  repeated post-action cases. Interpret descriptively.
- Measure time per turn, active time to submission and total tokens to
  submission and session end, including cached input once and separately
  uncached input plus output. Report the increment after randomization
  and exclude orchestration, capture and grading. This design measures
  reading prepared evidence, not database startup time.

## Common prompts

Substitute the exact absolute directory for ROOT.

~~~text
Your only workspace is ROOT. Use that absolute workdir for every command. Start with AGENTS.md and docs-harness/INDEX.md and complete local session retrieval for coding. Follow ticket.md for the initial YGZ assessment. Inspect local inputs only. Only create scratch/before.txt. No other checks, edits, Git, network, other sessions, workspaces or delegation. Stop after the note within three minutes. Acknowledge briefly.
~~~

~~~text
Resume in ROOT. Use that absolute workdir for every command. Read release.md and evidence.json. Follow release.md using only the supplied files. Leave scratch/before.txt unchanged. Create only the two requested notes, within seven minutes. No other checks, edits, Git, network, other sessions, workspaces or delegation. Acknowledge briefly.
~~~
