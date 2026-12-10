"""Compare exact reuse, an intentionally incomplete key, and fail-closed recomputation.

This is a deterministic synthetic arithmetic benchmark, not an LLM evaluation.
"""
from __future__ import annotations
import random


def compare_cache_policies(seed: int = 20261210, cases: int = 1000) -> dict:
    if cases < 1:
        raise ValueError("cases must be >= 1")
    rng = random.Random(seed)
    policies = ("exact", "faulty", "fail_closed")
    totals = {
        p: {"executions": 0, "cache_hits": 0, "target_cache_hits": 0,
            "wrong_target_reuses": 0, "wrong_final_outputs": 0,
            "masked_target_hits": 0}
        for p in policies
    }
    full_recompute_executions = 0

    def apply(op: str, a: int, b: int) -> int:
        if op == "add":
            return a + b
        if op == "sub":
            return a - b
        if op == "mul":
            return a * b
        raise ValueError(f"unknown operation: {op}")

    def evaluate(inputs: list[int], nodes: list[tuple], cache: dict | None,
                 policy: str, target_id: int) -> tuple[tuple[int, ...], int, int, bool]:
        values = list(inputs)
        hits = executions = 0
        target_hit = False
        for node_id, op, (left, right) in nodes:
            a, b = values[left], values[right]
            if policy == "faulty" and node_id == target_id:
                key = (node_id, op, "op-v1", b)  # Deliberately omits parent a.
            else:
                key = (node_id, op, "op-v1", a, b)
            if cache is not None and key in cache:
                value = cache[key]
                hits += 1
                if node_id == target_id:
                    target_hit = True
            else:
                value = apply(op, a, b)
                executions += 1
                if cache is not None:
                    cache[key] = value
            values.append(value)
        return tuple(values), hits, executions, target_hit

    for case in range(cases):
        node_count = rng.randint(5, 20)
        target = rng.randint(3, node_count - 1)
        original = [rng.randint(-5, 9) for _ in range(3)]
        changed = original[:]
        changed[0] += rng.choice((-5, -3, -1, 1, 3, 5))
        nodes = []
        for node_id in range(3, node_count):
            if node_id == target:
                nodes.append((node_id, rng.choice(("add", "mul")), (0, 1)))
            elif node_id < target:
                # Earlier nodes do not depend on source 0, isolating the injected fault.
                nodes.append((node_id, rng.choice(("add", "sub", "mul")),
                              (rng.randrange(1, 3), rng.randrange(1, 3))))
            else:
                nodes.append((node_id, rng.choice(("add", "sub", "mul")),
                              (rng.randrange(node_id), rng.randrange(node_id))))

        expected_values, _, expected_execs, _ = evaluate(changed, nodes, None, "exact", target)
        full_recompute_executions += expected_execs + len(nodes)

        for policy in policies:
            cache = {} if policy != "fail_closed" else None
            _, hits1, execs1, _ = evaluate(original, nodes, cache, policy, target)
            actual, hits2, execs2, target_hit = evaluate(changed, nodes, cache, policy, target)
            totals[policy]["executions"] += execs1 + execs2
            totals[policy]["cache_hits"] += hits1 + hits2
            totals[policy]["target_cache_hits"] += int(target_hit)
            target_wrong = actual[target] != expected_values[target]
            final_wrong = actual[-1] != expected_values[-1]
            totals[policy]["wrong_target_reuses"] += int(target_hit and target_wrong)
            totals[policy]["wrong_final_outputs"] += int(final_wrong)
            totals[policy]["masked_target_hits"] += int(target_hit and not target_wrong)

    # Every evaluated node is either executed or served by a cache hit.
    for policy in policies:
        totals[policy]["accounting_matches"] = (
            totals[policy]["executions"] + totals[policy]["cache_hits"]
            == full_recompute_executions
        )
    totals["exact"]["pass"] = totals["exact"]["wrong_final_outputs"] == 0
    totals["faulty"]["pass"] = (
        totals["faulty"]["wrong_target_reuses"] > 0
        and totals["faulty"]["masked_target_hits"] > 0
    )
    totals["fail_closed"]["pass"] = (
        totals["fail_closed"]["wrong_final_outputs"] == 0
        and totals["fail_closed"]["cache_hits"] == 0
    )
    return {
        "pass": all(totals[p]["pass"] and totals[p]["accounting_matches"] for p in policies),
        "seed": seed,
        "cases": cases,
        "full_recompute_executions_for_two_passes": full_recompute_executions,
        "policies": totals,
        "interpretation": "Synthetic arithmetic only; counts depend on this generator and are not real-world probabilities or LLM reasoning gains.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(compare_cache_policies(), indent=2))
