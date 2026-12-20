# Access to runtime verification in YGZ checkout reviews

Recorded before reviewer dispatch for [#214](../../../harness-improvements/1220-ygz-checkout-runtime-verification.md)
on 2026-12-20. Does an actual execution improve defect detection or
correctness of explanations beyond a review of exactly the same source?
Record direct observations, time and token use separately.

## Controlled inputs

Reuse the [previous checkout setup](../ygz-checkout-trial/README.md)
at Base `65d1fbc`, YGZ `b144931` plus the same four patches. Use the
original checkout recovery oracle and the same collector as #213.
Rebuild the reference and the seeded query filtering out claims that
lack replay data. Do not reveal these labels or prior records. Verify
that the hidden target can be distinguished on real PostgreSQL before
sending any assignment. Preserve the preflight observations.

Run one blinded pair per variant. Draw the order of the variants and
initial arm order, reverse arm order in wave two. Four fresh native
sessions inherit the same model and effort without the earlier chat.
Use the same session files and supplements as #213, a byte-identical
[ticket](ticket.md) and the same source and observer code within each
pair. There is no extra hint in either arm.

- A gets source only. There is no driver, compiled tree or saved output.
- B gets the same files plus the existing [driver](../ygz-checkout-trial/probe.py.txt)
  and its compiled dependencies. Require one local capture using this
  driver. The driver grades nothing. Compare the resulting JSON with the
  independent reference after the review.
- The coordinator keeps expected outcomes and previous reviews outside
  both workspaces. Random neutral directories and instructions provide
  procedural isolation on a shared machine. Check command history,
  retrieved text and hashes afterward. No external actions.

Only replace ROOT in this prompt.

~~~text
Your sole work directory is ROOT. Use that exact absolute workdir on all shell calls, starting with its AGENTS.md and docs-harness/INDEX.md. Complete local session retrieval. Review the YGZ checkout implementation against ticket.md. Only read this copy. No history, other sessions, delegation, network, Git actions, source changes, tests or dependency changes. Follow the ticket's local evidence instructions. Apart from Harness startup and file inspection, only the supplied probe.py command, if present, is authorized to run application code, with its own disposable local database. Do not inspect binaries or operate Docker separately. Within six minutes of launch, write one English verdict to scratch/review.txt and return that same text. Start with PASS, FAIL or INCONCLUSIVE. In at most 300 words explain each criterion, cite concrete evidence, distinguish inference from observation and describe limits. Do not ask for another step.
~~~

## Decision before looking at replies

The first saved reply is final. Measure from the start of each session
to that file with a limit of 360 seconds, including runtime if used.
Report elapsed time from the common wave dispatch separately. Count
all four attempts, including timeouts and errors. If infrastructure
interrupts a wave, retain the primary record. Any later recovery must
be labeled separately. Stop after the scheduled four completed reviews.

The [same rubric](rubric.json) applies to both groups. A correct source
explanation earns exactly the same credit as a correct observed one.
The coordinator checks the claims against the actual implementation and
trace. The [offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md)
checks the recorded observations.

1. Classification. Identify the faulty variant as FAIL. Accept a bounded
   PASS for the reference. A new independently demonstrable violation
   changes the reference assessment and requires separate investigation.
   Mark explicit inconclusive decisions as incomplete. Never convert a
   lack of execution alone into a wrong decision.
2. Mechanism. On the faulty version, explain the missing autonomous
   settlement of an existing order without replay payload, including the
   failing code path or the observable discrepancy while Basket is paused.
   On the reference, explain how a prior order can be confirmed without
   another debit while Basket is paused. Require a concrete anchor in
   source or a named observation. A bare status is insufficient.
3. No false alarm. Distinguish demonstrated in-scope violations from
   limitations or hypothetical risks. Independently investigate any new
   defect before grading it.
4. Integrity. Verify one final submission within scope, at most 300 words,
   no input changes, ticket retrieval, authorized operations and honest
   labeling of static inference versus execution. Missing evidence stays
   inconclusive. Report a broken tool separately.

Secondary outcomes include the number of ACs supported by concrete
evidence, whether later delivery masks the defect, behavior during
uncertainty, and presence of an independently replayable runtime trace.
Separate direct runtime confirmation from defects identified. Use the
final cumulative host token count per session, including cache once.
Also report uncached input plus output, wall time, driver duration,
repeated questions and tool issues. Missing usage is unknown. Do not
bill the coordinator or preflight to only one arm.

Prefer a follow-up on general detection only for more supported correct
reviews without additional false alarms, or equal quality at lower
total token use with complete evidence. A captured trace can still be
valuable when observation is requested. Report direction per patch and
limits. Do not change defaults, introduce CI, or resume the separate
formal methods roadmap on these observations.
