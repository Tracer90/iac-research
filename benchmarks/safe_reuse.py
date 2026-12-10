"""Deterministic safe-reuse microbenchmark for Shroomy/IAC.

Run: python -m unittest discover -s tests -v
     python benchmarks/safe_reuse.py

This is a toy benchmark, not evidence about LLM reasoning performance.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from time import perf_counter
from typing import Dict, Iterable, Tuple

Vector = Tuple[int, ...]
CacheKey = Tuple[Vector, int, str, str]


def solve_subproblem(values: Vector, context_factor: int) -> int:
    """A deterministic workload whose result depends on both input and context."""
    weighted_squares = sum((i + 1) * value * value for i, value in enumerate(values))
    return weighted_squares + context_factor * sum(values)


@dataclass
class SafeReuse:
    cache: Dict[CacheKey, int] = field(default_factory=dict)
    executions: int = 0
    hits: int = 0

    def solve(
        self,
        values: Iterable[int],
        *,
        context_factor: int,
        context_version: str,
        algorithm_version: str,
    ) -> int:
        normalized = tuple(values)
        # Exact immutable input + actual context value + context version + algorithm version.
        key: CacheKey = (normalized, context_factor, context_version, algorithm_version)
        if key in self.cache:
            self.hits += 1
            return self.cache[key]
        result = solve_subproblem(normalized, context_factor)
        self.executions += 1
        self.cache[key] = result
        return result


def baseline(tasks: Iterable[Vector], context_factor: int) -> tuple[list[int], int]:
    outputs = []
    executions = 0
    for task in tasks:
        outputs.append(solve_subproblem(task, context_factor))
        executions += 1
    return outputs, executions


def run_benchmark() -> dict[str, float | int | bool]:
    # Repeated inputs plus near-matches to ensure exact-key behavior.
    base = tuple((i % 7) - 3 for i in range(32))
    tasks = [base if i % 4 else base[:-1] + (base[-1] + 1,) for i in range(1200)]
    context_factor = 3

    start = perf_counter()
    expected, baseline_executions = baseline(tasks, context_factor)
    baseline_seconds = perf_counter() - start

    reuse = SafeReuse()
    start = perf_counter()
    actual = [
        reuse.solve(
            task,
            context_factor=context_factor,
            context_version="context-v1",
            algorithm_version="algorithm-v1",
        )
        for task in tasks
    ]
    reuse_seconds = perf_counter() - start

    result = {
        "outputs_equal": actual == expected,
        "task_count": len(tasks),
        "baseline_subproblem_executions": baseline_executions,
        "reuse_subproblem_executions": reuse.executions,
        "cache_hits": reuse.hits,
        "cache_entries": len(reuse.cache),
        "baseline_seconds": round(baseline_seconds, 6),
        "reuse_seconds": round(reuse_seconds, 6),
        "execution_reduction_percent": round(
            100 * (baseline_executions - reuse.executions) / baseline_executions, 2
        ),
    }
    return result


if __name__ == "__main__":
    result = run_benchmark()
    for key, value in result.items():
        print(f"{key}: {value}")
    if not result["outputs_equal"]:
        raise SystemExit("FAIL: cached outputs differ from baseline")
    print("PASS: output equivalence")
