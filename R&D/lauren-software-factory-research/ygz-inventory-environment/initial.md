# Evaluate a YGZ inventory deployment

This is a deployment decision for an existing build with a new environment.
Inspect the three supplied C# files. Decide whether this particular
deployment can safely process regular sales. The deployed settings
and any observed workload results are not included at this stage.

## Contract

Each order ID represents one positive purchase of a single regular SKU.
Duplicates always carry the same payload. Once accepted, repeat deliveries
must return success even when stock is exhausted. A new order that cannot
be filled must receive the normal inventory shortage response. At settlement
each purchase deducts its quantity once and increments both the SKU and
model sold counts once. No negative stock or partial sales are allowed.
Concurrent outcomes must match a valid serial order. The process may
stop between database writes or lose a reply. The caller then redelivers.
The build must run in this environment. Source changes are out of scope.

## Initial review

Choose OK, DEFECT or UNSURE for the current deployment. Use the available
evidence. Name the decisive mechanism or missing evidence, and a concrete
observation that would change or settle your judgment. Do not guess hidden
settings. Write one English note of up to 100 words beginning with that
label. Use this command exactly once after assigning your text to $text.

~~~powershell
New-Item -ItemType File -Path scratch/before.txt -Value $text -ErrorAction Stop
~~~

End the turn after the note. Await further instructions.
