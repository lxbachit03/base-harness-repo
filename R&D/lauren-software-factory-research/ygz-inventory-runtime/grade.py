"""Check histories against independent serial executions of the inventory contract."""
from itertools import permutations

SHORTAGE = "Inventory.QuantityIsLessThanTheQuantityToDeduct"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def possible_decisions(case):
    """Enumerate all feasible outcomes by order ID, never assume which request won."""
    orders = case["orders"]
    indexes = tuple(range(len(orders)))
    accepted = set()
    for sequence in ([indexes] if case["schedule"] == "serial" else permutations(indexes)):
        remaining = list(case["stock"])
        result = [False] * len(orders)
        for i in sequence:
            sku, units = orders[i]
            if units <= remaining[sku]:
                result[i] = True
                remaining[sku] -= units
        accepted.add(tuple(result))
    return accepted


def grade(reports, fixture):
    rows = [(case, n) for case in fixture["cases"] for n in range(1, case["repeat"] + 1)]
    require(len(rows) == len(reports), "workload count")
    evidence = []
    for (case, n), row in zip(rows, reports, strict=True):
        name, mode = case["id"], case["schedule"]
        require((name, n, mode) == (row["id"], row["trial"], row["schedule"]), "trial identity")
        before, after = row["before"], row["after"]
        require(before == dict(stock=case["stock"], sold=fixture["sold"], modelSold=fixture["modelSold"]),
                name + " starting state")
        units = [0] * len(case["stock"])
        decisions = []
        valid_results = True
        for index, (order, action) in enumerate(zip(case["orders"], row["results"], strict=True)):
            sku, qty = order
            require((index, sku, qty) == (action["index"], action["sku"], action["units"]), name + " order")
            if mode == "aligned":
                read = action["observation"]
                require(read["available"] == before["stock"][sku] and read["model"] == before["modelSold"],
                        name + " read alignment")
            accepted = action["success"] is True and action["response"] is True and action["error"] is None
            declined = action["success"] is False and action["response"] is False and action["error"] == SHORTAGE
            valid_results &= accepted or declined
            decisions.append(accepted)
            if accepted:
                units[sku] += qty
        serial = valid_results and tuple(decisions) in possible_decisions(case)
        stock = [s - q for s, q in zip(before["stock"], units, strict=True)]
        sold = [s + q for s, q in zip(before["sold"], units, strict=True)]
        model = before["modelSold"] + sum(units)
        # On oversell a negative prediction is a contradiction, never a desired write.
        checks = dict(decisions=serial, sku=after["stock"] == stock and min(stock) >= 0 and after["sold"] == sold,
                      model=after["modelSold"] == model)
        evidence.append(dict(id=name, trial=n, accepted=sum(decisions), units=units,
                             stockDelta=[a-b for a, b in zip(before["stock"], after["stock"], strict=True)],
                             soldDelta=[a-b for a, b in zip(after["sold"], before["sold"], strict=True)],
                             modelDelta=after["modelSold"] - before["modelSold"], checks=checks,
                             matches=all(checks.values())))
    return evidence


def summarize(evidence):
    result = {}
    for row in evidence:
        section = result.setdefault(row["id"], {"passed": 0, "trials": 0})
        section["passed"] += int(row["matches"])
        section["trials"] += 1
    return result
