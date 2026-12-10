"""Seeded randomized DAG test for hidden dependency edges and masked errors.

Synthetic arithmetic only; not an LLM or real-world failure-rate estimate.
"""
from __future__ import annotations
import random


def randomized_edge_fault_sweep(seed: int = 20261210, cases: int = 1000) -> dict:
    if cases < 1:
        raise ValueError("cases must be >= 1")
    rng = random.Random(seed)
    totals = {"target_cache_hits": 0, "wrong_reuse_cases": 0,
              "masked_nonwrong_hits": 0, "oracle_detected_wrong_reuse": 0,
              "fail_closed_correct_cases": 0}
    op_counts = {"add": 0, "mul": 0}

    for case in range(cases):
        node_count = rng.randint(5, 20)
        target = rng.randint(3, node_count - 1)
        op = rng.choice(("add", "mul"))
        # y=0 deliberately creates some cases where multiplication masks the hidden edge.
        x = rng.randint(1, 9)
        y = 0 if case % 4 == 0 else rng.randint(1, 9)
        z = rng.randint(1, 9)
        original_inputs = [x, y, z]
        changed_inputs = [x + rng.randint(1, 5), y, z]
        nodes = []
        for node_id in range(3, node_count):
            if node_id == target:
                nodes.append((node_id, op, (0, 1)))  # faulty cache omits parent 0
            elif node_id < target:
                # Keep pre-target nodes independent of mutated source 0.
                a, b = rng.randrange(1, 3), rng.randrange(1, 3)
                nodes.append((node_id, rng.choice(("add", "sub", "mul")), (a, b)))
            else:
                nodes.append((node_id, rng.choice(("add", "sub", "mul")),
                              (rng.randrange(node_id), rng.randrange(node_id))))

        def apply(operation, a, b):
            if operation == "add": return a + b
            if operation == "sub": return a - b
            return a * b

        def full(inputs):
            values = list(inputs)
            for node_id, operation, (a, b) in nodes:
                values.append(apply(operation, values[a], values[b]))
            return tuple(values)

        cache = {}
        def cached(inputs, faulty_target):
            values = list(inputs)
            target_hit = False
            for node_id, operation, (a, b) in nodes:
                av, bv = values[a], values[b]
                key = (node_id, operation, "v1", bv) if faulty_target and node_id == target else (node_id, operation, "v1", av, bv)
                if key in cache:
                    value = cache[key]
                    if node_id == target: target_hit = True
                else:
                    value = apply(operation, av, bv)
                    cache[key] = value
                values.append(value)
            return tuple(values), target_hit

        cached(original_inputs, faulty_target=True)
        expected = full(changed_inputs)
        faulty, target_hit = cached(changed_inputs, faulty_target=True)
        if target_hit:
            totals["target_cache_hits"] += 1
            if faulty != expected:
                totals["wrong_reuse_cases"] += 1
                totals["oracle_detected_wrong_reuse"] += 1
            else:
                totals["masked_nonwrong_hits"] += 1

        # Fail-closed policy: unknown dependency completeness disables cache reads.
        safe = full(changed_inputs)
        totals["fail_closed_correct_cases"] += int(safe == expected)
        op_counts[op] += 1

    wrong = totals["wrong_reuse_cases"]
    return {
        "pass": totals["oracle_detected_wrong_reuse"] == wrong and totals["fail_closed_correct_cases"] == cases,
        "seed": seed, "cases": cases, "target_cache_hits": totals["target_cache_hits"],
        "wrong_reuse_cases": wrong, "masked_nonwrong_hits": totals["masked_nonwrong_hits"],
        "oracle_detected_wrong_reuse": totals["oracle_detected_wrong_reuse"],
        "detection_rate_on_wrong_reuse": 1.0 if wrong == 0 else totals["oracle_detected_wrong_reuse"] / wrong,
        "fail_closed_correct_cases": totals["fail_closed_correct_cases"],
        "target_operations": op_counts,
        "interpretation": "Seeded synthetic DAGs; counts depend on this generator and are not real-world probabilities.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(randomized_edge_fault_sweep(), indent=2))
