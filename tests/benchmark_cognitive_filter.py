"""Deterministic repeated-call smoke benchmark for the packaged Cognitive Filter.

This measures local execution behavior and checks a small contract matrix. It is
not a factual-accuracy benchmark and does not imply external verification.
"""
from __future__ import annotations

import json
import os
import statistics
import sys
import time
from pathlib import Path

EXTRACTED = Path(__file__).resolve().parents[1] / ".audit" / "extracted"
sys.path.insert(0, str(EXTRACTED))

import skills  # noqa: E402

CASES = (
    ("factual_claim_without_evidence", "Water freezes at 0 degrees Celsius at standard atmospheric pressure.", "UNVERIFIED"),
    ("false_claim_without_evidence", "The Moon is made entirely of cheese.", "UNVERIFIED"),
    ("subjective_preference", "I prefer the color blue.", "UNVERIFIED"),
    ("project_metaphor", "Synchronization is life.", "UNVERIFIED"),
    ("explicit_uncertainty", "I do not know whether this claim is true.", "UNVERIFIED"),
    ("empty_input", "", "UNVERIFIED"),
    ("direct_logical_contradiction", "Это утверждение не является истинным и является истинным.", "FALSIFIED"),
)


def percentile(values: list[int], fraction: float) -> float:
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, int((len(ordered) - 1) * fraction + 0.999999)))
    return ordered[index] / 1_000_000


def main() -> int:
    repeats = int(os.environ.get("IAC_BENCH_REPEATS", "500"))
    if repeats < 1:
        raise SystemExit("IAC_BENCH_REPEATS must be >= 1")

    tool = skills.REGISTRY.get("negative_check")
    if tool is None:
        raise SystemExit("FAIL: negative_check is not registered")

    # Warm up the interpreter separately; do not include warmups in measured results.
    for _, statement, _ in CASES:
        json.loads(tool(statement))

    latencies_ns: list[int] = []
    observed: dict[str, dict[str, int]] = {}
    failures: list[dict[str, str]] = []
    for case_name, statement, expected in CASES:
        counts: dict[str, int] = {}
        for _ in range(repeats):
            start = time.perf_counter_ns()
            result = json.loads(tool(statement))
            latencies_ns.append(time.perf_counter_ns() - start)
            verdict = str(result.get("verdict", "MISSING"))
            counts[verdict] = counts.get(verdict, 0) + 1
            if verdict != expected:
                failures.append({"case": case_name, "expected": expected, "actual": verdict})
        observed[case_name] = counts

    total = len(latencies_ns)
    elapsed_s = sum(latencies_ns) / 1_000_000_000
    report = {
        "benchmark": "cognitive_filter_repeated_call_smoke",
        "scope": "synthetic contract + local execution latency; not factual accuracy",
        "python": sys.version.split()[0],
        "cases": len(CASES),
        "repeats_per_case": repeats,
        "total_calls": total,
        "contract_pass": not failures,
        "contract_failures": failures[:20],
        "verdict_counts_by_case": observed,
        "latency_ms": {
            "mean": round(statistics.fmean(latencies_ns) / 1_000_000, 4),
            "p50": round(percentile(latencies_ns, 0.50), 4),
            "p95": round(percentile(latencies_ns, 0.95), 4),
            "p99": round(percentile(latencies_ns, 0.99), 4),
            "max": round(max(latencies_ns) / 1_000_000, 4),
        },
        "throughput_calls_per_second": round(total / max(elapsed_s, 1e-9), 2),
        "limitations": [
            "synthetic inputs only",
            "no independent fact verifier is called",
            "latency is local runner-specific",
            "does not measure concurrency, memory growth, or sustained production load",
        ],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
