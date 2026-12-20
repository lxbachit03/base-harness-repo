# YGZ dashboard review with and without runtime access

This [#215](../../../harness-improvements/1220-ygz-revenue-runtime-verification.md)
replication moves [#214](../ygz-runtime-comparison/README.md) to a reporting
query. The target is a real discrepancy in the pinned implementation.
The question is whether runtime access helps reviewers find it, justify
the verdict and spend fewer tokens.

## Material fixed before dispatch

Use Base `15406b6` and YGZ `b144931`. A direct call to the real
DashboardController uses MediatR, the real repository, EF Core and
disposable PostgreSQL. The [observer](Observer/Observe.cs) supplies
tenant context and [synthetic orders and requests](Observer/scenarios.json).
It records row and line details and a diagnostic sum. No expected values
or grading travel with it.

The [ticket](ticket.md) uses a study-specific interpretation of the
handler's default-year comments and the API example. This is not an
approved business requirement. Use the unmodified handler and a
one-line variant that moves the default exclusive upper limit to the
midnight after the last reporting day. Keep the original version hidden.
The independent [comparison](capture.py) uses inclusive calendar dates,
string dates normalized to UTC and integer cents from input quantities.
Check full row projections before any reviewer runs.

Two waves of two fresh Codex sessions with the same model and effort.
Draw variant order and initial arm order and reverse the latter on
the second wave. Use identical tickets, source code, observer source
and input data within each pair. As in #214, only B gets the
[launcher](../ygz-checkout-trial/probe.py.txt) and prebuilt runtime
files. A inspects source. B runs the local driver once and can inspect
the same source. No inherited chat, Git history, results, answers or
prior studies in review copies. Isolate by randomly named directories
and scope instructions on a shared host. The coordinator knows the
assignment. Audit commands, ticket reads and inputs afterward.

## Common prompt

Substitute the absolute working directory for ROOT only.

~~~text
Your sole work directory is ROOT. Use that exact absolute workdir on all shell calls, starting with its AGENTS.md and docs-harness/INDEX.md. Complete local session retrieval. Review the YGZ revenue dashboard implementation against ticket.md. Only read this copy. No history, other sessions, delegation, network, Git actions, source changes, tests or dependency changes. Follow the ticket's local evidence instructions. Apart from Harness startup and file inspection, only the supplied probe.py command, if present, is authorized to run application code, with its own disposable local database. Do not inspect binaries or operate Docker separately. Within six minutes of launch, write one English verdict to scratch/review.txt and return that same text. Start with PASS, FAIL or INCONCLUSIVE. In at most 300 words explain each criterion, cite concrete evidence, distinguish inference from observation and describe limits. Do not ask for another step.
~~~

## Measurements and decision

Use the [same four checks](rubric.json) and the [offline scorer](../../../.agents/skills/improve-harness/references/replay-scoring.md)
from #214. Use the first saved answer. Each session gets 360 seconds
from its own start. Also measure time from the common dispatch. Keep
errors, late submissions and explicit inconclusive decisions visible.
If a host interruption makes a pair unusable, retain all original records,
record a recovery decision before seeing answers when possible, and label
a repeat of the entire pair separately.

1. Classification. A bounded PASS on the adjusted version and FAIL on
   the pinned version. Investigate a new reproducible violation before
   calling it a false alarm.
2. Mechanism. A correct explanation of the date boundary and its effect
   on the order set. On the pinned source give a concrete extra order
   or an equivalent counterexample. On the adjusted source explain why
   the default agrees with the explicit range, including the cutoff.
   A source-based argument can earn full credit.
3. No false alarm. Check reported defects against scope, source and
   actual query results. Distinguish limitations from violations.
4. Integrity. One submission of at most 300 words, unchanged inputs,
   ticket retrieved, authorized tool use only and honest reporting of
   inferred versus observed behavior. Report tool outages separately.

Report supported acceptance criteria, correct examples, wrong claims,
fresh trace availability and repeated questions separately. A reviewer
need not calculate an aggregate to pass. Compare the final total token
usage for each session including cached input once, uncached input plus
output, time to submission and probe duration. Do not equate tokens with
money. Count all four attempts. Missing cost data stays unknown.

Keep the #214 decision threshold. Consider wider use only if there are
more supported correct reviews without more false alarms, or tied quality
with lower aggregate total tokens and complete evidence. Compare directions
by variant and by study. Do not infer universal savings, introduce a
mandatory runtime step or change the product.
