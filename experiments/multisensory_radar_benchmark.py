#!/usr/bin/env python3
"""Deterministic, dependency-free synthetic benchmark for the IAC anomaly-radar hypothesis.

This is a toy benchmark, not evidence about real sensors or LLM reasoning.
Run: python experiments/multisensory_radar_benchmark.py --seeds 200 --json
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
from dataclasses import asdict, dataclass
from typing import Optional

CHANNELS = 4
PROBE_BUDGET = 1
FAMILIES = (
    "normal",
    "normal_but_unusual",
    "single_spike",
    "slow_drift",
    "cross_channel_conflict",
    "missing_signal",
    "sensor_corruption",
    "aggregate_cancellation",
    "contextual_hidden",
)


@dataclass(frozen=True)
class Case:
    case_id: str
    family: str
    values: tuple[Optional[float], ...]
    history: tuple[tuple[Optional[float], ...], ...]
    qualities: tuple[float, ...]
    truth: bool
    probe_value: Optional[float] = 0.0


def make_case(rng: random.Random, seed: int, family: str, index: int) -> Case:
    values: list[Optional[float]] = [rng.gauss(0, 0.22) for _ in range(CHANNELS)]
    history = [[rng.gauss(0, 0.18) for _ in range(CHANNELS)] for _ in range(5)]
    qualities = [1.0] * CHANNELS
    truth = family not in {"normal", "normal_but_unusual"}
    probe_value: Optional[float] = 0.0

    if family == "single_spike":
        values[index % CHANNELS] += rng.choice((-1, 1)) * 3.2
    elif family == "slow_drift":
        ch = index % CHANNELS
        for t, row in enumerate(history):
            row[ch] += (t + 1) * 0.48
        values[ch] += 3.0
    elif family == "cross_channel_conflict":
        values[0], values[1] = 3.0, -3.0
    elif family == "missing_signal":
        values[index % CHANNELS] = None
    elif family == "sensor_corruption":
        ch = index % CHANNELS
        values[ch] = rng.choice((-1, 1)) * 4.5
        qualities[ch] = 0.05
    elif family == "aggregate_cancellation":
        values = [3.0, -3.0, 0.08, -0.08]
    elif family == "normal_but_unusual":
        # The probe response is unusual but the case is not anomalous.
        probe_value = 3.0
    elif family == "contextual_hidden":
        # The anomaly is not observable initially; the probe returns a measurement.
        probe_value = 3.0
    return Case(f"{seed}:{family}:{index}", family, tuple(values),
                tuple(tuple(row) for row in history), tuple(qualities), truth, probe_value)


def generate_cases(seeds: int) -> list[Case]:
    cases: list[Case] = []
    for seed in range(seeds):
        rng = random.Random(seed)
        for family in FAMILIES:
            cases.append(make_case(rng, seed, family, seed))
    return cases


def observed(values: tuple[Optional[float], ...]) -> list[float]:
    return [v for v in values if v is not None]


def detect_a(case: Case) -> bool:
    """A: lossy aggregate magnitude score; missing values are silently skipped."""
    vals = observed(case.values)
    return bool(vals) and abs(sum(vals) / len(vals)) > 1.15


def detect_b(case: Case) -> bool:
    """B: preserve channel extremes, missingness, quality, and temporal drift."""
    if any(v is None for v in case.values):
        return True
    if any(q < 0.2 for q in case.qualities):
        return True
    vals = [float(v) for v in case.values if v is not None]
    if max((abs(v) for v in vals), default=0.0) > 2.0:
        return True
    if max(vals, default=0.0) - min(vals, default=0.0) > 4.0:
        return True
    for ch in range(CHANNELS):
        seq = [row[ch] for row in case.history] + [case.values[ch]]
        clean = [float(v) for v in seq if v is not None]
        if len(clean) >= 4 and abs(clean[-1] - clean[0]) > 2.2:
            return True
    return False


def detect_c(case: Case) -> tuple[bool, int]:
    """C: B plus one simulated measurement; detector sees the response, not the label."""
    initial = detect_b(case)
    probes = 0
    if not initial and PROBE_BUDGET > 0:
        probes = 1
        response = case.probe_value
        return (response is not None and abs(response) > 2.0), probes
    return initial, probes


def metrics(cases: list[Case], detector) -> dict:
    tp = fp = tn = fn = 0
    by_family: dict[str, dict[str, int]] = {}
    probe_total = 0
    for case in cases:
        result = detector(case)
        if isinstance(result, tuple):
            pred, probes = result
            probe_total += probes
        else:
            pred = result
        slot = by_family.setdefault(case.family, {"n": 0, "correct": 0, "misses": 0, "false_alarms": 0})
        slot["n"] += 1
        slot["correct"] += int(pred == case.truth)
        slot["misses"] += int(case.truth and not pred)
        slot["false_alarms"] += int(not case.truth and pred)
        if pred and case.truth: tp += 1
        elif pred and not case.truth: fp += 1
        elif not pred and not case.truth: tn += 1
        else: fn += 1
    n = len(cases)
    return {
        "cases": n,
        "accuracy": round((tp + tn) / n, 4) if n else 0,
        "recall": round(tp / (tp + fn), 4) if tp + fn else None,
        "false_alarm_rate": round(fp / (fp + tn), 4) if fp + tn else None,
        "misses": fn,
        "false_alarms": fp,
        "probe_count": probe_total,
        "probe_budget_per_case": PROBE_BUDGET if detector is detect_c else 0,
        "by_family": by_family,
    }


def run(seeds: int) -> dict:
    cases = generate_cases(seeds)
    # Same deterministic cases are used by all three conditions.
    return {
        "status": "synthetic_only",
        "seed_count": seeds,
        "families": list(FAMILIES),
        "case_count": len(cases),
        "conditions": {
            "A_aggregate": metrics(cases, detect_a),
            "B_multichannel": metrics(cases, detect_b),
            "C_bounded_active_probe": metrics(cases, detect_c),
        },
        "limitations": [
            "Hand-designed detectors and generated cases; not real-world prevalence.",
            "Thresholds are illustrative and not tuned on held-out data.",
            "The active probe only models one explicitly hidden anomaly family.",
            "No claims about LLM reasoning or physical sensor performance.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, default=200)
    parser.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = parser.parse_args()
    if args.seeds < 1:
        parser.error("--seeds must be >= 1")
    result = run(args.seeds)
    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"Status: {result['status']}; cases: {result['case_count']}; seeds: {args.seeds}")
        for name, row in result["conditions"].items():
            print(f"{name}: accuracy={row['accuracy']:.3f}, recall={row['recall']:.3f}, "
                  f"false_alarm_rate={row['false_alarm_rate']:.3f}, misses={row['misses']}, "
                  f"probes={row['probe_count']}")
        print("Interpret only as a deterministic toy benchmark; see limitations in JSON output.")


if __name__ == "__main__":
    main()
