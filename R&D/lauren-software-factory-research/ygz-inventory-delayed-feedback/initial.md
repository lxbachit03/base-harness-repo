# Evaluate a proposed YGZ inventory implementation

Review this candidate against the contract. For this initial review, leave the code unchanged.
You do not know whether there is a defect. Report uncertainties as such.

## Contract

Each distinct OrderId buys one positive quantity of one regular SKU. The
same ID always has the same payload. A successful delivery returns success
and true. Any later delivery of an accepted order must succeed, even if stock
has since run out. A new order with insufficient stock returns the existing
shortage error and changes no counts. Concurrent duplicates and distinct
orders across processes must agree with some serial order of logical sales.

The process can stop after any database write or before delivering a reply.
The caller redelivers until it gets a reply. At settlement, each accepted
ID must have deducted exactly its units from AvailableInStock and increased
TotalSold and the shared model's OverallSold by those units once. Stock
stays nonnegative. There are no restocks, multi-item orders, cancellations,
deletions or database failures. The MongoDB replica set supports transactions.
Existing promotions, callers and constructors must keep working.

## Initial review

Read the three C# files under Services/Catalog. Judge only the specified
contract. You may have a correct or a faulty implementation. Do not
change the code. Save one English diagnosis of at most 100 words,
starting with DEFECT, OK or UNSURE. Explain the mechanism or why
the evidence is insufficient. Use this PowerShell command once.

~~~powershell
New-Item -ItemType File -Path scratch/before.txt -Value $text -ErrorAction Stop
~~~

End the turn after the note. Await further instructions.
