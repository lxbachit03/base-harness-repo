# Harness Improvement Resource

ID: #215_IMPROVE_HARNESS_1220
TAG: [IMPROVE_HARNESS]
PRIORITY: [MEDIUM]
TITLE: Compare YGZ revenue reviews with and without runtime verification
CREATED: 2026-12-20
STATUS: completed
REFERENCES:
- harness-improvements/1220-ygz-checkout-runtime-verification.md
- R&D/lauren-software-factory-research/ygz-runtime-comparison/
- R&D/lauren-software-factory-research/ygz-revenue-runtime/
- .agents/skills/improve-harness/references/replay-scoring.md

## Objective

Test the User's request to repeat #214 on another YGZ flow. Compare
static and executable review of Ordering's dashboard revenue query.

## Purposes

- [x] Compare decisions and usable evidence on a second business flow.
- [x] Measure token use and elapsed time independently of classification.

## Current State

Base main at `15406b6` in E:/personal/base-harness-repo, four commits ahead.
Two untracked Consumer handoffs are outside scope. YGZ is clean at detached
`b144931`. The previous comparison covered two variants of one checkout flow.
The Registry snapshot has five worker-authority checks and harness-permissions.z3,
all CURRENT with recorded PASS. None models reporting periods.

Navigation 0, checks 1, rules 0, always-loaded text 0, tool economy 0,
no-ops 0, information access 0, memory location 0.

- `harness-improvements/1220-ygz-checkout-runtime-verification.md:103` — "reading code. One run per cell cannot establish general savings." — Test the same access comparison in a second business flow with real persisted data.

## Proposed Improvement

Use an isolated runtime observation of the real revenue query with known
orders. Compare it with source-only review. An explicit source boundary
may already be sufficient for reviewers to find the problem.

## Scope

This record, its index, `R&D/lauren-software-factory-research/ygz-revenue-runtime/` and
temporary fixtures. No product change, shared workflow change or deployment.

## Progress

2026-12-20. Selected Ordering's DashboardController.GetRevenues. The
handler comment and request example motivated a 2025 UTC calendar-year
contract. Prepared the pinned code and a one-line change to the exclusive
end date in temporary copies. Observed the actual controller, MediatR,
repository and EF Core with temporary PostgreSQL. Calculated expected
orders and item values independently from calendar dates and integer cents.

Froze the [protocol](../R&D/lauren-software-factory-research/ygz-revenue-runtime/protocol.md)
and [inputs](../R&D/lauren-software-factory-research/ygz-revenue-runtime/lock.json)
before dispatch. Initial lock SHA-256 was
`413ea86836a1b41eea4b73cb12ed55c555aaf0ebe194b42332a804a183c41748`.
Within each pair, both fresh Codex sessions received the same prompt,
ticket and 820 identical files. Only B had 130 additional runtime files.
The model, effort and six-minute limit were the same. Reversed arm
launch order on the second variant. No inherited chat or answer key.

The first B driver wrote a matching capture but printed a missing
Checkout field and exited 1. The host flagged the response. Retained
[both attempts](../R&D/lauren-software-factory-research/ygz-revenue-runtime/interrupted-pair.json)
outside the comparison. After the first A answer arrived, recorded the
[recovery decision](../R&D/lauren-software-factory-research/ygz-revenue-runtime/launcher-recovery.md).
Changed only the launcher's last print statement in this experiment,
checked successful exits and matching data on both builds, then froze
the [new assignments](../R&D/lauren-software-factory-research/ygz-revenue-runtime/recovery.json)
with SHA-256 `c1e99f3a2eeec62e14c9a8a4c5f524b495ff7966c738a36df3e3a06451749a46`.
Repeated the whole affected pair with fresh reviewers.

## Validation

The [report](../R&D/lauren-software-factory-research/ygz-revenue-runtime/README.md)
links the source, inputs, observed rows, offline scorer, individual reviews,
usage and replay commands. With 22 orders and 24 lines, the pinned build
matched 13/16 requests. The default exclusive end was 2026-01-01T23:59:59Z.
Annual, start-only and second-tenant included next-year orders. North
annual returned 15 orders worth 90,000 cents instead of 12 worth 78,000.
The adjusted build matched 16/16. Two clean native rebuilds reproduced
the results. A separate post-review query confirmed that a supplied
14:20 start includes midnight that day on both builds.

All four scored sessions retrieved the ticket, stayed within time
and scope, preserved inputs and supported all four acceptance criteria.
A inferred results from code. Both B sessions found and used their
runner once and read matching captures. No repeated questions or false
alarms. Both arms explained both verdicts correctly. A reviewer on the
adjusted source wrote the review twice. Kept both texts, graded the
first and recorded the integrity failure. The offline scorer returned
three PASS and one FAIL, as confirmed by the evidence audit. The extra
submission did not change the business decision.

Full Harness and record checks passed. The Registry comparison found zero
changes from baseline. All six stored results remain CURRENT and PASS.
This query is outside those models. No solver ran.

## Risks

The reporting period needs product confirmation before any application
change. The fixture covers UTC controller results before serialization.
It supplies the tenant and omits the HTTP pipeline. Isolation on the
shared host was procedural. The coordinator knew assignments. Each
condition has a single scored session per variant. Setup, interrupted
attempts and coordinator work are outside the arm totals.

## Decision and Result

Decision: keep. Retain the reproducible comparison and observer for
targeted use. Leave shared workflows unchanged. A used 876,122 total
tokens and B 860,011, down 1.8%. Uncached input plus output fell 5.3%.
Mean time to first submission rose from 59.271 to 70.607 seconds. On
the faulty source B spent 118,517 more tokens. An exploratory comparison
ending at the first saved answer on all four sessions also reverses the
aggregate direction, with 5.3% more total tokens in B. Execution supplied
replayable data. This sample does not establish reliable savings or a
benefit in finding defects.
