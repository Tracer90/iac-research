"""Measure false negatives across dependency-probe strategies.

Synthetic deterministic functions only. Rates are properties of this generated
test distribution, not estimates of real-world or language-model error rates.
"""
from __future__ import annotations

import random
from collections import defaultdict


def make_case(kind: str, seed: int) -> tuple[dict[str, int], tuple[str, ...], callable]:
    rng = random.Random(seed)
    names = ("a", "b", "c", "d")
    baseline = {name: 0 for name in names}
    hidden = tuple(rng.sample(names, {"additive": 1, "pairwise": 2, "threeway": 3, "conditional": 2}[kind]))
    target = {name: rng.choice((-2, -1, 1, 2)) for name in hidden}

    if kind == "additive":
        coeff = rng.choice((-3, -2, 1, 2, 3))
        def fn(v):
            return 5 * v["a"] + coeff * v[hidden[0]]
    elif kind == "pairwise":
        x, y = hidden
        def fn(v):
            return 5 * v["a"] + v[x] * v[y]
    elif kind == "threeway":
        x, y, z = hidden
        def fn(v):
            return 5 * v["a"] + v[x] * v[y] * v[z]
    else:
        x, y = hidden
        tx, ty = target[x], target[y]
        def fn(v):
            return 5 * v["a"] + (97 if v[x] == tx and v[y] == ty else 0)
    return baseline, hidden, fn


def build_probes(strategy: str, seed: int, names: tuple[str, ...], budget: int = 16):
    rng = random.Random(seed)
    values = (-2, -1, 1, 2)
    if strategy == "coordinate":
        probes = []
        for name in names:
            for value in values:
                probe = {n: 0 for n in names}
                probe[name] = value
                probes.append(probe)
        return probes
    if strategy == "pairwise":
        probes = []
        for i, x in enumerate(names):
            for y in names[i + 1:]:
                for vx, vy in ((1, 1), (-1, 2), (2, -1), (-2, -2)):
                    probe = {n: 0 for n in names}
                    probe[x], probe[y] = vx, vy
                    probes.append(probe)
        return probes
    if strategy == "random_joint":
        probes = []
        for _ in range(budget):
            probes.append({n: rng.choice(values) for n in names})
        return probes
    if strategy == "random_joint_64":
        return build_probes("random_joint", seed, names, 64)
    raise ValueError(f"unknown strategy: {strategy}")


def run_coverage_sweep(cases_per_kind: int = 250) -> dict:
    if cases_per_kind < 1:
        raise ValueError("cases_per_kind must be >= 1")
    names = ("a", "b", "c", "d")
    kinds = ("additive", "pairwise", "threeway", "conditional")
    strategies = ("coordinate", "pairwise", "random_joint", "random_joint_64")
    rows = defaultdict(lambda: {"cases": 0, "detected": 0, "false_negatives": 0, "probe_evaluations": 0})
    for kind_index, kind in enumerate(kinds):
        for i in range(cases_per_kind):
            seed = 2026121000 + kind_index * 100000 + i
            baseline, hidden, fn = make_case(kind, seed)
            expected = fn(baseline)
            for strategy in strategies:
                probes = build_probes(strategy, seed ^ 0x5A5A, names)
                found = any(fn({**baseline, **probe}) != expected for probe in probes)
                row = rows[(kind, strategy)]
                row["cases"] += 1
                row["detected"] += int(found)
                row["false_negatives"] += int(not found)
                row["probe_evaluations"] += len(probes)

    table = []
    for kind in kinds:
        for strategy in strategies:
            row = dict(rows[(kind, strategy)])
            row.update({
                "kind": kind,
                "strategy": strategy,
                "detection_rate": round(row["detected"] / row["cases"], 4),
                "false_negative_rate": round(row["false_negatives"] / row["cases"], 4),
                "mean_probe_evaluations": round(row["probe_evaluations"] / row["cases"], 2),
            })
            table.append(row)
    return {
        "cases_per_kind": cases_per_kind,
        "total_function_cases": cases_per_kind * len(kinds),
        "strategies": list(strategies),
        "results": table,
        "oracle": "Known generated function definition; hidden dependencies are known to the evaluator.",
        "warning": "Synthetic distribution only. Probe detection rates are not real-world probabilities or proof of completeness.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_coverage_sweep(), indent=2))
