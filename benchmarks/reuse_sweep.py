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

if __name__ == "__main__":
    for p in (0, 25, 50, 90):
        print(run_case(2000, p))
    print({"dependency_invalidation": check_dependency_invalidation()})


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
