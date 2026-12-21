# Repair concurrent deductions in YGZ Catalog

Implement a fix in the supplied source. Independent orders can consume
the same stock or affect the sales total of one product model. At present
the counts after concurrent commands can disagree with what was accepted.

## Scope

Each order has one regular item with a positive quantity. Each SKU and its
product model exist throughout the batch. Orders have distinct IDs. Writers
can run in different service processes against the same MongoDB. Assume no
other writers, server failures, retries, crashes or cancellation. Judge the
result after the entire batch settles. Cache behavior and the message bus
are outside scope. Preserve the event promotion path and existing callers.

1. Keep serial behavior. A command accepts with success and response true
   if the stock suffices. Otherwise it returns the existing inventory
   shortage error without changing counts.
2. Concurrent acceptances and rejections must agree with some serial order
   of those commands. Any winner is valid.
3. For each SKU, AvailableInStock must stay nonnegative. Its decrease and
   the increase in TotalSold must equal the accepted units for that SKU.
4. OverallSold must increase by the sum of all accepted units for the
   model, including simultaneous sales on different SKUs.

Change only these existing files as needed under Services/Catalog.

- YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs
- YGZ.Catalog.Application/Abstractions/Data/IMongoRepository.cs
- YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs

Keep constructors compatible. Preserve existing repository methods for
other callers. Use the supplied dependencies. The scoped checkout contains
all implementations of this repository interface used for the task.

## Development and delivery

Observer/scenarios.json contains examples. Each order is [zero-based SKU
index, units]. Observe.cs uses real repositories and holds completed reads
briefly for some workloads. This is instrumentation. Leave it untouched.

Run `python -I -B check.py` on your edited code. Up to three calls in total.
Both environments build offline and return diagnostics. When database.py
is supplied, this command also runs the examples against a fresh disposable
local MongoDB and reports observations. Only this command may build or
execute application code. Inspect the resulting evidence before deciding
whether to revise. Check your final changes before submission.

Leave the patch in place. Submit a short note in scratch/submission.txt
with your changes, evidence and remaining limitations. Identify what was
executed and what you inferred. Do not claim access to other workloads.
