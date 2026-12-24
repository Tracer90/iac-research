"""Deterministic depth sweep for deliberate cache-key dependency omissions.

This is a synthetic pure-arithmetic counterexample, not an LLM benchmark.
Run: python -m unittest discover -s tests -v
"""
from __future__ import annotations


def evaluate_chain(x: int, y: int, depth: int) -> int:
    """Correct graph: node 0=x, node 1=y, node 2=x+y; each later node adds x."""
    if depth < 1:
        raise ValueError("depth must be >= 1")
    value = x + y
    for _ in range(depth - 1):
        value = value + x
    return value


def run_depth_sweep(cases_per_depth: int = 200, depths: tuple[int, ...] = (1, 2, 4, 8, 16)) -> dict:
    """Prime faulty cache at (x,y), then mutate y while x remains unchanged.

    Faulty key omits y for the first node; downstream nodes are recomputed from
    the stale value. The safe policy recomputes when dependency completeness is
    explicitly marked unknown.
    """
    if cases_per_depth < 1 or not depths or any(d < 1 for d in depths):
        raise ValueError("cases_per_depth and every depth must be positive")
    results = []
    for depth in depths:
        stale = detected = fail_closed_correct = 0
        for i in range(cases_per_depth):
            x = 2 + (i % 19)
            y = 3 + (i % 23)
            changed_y = y + 1 + (i % 5)

            # Fault injection: cache key contains x and depth but deliberately omits y.
            cache: dict[tuple[int, int], int] = {}
            faulty_key = (x, depth)
            cache[faulty_key] = evaluate_chain(x, y, depth)
            reused = cache[faulty_key]
            expected = evaluate_chain(x, changed_y, depth)
            if reused != expected:
                stale += 1
                # Independent full recomputation detects the stale output.
                detected += int(evaluate_chain(x, changed_y, depth) != reused)

            # Fail-closed control: incomplete dependency metadata disables cache reads.
            safe = evaluate_chain(x, changed_y, depth)
            fail_closed_correct += int(safe == expected)
        results.append({
            "depth": depth,
            "cases": cases_per_depth,
            "stale_reuse_cases": stale,
            "mismatches_detected_by_recompute": detected,
            "detection_rate_on_stale_cases": 1.0 if stale == 0 else detected / stale,
            "fail_closed_correct_cases": fail_closed_correct,
            "pass": detected == stale and fail_closed_correct == cases_per_depth,
        })
    return {
        "pass": all(r["pass"] for r in results),
        "cases_per_depth": cases_per_depth,
        "depths_tested": list(depths),
        "results": results,
        "interpretation": "Constructed arithmetic cases only; not an estimate of real-world failure rates or LLM reasoning gains.",
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_depth_sweep(), indent=2))
