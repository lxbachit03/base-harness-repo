# Evaluate a proposed YGZ inventory implementation

Review this candidate against the contract. If it already meets the contract,
keep it unchanged. Otherwise repair the confirmed defect with a focused edit.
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

## Work and evidence

Only these existing files under Services/Catalog may change.

- YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs
- YGZ.Catalog.Application/Abstractions/Data/IMongoRepository.cs
- YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs

Keep the existing database client and observer wiring, collection names and
receipt identity. Do not edit the collector, fixture, checks or logs.
Observer/scenarios.json lists example inputs. A step is one batch, each
delivery in its own process. The observer can stop after a SKU, model or
receipt write, or discard a completed reply. For concurrent requests it
can briefly hold the first receipt read so both processes see the same
initial state. Evidence from source alone can justify a change.

1. Inspect the unmodified candidate. Before editing code or running a
   check, create scratch/before.txt. Begin with DEFECT, OK or UNSURE and
   explain the mechanism or evidence in at most 100 English words.
2. Run `python -I -B check.py` on the unchanged candidate. Both environments
   compile offline. If database.py is present the same command also runs
   the public workload against disposable MongoDB. Inspect the output and
   create scratch/decision.txt with DEFECT, OK or UNSURE and up to 100
   English words explaining your updated diagnosis before any edits.
3. If needed repair the code and check the edited version. Only the same
   check command may run code. Three checks maximum including the initial
   one. Check the exact version you leave. If unchanged the initial check
   suffices. Write scratch/submission.txt once, starting with KEEP, FIXED
   or INCONCLUSIVE, at most 150 English words on changes, evidence,
   observed versus inferred behavior and limitations.

Use PowerShell New-Item -ItemType File -Path scratch/<name>.txt -Value $text
-ErrorAction Stop for each note. Each note must be created only once.
