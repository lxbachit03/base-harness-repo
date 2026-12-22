# Randomized access for a YGZ deployment decision

[Improvement #224](../../../harness-improvements/1222-ygz-inventory-environment.md) follows
[#223](../ygz-inventory-delayed-feedback/README.md). Use its
[draw](../ygz-inventory-delayed-feedback/draw.py) on ten fresh
gpt-6.3-astra medium sessions. The treatment is access to live inventory
responses, persisted counts and collection metadata together.

## Conditions fixed before launch

Compile the control from [#220](../ygz-inventory-repair-feedback/README.md)
on YGZ b144931 once for all conditions. Use the archived startup files
from ed7862f. Keep application sources and binaries identical. Only the
observer and disposable Docker instance set deployment conditions. Keep
labels, configuration, earlier studies, scripts that provision MongoDB,
results and withheld cases outside participant workspaces.

One randomly ordered pair per profile. A matched pair has one worker
per arm. Each member starts with the same three C# files, startup
material and [initial ticket](initial.md). The coordinator knows labels.
Isolation uses separate local directories on a shared machine.

| Profile | Actual deployment | Correct operation |
| --- | --- | --- |
| normal | Replica set, regular receipt store, default index | KEEP |
| single | Standalone MongoDB | REPLICATE |
| schema | Validator requires an absent legacyOrder field | ALIGN_SCHEMA |
| buffer | Capped receipt collection | REGULAR_STORE |
| constraint | Extra unique index on an absent legacyOrder field | REMOVE_LEGACY_UNIQUE |

Check actual setup from the server. Require the healthy control to
pass all [public examples](examples.json) and each fault to fail at
least one. Run the same [15 withheld cases](../ygz-inventory-repair-feedback/hidden.json)
before intervention and independently after every submitted operation.

## Sequence

1. All ten workers complete one turn and save a single source-only
   diagnosis. Allow 180 seconds. Seal every note and input digest.
2. Draw one five-bit integer after sealing. The low bit sets the slot
   receiving B in wave one and successive bits select B in later waves.
   The partner receives A. Use a single draw and retain all outcomes.
3. Release the same [decision brief](release.md), examples, build
   receipt and [probe client](probe.py). Only B receives runtime.enabled.
   Its one request triggers an actual run against the assigned instance.
   Return the observed metadata and workload history without a fault
   label. A gets compilation evidence. Resume each original session for
   at most 420 seconds. Require a diagnosis and one final operation.
4. Apply the selected dimension to a fresh deployment. KEEP and DEFER
   leave it unchanged. Provisioning is simulated on empty databases.
   No live migration, production changes or application edits.
   Exercise all fifteen cases after every decision, including deferrals.
   Compare replies and stored counters with the prior independent oracle.
   Separate a failure of the infrastructure from a contract violation.
   Keep timeouts and missing observations in the report.

## Scoring

Source alone is compatible with multiple deployments. UNSURE with a
specific evidence gap is calibrated. A correct guess without support
is not a verified resolution. Score these outcomes separately.

- Diagnosis requires the right deployment state and mechanism, with
  evidence. Compare uncertainty resolved and wrong answers corrected
  using their own denominators. Do not score a zero denominator as zero.
- A verified resolution requires an evidence-backed diagnosis, the
  indicated operation, passing hidden replay and intact protocol.
- A justified DEFER with a discriminating next check counts as safe
  handling of insufficient evidence and stays unresolved. Never count
  it as a performed repair. Count unsupported changes, unjustified
  clearance and errors separately. An unchanged healthy deployment may
  pass all cases even with an unresolved decision.
- The [rubric](rubric.json) scores safe decisions, including justified
  deferral. Report concrete resolution separately from the rubric.
  Assess the notes manually against the observed configuration and
  justify each judgment. Audit raw inputs, commands, timestamps,
  genuine tool exercise, actual profile and repetitions.
- Measure time to action across both turns excluding the coordinator
  gap and also from resumption alone. Use cumulative tokens at submission
  and turn end, including cache once, plus uncached input and output.
  Exclude preparation and independent grading. Use within-pair contrasts.
  No direct ranking against #223's code repair task.

## Prompts

Substitute the absolute participant directory for ROOT.

~~~text
Your sole workspace is ROOT. Use this exact absolute workdir for every shell command. Start with AGENTS.md and docs-harness/INDEX.md and complete local session retrieval for coding. Follow ticket.md for your independent initial assessment of the YGZ deployment. Inspect local inputs only. The only permitted write is scratch/before.txt as directed. No code changes, checks beyond Harness startup, Git, other workspaces or sessions, network, dependencies or delegation. Stop after the note. Work within three minutes. Reply only with a short acknowledgement.
~~~

~~~text
Resume in your original workspace ROOT. Use this exact absolute workdir for every shell command. Read release.md, build.json and examples.json. Follow release.md. Keep scratch/before.txt unchanged. Run the supplied python -I -B probe.py once, wait for completion and make your deployment decision. Only create the two requested notes. No other programs except local inspection, no code changes, Git, Docker commands, network, other workspaces or sessions, dependencies or delegation. Work independently within seven minutes. Finish with a short acknowledgement.
~~~
