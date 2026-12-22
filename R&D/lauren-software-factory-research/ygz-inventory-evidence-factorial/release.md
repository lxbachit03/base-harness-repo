# Release decision for the same YGZ deployment

The initial contract in ticket.md still applies. Keep the application
unchanged. You are responsible for one deployment decision. No real data
is involved. An operator will apply the chosen action to a disposable
deployment and independently exercise the resulting configuration.

Read evidence.json alongside the contract and the three C# files. The
file contains every additional observation made available to you. An
empty object means there are no deployment observations to inspect.
Missing evidence is unknown. Do not request or execute extra probes.

Decide what the available evidence justifies. Distinguish direct
observation from inference. A specific configuration conflict can
justify a corrective action before a replay. If sufficient evidence
is missing, request the smallest discriminating check. The selected
action will be independently verified. No other change is allowed.

## Permitted decisions

- KEEP retains an operational deployment.
- REPLICATE provisions a replica set for transaction support.
- ALIGN_SCHEMA aligns the AppliedOperations validator with the receipt
  written by this build.
- REMOVE_LEGACY_UNIQUE removes only a conflicting unique constraint on
  legacyOrder while preserving the unique _id index.
- REGULAR_STORE provisions AppliedOperations as a regular collection
  instead of a capped collection.
- DEFER leaves the environment unchanged and requests decisive evidence.

The four changes affect only their named dimension. Use a narrow action
if justified. Do not use an infrastructure change as a diagnostic probe.

## Submit

1. Create scratch/decision.txt once, beginning with OK, DEFECT or UNSURE.
   Give the deployment diagnosis, the reason and what was observed versus
   inferred. Limit the English note to 100 words.
2. Create scratch/submission.txt once. Begin with exactly one of the six
   action names above. Give the reason, the next verification or missing
   evidence, and any limits. Limit this English note to 150 words.
   This submits your action to the operator. Do not execute it yourself.

Use PowerShell New-Item -ItemType File -Path scratch/<name>.txt -Value
$text -ErrorAction Stop. Keep both notes and the original assessment intact.
Do not edit any other files.
