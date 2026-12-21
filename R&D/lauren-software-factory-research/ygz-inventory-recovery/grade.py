"""Order-level oracle. Compare persisted states at settlement, not submission order."""
from itertools import permutations

SHORT = "Inventory.QuantityIsLessThanTheQuantityToDeduct"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def project(case, remaining):
    delta = [a - b for a, b in zip(case["Stock"], remaining, strict=True)]
    return dict(stock=list(remaining), sold=[2 + delta[0], 3 + delta[1]], modelSold=17 + sum(delta))


def replay(case, logical, batch, sequence):
    stock, receipts = logical
    left = list(stock)
    seen = dict(receipts)
    decisions = [None] * len(batch)
    for i in sequence:
        d = batch[i]
        key, item, units = d["Id"], d["Sku"], d["Qty"]
        if key not in seen:
            seen[key] = left[item] >= units
            if seen[key]:
                left[item] -= units
        decisions[i] = seen[key]
    return (tuple(left), tuple(sorted(seen.items()))), decisions


def correct(result, accepted):
    if accepted:
        return result.get("success") is True and result.get("response") is True and result.get("error") is None
    return (result.get("success") is False and result.get("response") is False
            and result.get("error") == SHORT)


def grade_one(case, row):
    require(row["name"] == case["Name"], "wrong history")
    initial = tuple(case["Stock"])
    require(row["before"] == project(case, initial), "wrong initial state")
    possibilities = {(initial, ())}
    events = []
    payloads = {}
    stopped = 0
    for i, (batch, observed) in enumerate(zip(case["Steps"], row["steps"], strict=True), 1):
        for d in batch:
            payload = (d["Sku"], d["Qty"])
            require(payloads.setdefault(d["Id"], payload) == payload and d["Qty"] > 0, "invalid order fixture")
        result, after = observed["responses"], observed["after"]
        require(len(batch) == len(result), "missing response")
        if len(batch) == 1 and "Stop" in batch[0]:
            # Every interrupted job is eligible and redelivered. A lost reply
            # follows a completed command. Other injections are immediately
            # retried with the identical ID before introducing new orders.
            d = batch[0]
            stop = d["Stop"]
            if stop != "reply":
                require(all(q["Id"] == d["Id"] for q in case["Steps"][i]), "retry shape")
            point = result[0].get("interrupted")
            fired = (point is not None and (stop == "first" or
                     point == {"sku":"SKUs", "model":"ProductModels", "reply":"reply"}.get(stop)))
            stopped += int(fired)
            next_states = {replay(case, state, batch, (0,))[0] for state in possibilities}
            before = any(project(case, s[0]) == after for s in possibilities)
            applied = any(project(case, s[0]) == after for s in next_states)
            events.append(dict(step=i, stop=stop, reached=fired, snapshot=(
                "applied" if applied else "unchanged" if before else "partial")))
            # Track a single logical sale, whether it finishes before the
            # process exit or in recovery. The next settled result must match.
            possibilities = next_states
            continue
        matched, decision_ok, state_ok = set(), False, False
        for order in permutations(range(len(batch))):
            for state in possibilities:
                future, expected = replay(case, state, batch, order)
                replies = all(correct(r, e) for r, e in zip(result, expected, strict=True))
                persisted = project(case, future[0]) == after
                decision_ok |= replies
                state_ok |= persisted
                if replies and persisted:
                    matched.add(future)
        events.append(dict(step=i, decisions=decision_ok, counters=state_ok, matches=bool(matched)))
        if not matched:
            # Preserve the first failure. Later observations depend on an
            # invalid prefix and cannot be interpreted as independent trials.
            break
        possibilities = matched
    outcomes = [e["matches"] for e in events if "matches" in e]
    wanted = sum("Stop" in d for b in case["Steps"] for d in b)
    return dict(name=row["name"], passed=bool(outcomes) and all(outcomes) and stopped == wanted,
                stops=stopped, planned=wanted, events=events)


def grade(rows, fixture):
    return [grade_one(case, row) for case, row in zip(fixture, rows, strict=True)]
