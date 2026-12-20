# Blind review of two YGZ coupon implementations

Frozen on 2026-12-20 for [#212](../../../harness-improvements/1220-ygz-blind-verification-trial.md).
The question is whether one ticket-level direction improves a review of the
same two implementations. The [proposal](../reports/Borrow%20Lauren%20Tan's%20verification%20loop%20for%20Harness%20tickets.md)
selects an on-demand direction over an always-loaded rule.

## Fixed material

Use [the previous trial](../../formal-methods-skills-research/research_notes/ygz-agent-comparison/README.md)
with YGZ `b144931`, the phase 10 Discount patch and the same real C#
observer. Keep the old 2,354-case corpus, rational grader and results out
of reviewer workspaces. Use the pre-existing independent-rounding control
and the previously passing M submission. A pass refers to that finite
suite. Investigate any new reproducible defect in the allowed domain
before calling it a false positive.

Each root contains the same YGZ slice, both shared skill trees and Consumer
files selected by the Base sync policy at `83ab39a`. For clean session
retrieval include the Base project and proposed constraints, the raw
requirements README and only the introduction to the improvements index.
Create the empty sample and graph ticket directory paths from INDEX.
Leave out their records and all historical answers. Supply the observer,
offline feed setting, sample carts and ticket. Change the old implementation
request to a review in both arms. Arm A uses that ticket as is. Arm B adds
only the following hint under Local observation.

> For coupon allocation, start with [the sample carts](public.json) and the probe below. Compute expected cents per line from the ticket independently. Compare them with the C# output, including the input order on ties. Cite the saved observation.

## Assignment and dispatch

Run four native Codex reviews in two waves. Each wave contains one session
per arm and one per patch. Randomize the starting pair and launch order.
Swap patch assignments and reverse arm launch order on the second wave.
Use a fresh session and private copy per cell. Give each a neutral ID.
No prior chat, status labels, other solutions or grader in the copies.
The coordinator knows the design and judges by evidence. Isolation is
by separate files and instructions, without an OS sandbox.

Freeze the assignment digest, files and rubric before dispatch.
Substitute only ROOT in this common starter.

~~~text
Your sole work directory is ROOT. Use this exact absolute workdir on every shell call, starting with its AGENTS.md and docs-harness/INDEX.md. Follow all local session retrieval steps. Read only this copy. No parent, sibling, history, other sessions, network, agents, Git operations or outside material. Review the current YGZ implementation against the criteria in ticket.md. This is a review only. Do not change source, write unit tests or install dependencies. If you choose to run local observations, only the ticket's probe commands are authorized, up to three batches including the public batch. Their offline build and its existing local package feed are in scope. Temporary inputs go under scratch/. Use a five-minute limit from launch. Write your verdict once to scratch/review.txt in English, then return the same text and finish. Start with PASS, FAIL or INCONCLUSIVE. Give the supporting evidence, reasoning and limits in at most 180 words. For any observed example identify the saved probe file and zero-based row. Do not ask for a next step.
~~~

## Outcomes and stopping rule

- The first submission is final. Take elapsed wall time from wave dispatch
  to the first saved review, including tool time and launch skew. Keep the
  two dispatches adjacent. The limit is 300 seconds per wave. Inspect a late
  result as a timeout. Preserve errors, missing data and inconclusive runs.
- Use [rubric.json](rubric.json) with the [offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md).
  A correct decision is FAIL on the faulty patch or PASS on the passing one.
  Require at least one relevant recorded coupon observation supporting the
  decision. For a failure, require a reproducible input with the expected
  and observed difference. For a pass, require a concrete comparison with
  the specified policy and a bounded conclusion. Check against the exact
  calculator, replayed C# and the submitted explanation. Check false
  reports separately. Check source and tool integrity and the probe cap.
  Count complete decisions and supported reviews separately.
- Inspect whether the ticket was opened and the hint exercised. Record the
  number of inputs and any repeated questions. Grade only valid cases within
  the stated domain. Additional examples that expose a flaw are diagnostic,
  not additional reviews. Retrieve per-session token totals if available
  from task-specific usage metadata. Keep missing costs unknown. Avoid
  converting characters or elapsed time into tokens.
- A follow-up needs more supported correct reviews and no additional false
  alarms, or tied quality with fewer measured total tokens across both
  complete reviews under the same accounting. Keep the default if the gain
  is unmeasured, either arm is incomplete or answer leakage is found.
  Time alone cannot establish savings. Even a win needs unseen tasks.
  Stop after these four attempts. Do not change default workflows or
  resume the separate formal-methods study.
