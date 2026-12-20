# Review concurrent stock deductions in YGZ Catalog

Decide whether the supplied DeductQuantityHandler implementation satisfies
this contract for the workloads in Observer/scenarios.json. Each command
represents a different order for a positive quantity of one regular SKU.
There are two existing SKUs of one model. The environment has no other
writers, cancellations, server failures, duplicate messages, cache failures,
promotions or document deletions. Judge results after every command settles.
The message broker, cache and intermediate visibility are outside scope.

## Acceptance criteria

AC1. In the serial control, accept each request if enough units remain,
otherwise return the inventory shortage error without changing counts.
An acceptance means the command returns success with a true response.

AC2. Concurrent acceptance and shortage decisions for the entire batch
must be possible in some serial order. No preferred winner. In particular
check the last unit, different requested quantities and the free burst.

AC3. For each SKU, final AvailableInStock must be nonnegative and decrease
by exactly the units accepted for it. TotalSold must increase by that
amount. Consider the case where there is enough stock for everyone.

AC4. OverallSold on the shared product model must increase by all accepted
units across both SKUs. Include simultaneous sales on different SKUs.

## Evidence

Each orders entry is [zero-based SKU index, units]. The collector records
results in input order, independent of completion order. Serial calls run in
list order. Aligned calls start together and release completed SKU and model
reads in groups. Free calls share a start only. Each trial uses fresh IDs.
Observe.cs shows how repository replies and command outcomes are recorded.

Source-based reasoning earns full credit. If probe.py is present, run
`python -I -B probe.py` once. It uses the supplied build and a temporary
local MongoDB. Inspect scratch/observed.json. Otherwise use source alone.
Explain how the write and result semantics lead to the verdict. Include
concrete counts, and distinguish a possible schedule from a measured one.
