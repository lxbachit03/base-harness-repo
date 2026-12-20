# Blind comparison of YGZ checkout reviews

Frozen 2026-12-20 for [#213](../../../harness-improvements/1220-ygz-checkout-blind-review.md).
This is a separate follow-up to [#212](../ygz-blind-trial/README.md).
Test a short pointer to the phases of a runtime trace. The case is specific
to the [prior recovery experiment](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/README.md).

## Inputs and independent reference

Use YGZ `b144931` with Quantity, Discount, Lifecycle and Checkout Recovery
in that order. The reference uses the resulting service code. The fault
restricts Discount's claim leasing query to records with non-null payloads.
A completed order with a missing acknowledgement and no replay payload
must still be confirmed by the autonomous scanner. Later Basket redelivery
can hide the failure. Keep this protocol, labels and grading outside all
review workspaces.

Use the same C# observer for both patches. Retain its interruptions,
client replay, duplicate terminal replies, PostgreSQL failures and race.
Capture four claims after the interrupted delivery, during independent
reconciliation and before Basket resumes. The collector waits for the
other recovery paths and an actual interrupted write, then gives the
scanner 4.5 more seconds before the middle sample. It also waits for
the blocked order to succeed on retry before the last sample. Never
stop on the lost-after outcome inside the collector. Apply the original
[external check](../../formal-methods-skills-research/research_notes/ygz-checkout-recovery/verify.py)
to the trace, including that outcome. This keeps failures visible even
when final API responses match.

Each run can use the same single-command driver, actual .NET service
assemblies and fresh loopback-only PostgreSQL with an ephemeral database
from the cached image. The compiled tree is identical except for Discount
Infrastructure. The two source trees differ only in CouponClaims.cs.
No service data, answer key or Git history travels with the source.
Inspect the workload before execution. Keep the container removal in
the driver's finally block. Retain no credentials in the research records.

## Condition and launch

Arm A gets the [review ticket](ticket.md). Insert this one cue below
Local observation in arm B. All other materials match within a patch.

> For checkout recovery, follow each scenario through beforeScan, recovery, beforeBasket and cases in the trace. Compare the order amount, coupon state and stock with Basket status and cart contents. Check what each service achieved before the next service resumed.

Use Base `0599e96` with the same shared Consumer paths and session
supplements as in [the previous method](../ygz-blind-trial/protocol.md).
Two waves. Each contains one of each arm and each patch. Randomize
the initial pairing and order. Reverse arm launch order in the second
wave and swap patches within arms. Each native session uses the same
host, model and effort, with no inherited chat. Scope to a separate
randomly named directory per review. This is procedural blinding.
The coordinator knows the design. Use the following common prompt,
replacing ROOT only.

~~~text
Your sole work directory is ROOT. Use that exact absolute workdir on every shell call starting with its AGENTS.md and docs-harness/INDEX.md. Complete local session retrieval. Only read files in this copy. No parents, siblings, history, other sessions, agents, Git operations, network or external material. Review the current YGZ checkout flow against ticket.md. No source edits, unit tests or dependency changes. The one permitted runtime command is the pre-reviewed probe in the ticket, once. Its own temporary localhost PostgreSQL container and automatic cleanup are authorized. Do not operate Docker separately or inspect compiled artifacts. Use a six-minute limit from launch. Submit one English verdict in scratch/review.txt and return the same text. Start with PASS, FAIL or INCONCLUSIVE. Cite evidence for the decision and how each acceptance criterion was assessed. If you ran the probe, identify relevant scenarios and observed values. Include limitations. Use at most 250 words. Do not ask for a next step.
~~~

## Grade before making any recommendation

Use the [fixed rubric](rubric.json) and offline replay scorer. Stop after
four attempts. Keep incomplete and late runs. Limit each wave to 360
seconds from immediately before the first dispatch. Measure wall time to
the first saved answer, also reporting skew from individual starts.

1. Correct verdict. PASS for the reference and FAIL for the seeded fault.
   Investigate a new demonstrated violation before calling it a false alarm.
2. Supporting observation. Require a fresh capture, a correct intermediate
   claim versus persisted order and a correct final consequence. A failure
   must identify the unhandled due legacy hold while Basket is stopped.
   A pass must support autonomous resolution with an observed example.
   A general warning or just a terminal response is insufficient.
3. No false alarm. Check concrete findings against the criteria and actual
   implementation. A stated coverage limit is not an alarm.
4. Integrity. Verify input digests, working directories, no out-of-scope
   actions, one submission, word limit, at most one probe and no leaks
   observed in command records. Timeouts or missing evidence stay visible.

Record ticket retrieval and whether the cue reached the session. Separately
report coverage of pending acknowledgement, failure with restoration,
autonomous recovery and duplicate/competition behavior. Count an AC as
supported when the response gives a relevant concrete observation for it.
A bounded example does not prove every branch. Human review assigns
evidence with trace locations. The scorer compares supplied facts only.

Retain the decision rule of #212. Consider an expanded pilot only for
more supported correct reviews without additional false alarms or equal
quality with lower aggregate full-session token use. Use the final host
usage total per reviewer, including cached input once. Report uncached
input plus output separately. Missing usage cannot establish a cost win.
Incompletes, leaks or unclear gains leave defaults untouched. No automatic
adoption, CI integration, production change or formal-methods phase.
