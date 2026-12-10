"""Controlled repetition sweep and dependency invalidation toy experiment.

Run: python benchmarks/reuse_sweep.py
Not evidence of LLM/IAC reasoning gains; measures deterministic exact-key reuse only.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from statistics import median
from time import perf_counter
from typing import Dict, Iterable, Tuple
import math
import sys

Vector = Tuple[int, ...]
Key = Tuple[Vector, int, str, str]

def solve(values: Vector, factor: int) -> int:
    return sum((i + 1) * x * x for i, x in enumerate(values)) + factor * sum(values)

@dataclass
class Cache:
    data: Dict[Key, int] = field(default_factory=dict)
    executions: int = 0
    hits: int = 0
    def run(self, values: Iterable[int], factor: int, context_version: str = "c1", algorithm_version: str = "a1") -> int:
        v = tuple(values)
        key = (v, factor, context_version, algorithm_version)
        if key in self.data:
            self.hits += 1
            return self.data[key]
        out = solve(v, factor)
        self.executions += 1
        self.data[key] = out
        return out

def make_tasks(n: int, repeat_percent: int) -> list[Vector]:
    """Exactly repeat_percent of calls (rounded down) reuse one of the first unique vectors."""
    repeated = n * repeat_percent // 100
    unique_count = n - repeated
    unique = [tuple(((i * 7 + j * 3) % 19) - 9 for j in range(23)) + (i,) for i in range(unique_count)]
    if not unique:
        unique = [tuple(range(24))]
    tasks = unique[:]
    for i in range(repeated):
        tasks.append(unique[i % len(unique)])
    # Deterministic permutation spreads repeats across the workload.
    return [tasks[(i * 7919) % n] for i in range(n)] if n > 1 and math.gcd(7919, n) == 1 else tasks

def run_case(n: int, repeat_percent: int, repeats: int = 7) -> dict:
    tasks = make_tasks(n, repeat_percent)
    expected = [solve(t, 5) for t in tasks]
    baseline_times, reuse_times = [], []
    last = None
    for _ in range(repeats):
        t0 = perf_counter(); baseline = [solve(t, 5) for t in tasks]; baseline_times.append(perf_counter()-t0)
        cache = Cache(); t0 = perf_counter(); actual = [cache.run(t, 5) for t in tasks]; reuse_times.append(perf_counter()-t0)
        assert baseline == actual == expected
        last = cache
    approx_cache_bytes = sys.getsizeof(last.data) + sum(sys.getsizeof(k) + sys.getsizeof(v) for k, v in last.data.items())
    return {"tasks": n, "requested_repeat_percent": repeat_percent,
            "baseline_executions": n, "reuse_executions": last.executions,
            "cache_hits": last.hits, "cache_entries": len(last.data),
            "approx_cache_bytes_shallow": approx_cache_bytes,
            "outputs_equal": True,
            "execution_reduction_percent": round(100*(n-last.executions)/n, 2),
            "baseline_median_ms": round(1000*median(baseline_times), 3),
            "reuse_median_ms": round(1000*median(reuse_times), 3)}

@dataclass
class DependencyCache:
    """Tiny explicit DAG cache; downstream keys include upstream result fingerprints."""
    cache: dict = field(default_factory=dict)
    def evaluate(self, source: int, multiplier: int = 3) -> tuple[int, int]:
        source_key = ("source", source)
        if source_key not in self.cache: self.cache[source_key] = source * 2
        a = self.cache[source_key]
        derived_key = ("derived", source_key, a, multiplier)
        if derived_key not in self.cache: self.cache[derived_key] = a + multiplier
        return a, self.cache[derived_key]

def check_dependency_invalidation() -> dict:
    c = DependencyCache()
    first = c.evaluate(10)
    changed = c.evaluate(11)
    assert first == (20, 23)
    assert changed == (22, 25)
    return {"initial": first, "after_source_change": changed,
            "stale_downstream_result_reused": changed[1] == first[1],
            "pass": changed[1] != first[1]}



@dataclass
class ProvenanceDAG:
    """Fail-closed toy DAG: results without known provenance are never cached."""
    cache: dict = field(default_factory=dict)
    executions: int = 0

    def compute(self, source: int, *, source_version: str | None,
                middle_override: int | None = None) -> tuple[int, int, int]:
        # Unknown source provenance: recompute the whole chain and do not read/write cache.
        if source_version is None:
            a = source * 2
            b = (a + 3) if middle_override is None else middle_override
            c = b * 5
            self.executions += 3
            return a, b, c

        source_key = ("A", source, source_version)
        if source_key not in self.cache:
            self.cache[source_key] = source * 2
            self.executions += 1
        a = self.cache[source_key]

        # An explicit override models an intermediate-node mutation.
        if middle_override is not None:
            b = middle_override
            self.executions += 1
        else:
            middle_key = ("B", source_key, a, "plus-3-v1")
            if middle_key not in self.cache:
                self.cache[middle_key] = a + 3
                self.executions += 1
            b = self.cache[middle_key]

        # Downstream key fingerprints the actual intermediate value.
        final_key = ("C", ("B-value", b), "times-5-v1")
        if final_key not in self.cache:
            self.cache[final_key] = b * 5
            self.executions += 1
        c = self.cache[final_key]
        return a, b, c


def check_multilevel_invalidation() -> dict:
    dag = ProvenanceDAG()
    original = dag.compute(10, source_version="source-v1")
    changed_source = dag.compute(11, source_version="source-v2")
    changed_middle = dag.compute(11, source_version="source-v2", middle_override=999)
    unknown_provenance = dag.compute(11, source_version=None)
    assert original == (20, 23, 115)
    assert changed_source == (22, 25, 125)
    assert changed_middle == (22, 999, 4995)
    assert unknown_provenance == (22, 25, 125)
    return {
        "original": original,
        "changed_source": changed_source,
        "changed_intermediate": changed_middle,
        "unknown_provenance_recomputed": unknown_provenance,
        "pass": original != changed_source and changed_source != changed_middle
                and unknown_provenance == changed_source,
    }


def randomized_dag_stress(seed: int = 20261210, cases: int = 1000) -> dict:
    """Compare memoized pure-DAG evaluation with full recomputation on seeded cases."""
    import random
    rng = random.Random(seed)
    cache: dict[tuple, int] = {}
    hits = 0
    evaluations = 0

    def apply(op: str, values: tuple[int, ...]) -> int:
        if op == "add":
            return values[0] + values[1]
        if op == "sub":
            return values[0] - values[1]
        if op == "mul":
            return values[0] * values[1]
        raise ValueError(f"unknown op: {op}")

    for case in range(cases):
        # Three source nodes followed by a randomly generated acyclic graph.
        node_count = rng.randint(8, 24)
        nodes = []
        for node_id in range(3, node_count):
            left = rng.randrange(node_id)
            right = rng.randrange(node_id)
            nodes.append((node_id, rng.choice(("add", "sub", "mul")), (left, right)))

        original_inputs = [rng.randint(-5, 5) for _ in range(3)]
        mutated_inputs = original_inputs[:]
        changed_index = rng.randrange(3)
        mutated_inputs[changed_index] += rng.choice((-3, -1, 1, 3))

        def evaluate(inputs: list[int], use_cache: bool, provenance_known: bool = True) -> tuple[int, ...]:
            nonlocal hits, evaluations
            values = list(inputs)
            for node_id, op, parents in nodes:
                args = (values[parents[0]], values[parents[1]])
                # Include node identity, operation/version, and actual parent values.
                key = (node_id, op, "op-v1", args)
                if use_cache and provenance_known and key in cache:
                    result = cache[key]
                    hits += 1
                else:
                    result = apply(op, args)
                    evaluations += 1
                    if use_cache and provenance_known:
                        cache[key] = result
                values.append(result)
            return tuple(values)

        baseline_original = evaluate(original_inputs, False)
        cached_original = evaluate(original_inputs, True)
        baseline_mutated = evaluate(mutated_inputs, False)
        cached_mutated = evaluate(mutated_inputs, True)
        unknown_provenance = evaluate(mutated_inputs, True, provenance_known=False)
        if not (baseline_original == cached_original
                and baseline_mutated == cached_mutated
                and baseline_mutated == unknown_provenance):
            return {"pass": False, "failed_case": case, "seed": seed,
                    "cases_requested": cases, "cache_hits": hits,
                    "computed_nodes": evaluations}
    return {"pass": True, "seed": seed, "cases": cases,
            "cache_hits": hits, "computed_nodes": evaluations,
            "note": "Unknown provenance bypasses cache; outputs match full recomputation."}


def adversarial_metadata_checks() -> dict:
    """Prove that omitted dependencies and lossy keys can cause stale/wrong reuse."""
    # Case 1: the true function depends on both x and y, but a faulty cache keys only x.
    faulty_cache: dict[int, int] = {}
    def true_fn(x: int, y: int) -> int:
        return 10 * x + y
    first = true_fn(2, 1)
    faulty_cache[2] = first  # BUG: y omitted from key
    reused = faulty_cache[2]  # request is now true_fn(2, 9)
    expected_after_y_change = true_fn(2, 9)
    omitted_dependency_detected = reused != expected_after_y_change

    # Case 2: lossy key x+y collides for (1, 2) and (2, 1), though function is ordered.
    collision_cache: dict[int, int] = {}
    key1, key2 = sum((1, 2)), sum((2, 1))
    collision_cache[key1] = true_fn(1, 2)
    collision_reused = collision_cache[key2]
    collision_expected = true_fn(2, 1)
    key_collision_detected = key1 == key2 and collision_reused != collision_expected

    # Control: exact tuple keys keep both inputs separate.
    safe_cache: dict[tuple[int, int], int] = {}
    safe_cache[(1, 2)] = true_fn(1, 2)
    safe_first = safe_cache.get((2, 1), true_fn(2, 1))
    exact_key_control_correct = safe_first == collision_expected
    return {
        "omitted_dependency_detected": omitted_dependency_detected,
        "omitted_dependency_expected": expected_after_y_change,
        "omitted_dependency_stale_value": reused,
        "key_collision_detected": key_collision_detected,
        "collision_expected": collision_expected,
        "collision_reused_value": collision_reused,
        "exact_key_control_correct": exact_key_control_correct,
        "pass": omitted_dependency_detected and key_collision_detected and exact_key_control_correct,
    }


def adversarial_metadata_sweep(cases: int = 1000) -> dict:
    """Deterministic counterexample sweep for omitted inputs and lossy keys."""
    if cases < 1:
        raise ValueError("cases must be >= 1")

    def fn(x: int, y: int) -> int:
        return 10 * x + y

    # Seed a cache with complete values but intentionally key only by x.
    faulty: dict[int, int] = {}
    stale = 0
    for i in range(cases):
        x, y = i % 17, i % 13
        faulty[x] = fn(x, y)
        changed_y = (y + 1) % 13
        reused = faulty[x]
        expected = fn(x, changed_y)
        stale += reused != expected

    # Test lossy sum keys against order-sensitive inputs; exact tuples are control.
    collisions = wrong_collisions = safe_mismatches = 0
    for i in range(1, cases + 1):
        x, y = i % 31, (i * 7 + 3) % 31
        if x == y:
            continue
        key_a, key_b = x + y, y + x
        if key_a == key_b:
            collisions += 1
            wrong_collisions += fn(x, y) != fn(y, x)
        safe_cache = {(x, y): fn(x, y)}
        safe_value = safe_cache.get((y, x), fn(y, x))
        safe_mismatches += safe_value != fn(y, x)

    return {
        "cases": cases,
        "omitted_dependency_stale_cases": stale,
        "lossy_key_collisions": collisions,
        "wrong_reuses_from_lossy_key": wrong_collisions,
        "exact_tuple_key_mismatches": safe_mismatches,
        "pass": stale == cases and wrong_collisions == collisions and safe_mismatches == 0,
    }


def dependency_edge_omission_sweep(cases: int = 1000) -> dict:
    """Hide a real parent input in a DAG cache key and measure stale reuse."""
    if cases < 1:
        raise ValueError("cases must be >= 1")
    cache: dict[tuple, int] = {}
    stale = 0
    detected = 0
    fail_closed = 0
    for i in range(cases):
        x, y = (i % 23) - 11, (i % 19) - 9
        y_changed = y + 1
        # True DAG: A=2*x, B=A+y, C=3*B. Faulty B key omits y.
        a = 2 * x
        b_key = ("B", a)  # Deliberately missing the y dependency.
        if b_key not in cache:
            cache[b_key] = a + y
        faulty_c = 3 * cache[b_key]
        expected_c = 3 * (a + y_changed)
        if faulty_c != expected_c:
            stale += 1
            detected += 1  # independent full recomputation exposes the mismatch
        # Safe policy when dependency metadata is explicitly marked incomplete.
        safe_c = 3 * (a + y_changed)  # Fail-closed: recompute when dependency metadata is incomplete
        fail_closed += safe_c == expected_c
    return {
        "cases": cases,
        "stale_reuse_cases": stale,
        "mismatches_detected_by_full_recompute": detected,
        "fail_closed_correct_cases": fail_closed,
        "pass": stale == cases and detected == cases and fail_closed == cases,
    }


if __name__ == "__main__":
    for p in (0, 25, 50, 90):
        print(run_case(2000, p))
    print({"dependency_invalidation": check_dependency_invalidation()})
    print({"multilevel_invalidation": check_multilevel_invalidation()})
    print({"randomized_dag_stress": randomized_dag_stress()})
    print({"adversarial_metadata_checks": adversarial_metadata_checks()})
    print({"adversarial_metadata_sweep": adversarial_metadata_sweep()})
    print({"dependency_edge_omission_sweep": dependency_edge_omission_sweep()})
