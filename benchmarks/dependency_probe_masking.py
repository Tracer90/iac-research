"""Bounded diagnostic for masking and nonzero-baseline blind spots.

This is a small, deterministic synthetic diagnostic, not a probability estimate.
Each case has a known function (oracle). The goal is to show when a probe
strategy can miss a dependency because its perturbations preserve the output.
"""
from __future__ import annotations

import json
import random


VALUES = (-2, -1, 1, 2)


def make_cases():
    return [
        {"name": "additive_zero_baseline", "baseline": {"a": 0, "b": 0},
         "fn": lambda v: v["a"] + v["b"]},
        {"name": "product_zero_baseline", "baseline": {"a": 0, "b": 0},
         "fn": lambda v: v["a"] * v["b"]},
        {"name": "product_nonzero_baseline", "baseline": {"a": 1, "b": 1},
         "fn": lambda v: v["a"] * v["b"]},
        {"name": "cancellation_nonzero_baseline", "baseline": {"a": 1, "b": 1},
         "fn": lambda v: (v["a"] - v["b"]) ** 2},
        {"name": "conditional_nonzero_baseline", "baseline": {"a": 1, "b": 0},
         "fn": lambda v: 17 if v["a"] == 2 and v["b"] == -1 else 0},
    ]


def probes(strategy: str, baseline: dict[str, int], seed: int, budget: int = 16):
    names = tuple(baseline)
    if strategy == "coordinate":
        result = []
        for name in names:
            for delta in VALUES:
                point = dict(baseline)
                point[name] += delta
                result.append(point)
        return result
    if strategy == "random_joint":
        rng = random.Random(seed)
        result = []
        for _ in range(budget):
            result.append({name: baseline[name] + rng.choice(VALUES) for name in names})
        return result
    if strategy == "correlated_shift":
        # Adversarially preserves a-b for (a-b)^2: both inputs shift equally.
        return [
            {"a": baseline["a"] + delta, "b": baseline["b"] + delta}
            for delta in (-2, -1, 1, 2)
        ]
    raise ValueError(f"unknown strategy: {strategy}")


def run_masking_diagnostic(seed: int = 20261210, random_budget: int = 16):
    if random_budget < 1:
        raise ValueError("random_budget must be >= 1")
    rows = []
    for case_index, case in enumerate(make_cases()):
        baseline = case["baseline"]
        expected = case["fn"](baseline)
        strategies = ["coordinate", "random_joint"]
        if case["name"] == "cancellation_nonzero_baseline":
            strategies.append("correlated_shift")
        for strategy in strategies:
            points = probes(strategy, baseline, seed + case_index, random_budget)
            changed = sum(case["fn"](point) != expected for point in points)
            rows.append({
                "case": case["name"],
                "baseline": baseline,
                "strategy": strategy,
                "probe_evaluations": len(points),
                "changed_outputs": changed,
                "detected": changed > 0,
                "false_negative": changed == 0,
            })
    return {
        "seed": seed,
        "random_budget": random_budget,
        "case_count": len(make_cases()),
        "results": rows,
        "oracle": "Known deterministic function definition for every case.",
        "warning": "Diagnostic examples only; counts are not real-world rates or model-performance estimates.",
    }


if __name__ == "__main__":
    print(json.dumps(run_masking_diagnostic(), indent=2))
