# Recover a YGZ inventory deduction when delivery repeats

Implement a repair in the supplied Catalog source. The current version
already handles simultaneous regular sales with distinct order IDs if
both writes finish. The application process can stop between writes, or
the caller can lose the reply. Another process then delivers the same
order again. Deliveries can also overlap. No process-local state survives.

## Contract

1. Each distinct OrderId is one regular sale of a positive quantity on
   one existing SKU. A repeated ID has the same payload. Return the same
   success with response true for every delivery of an accepted order,
   even if stock has since run out. Insufficient stock must return the
   existing shortage error and leave all counters unchanged.
2. On interruption, redelivery must recover the logical operation. The
   caller retries until a response is received. After recovery each
   accepted ID reduces AvailableInStock exactly once and increases TotalSold
   and the shared product model's OverallSold by that quantity exactly once.
   A lost reply after completion must also be safe. Interim state before
   redelivery is recorded separately from settled correctness.
3. For concurrent deliveries across processes, the decisions must agree
   with some serial processing of distinct orders. No preferred winner.
   No negative stock. Two SKUs can share one product model.
4. Preserve promotions and existing callers. There are no deletes,
   restocks, multi-item orders, server failures or cache failures. Ignore
   broker and cache semantics. The MongoDB replica set supports transactions.
   Each scenario starts with the application collections only. Persist
   any deduplication state in that scenario's database.

## Scope and workflow

Change only these existing files under Services/Catalog.

- YGZ.Catalog.Application/Inventory/Commands/DeductQuantity/DeductQuantityHandler.cs
- YGZ.Catalog.Application/Abstractions/Data/IMongoRepository.cs
- YGZ.Catalog.Infrastructure/Persistence/Repositories/MongoRepository.cs

Use the existing injected repository client and database. Leave its
client construction and the ObserverClient hook unchanged. Do not open
another client or depend on observer types. Keep constructors and the
current public API compatible. You may add repository methods. All
implementations of this repository interface are in the supplied copy.
Do not change build files, observation code, inputs, logs or dependencies.

Use Observer/scenarios.json and source to understand the examples.
A step is a simultaneous batch. A new C# process calls the real handler
for each delivery. Each numeric Id maps to a stable order GUID. The
observer exits a process after MongoDB acknowledges a specified write
or after the handler succeeds but before returning the reply.

1. Implement a complete first candidate. Run `python -I -B check.py`
   before revising. This is the only allowed build or execution command.
   It saves the current source before it returns any feedback.
2. Inspect the output. Both environments compile offline. When database.py
   exists the command also runs the public cases in temporary MongoDB.
   Revise as needed. At most three checks total. Check the exact final
   version. A check can take over a minute.
3. Leave your final code in place. In scratch/submission.txt identify the
   change, what you actually checked, what changed after the first check,
   and remaining limits. Do not claim any unobserved execution.
