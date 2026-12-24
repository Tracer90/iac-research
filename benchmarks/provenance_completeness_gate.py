"""Test a provenance-completeness gate before reusing cached results.

Synthetic deterministic arithmetic only. This does not model semantic dependency discovery.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Observation:
    x: int
    y: int
    declared_dependencies: tuple[str, ...]
    completeness_status: str


def task(x: int, y: int) -> int:
    return 10 * x + y


def _key(obs: Observation) -> tuple:
    values = {"x": obs.x, "y": obs.y}
    return tuple((name, values[name]) for name in obs.declared_dependencies)


def run_pair(first: Observation, second: Observation, *, policy: str) -> dict:
    """Prime on first observation, then evaluate second after a possible input change."""
    cache: dict[tuple, int] = {}
    executions = hits = 0

    def evaluate(obs: Observation) -> int:
        nonlocal executions, hits
        # The conservative policy permits reuse only when dependency completeness
        # is independently certified. UNKNOWN/INCOMPLETE/UNVERIFIED fail closed.
        allowed = (
            policy == "trust_claim"
            or (policy == "verified_only" and obs.completeness_status == "VERIFIED_COMPLETE")
        )
        key = _key(obs)
        if allowed and key in cache:
            hits += 1
            return cache[key]
        value = task(obs.x, obs.y)
        executions += 1
        if allowed:
            cache[key] = value
        return value

    evaluate(first)
    actual = evaluate(second)
    expected = task(second.x, second.y)
    return {
        "policy": policy,
        "actual": actual,
        "expected": expected,
        "wrong": actual != expected,
        "executions": executions,
        "cache_hits": hits,
    }


def provenance_gate_sweep(cases: int = 1000) -> dict:
    if cases < 1:
        raise ValueError("cases must be >= 1")
    statuses = ("VERIFIED_COMPLETE", "UNKNOWN", "INCOMPLETE", "UNVERIFIED_CLAIM")
    results = {
        status: {
            "trust_claim": {"wrong": 0, "hits": 0, "executions": 0},
            "verified_only": {"wrong": 0, "hits": 0, "executions": 0},
        }
        for status in statuses
    }
    # Deterministic, balanced cases: x stays constant while y changes.
    for i in range(cases):
        x = i % 11
        y1 = (i * 3) % 17
        for status in statuses:
            y2 = y1 if status == "VERIFIED_COMPLETE" else y1 + 1
            # VERIFIED_COMPLETE means both actual dependencies are declared.
            # Other statuses are deliberately assigned an incomplete x-only key
            # to ensure the gate refuses to trust unverified metadata.
            deps = ("x", "y") if status == "VERIFIED_COMPLETE" else ("x",)
            first = Observation(x, y1, deps, status)
            second = Observation(x, y2, deps, status)
            for policy in ("trust_claim", "verified_only"):
                outcome = run_pair(first, second, policy=policy)
                row = results[status][policy]
                row["wrong"] += int(outcome["wrong"])
                row["hits"] += outcome["cache_hits"]
                row["executions"] += outcome["executions"]

    # Explicit adversarial control: a false completeness attestation is not
    # detectable by a gate that blindly trusts the attestation.
    false_first = Observation(4, 1, ("x",), "VERIFIED_COMPLETE")
    false_second = Observation(4, 9, ("x",), "VERIFIED_COMPLETE")
    false_attestation = run_pair(false_first, false_second, policy="verified_only")
    return {
        "pass": (
            results["VERIFIED_COMPLETE"]["verified_only"]["wrong"] == 0
            and results["UNKNOWN"]["verified_only"]["wrong"] == 0
            and results["INCOMPLETE"]["verified_only"]["wrong"] == 0
            and results["UNVERIFIED_CLAIM"]["verified_only"]["wrong"] == 0
            and results["UNKNOWN"]["verified_only"]["hits"] == 0
            and results["INCOMPLETE"]["verified_only"]["hits"] == 0
            and false_attestation["wrong"]
        ),
        "cases_per_status": cases,
        "results": results,
        "false_attestation_control": false_attestation,
        "interpretation": (
            "Synthetic arithmetic only. A conservative gate prevents reuse when provenance "
            "is unknown or incomplete, but cannot repair a false completeness certificate."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(provenance_gate_sweep(), indent=2))
