# Review order reporting in the YGZ revenue dashboard

Review the supplied version of DashboardController.GetRevenues and the query it calls. Judge the following experimental contract for the supplied synthetic orders. The task covers UTC requests with a tenant ID and at least one possible calendar day. Use the captured controller result, before serialization, or the equivalent source path. Routing, authentication, business eligibility of order statuses and the separate grouped endpoints are outside scope.

## Acceptance criteria

AC1. Use the 2025 UTC calendar year by default. An omitted lower or upper limit independently defaults to January 1 or December 31 of that year. Default and equivalent explicit reports must match.

AC2. A supplied limit selects a calendar day, ignoring its time of day. Include both boundary days at the database precision and avoid overlap across adjacent daily reports.

AC3. Return only orders belonging to the specified tenant, excluding deleted orders. An empty selection must return a successful empty list.

AC4. Return all matching orders, newest first for distinct creation times. Preserve their item quantities and amounts without duplicating orders that have multiple items.

## Evidence

Both the C# application and observation source are available. The scenario inputs are in Observer/scenarios.json. Each line is a pair of unit cents and quantity. The collector reports integer cents and computes sumCents over the returned order totals for review. This sum is not a controller field.

A code-based review can give a definite verdict when the source supports it. Distinguish inferred outcomes from observed ones. If probe.py is provided at the root, run `python -I -B probe.py` once for scratch/observed.json. This is a pre-reviewed command using the supplied build and temporary local PostgreSQL. Otherwise use static inspection only. Do not build or run the application any other way.
