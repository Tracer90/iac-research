"""Visible abstention/triage policy for the synthetic radar benchmark.

This module deliberately does not convert ambiguous probe responses into either
"normal" or "confirmed anomaly". "review" is a visible third outcome.
Synthetic only; it is not a calibrated real-world detector.
"""
from __future__ import annotations

from dataclasses import replace
from typing import Optional

from experiments.multisensory_radar_benchmark import Case, PROBE_BUDGET, detect_b, generate_cases


def triage(case: Case) -> tuple[str, int]:
    """Return one of signal, review, no_anomaly, undetermined plus probes used."""
    if detect_b(case):
        return "signal", 0

    probes = 0
    if PROBE_BUDGET > 0:
        probes = 1
        response: Optional[float] = case.probe_value
        if response is None:
            return "undetermined", probes
        if abs(response) > 2.0:
            # A large response is not enough to distinguish hidden anomaly
            # from a normal-but-unusual case. Keep it visible for review.
            return "review", probes
        return "no_anomaly", probes

    return "undetermined", probes


def evaluate(cases: list[Case]) -> dict:
    """Report confirmed signals, visible reviews, false signals, and misses."""
    counts = {
        "cases": len(cases),
        "confirmed_signals": 0,
        "reviews": 0,
        "no_anomaly": 0,
        "undetermined": 0,
        "true_anomaly_signals": 0,
        "normal_false_signals": 0,
        "anomalies_visible_as_signal_or_review": 0,
        "anomalies_not_flagged": 0,
        "normal_cases_sent_to_review": 0,
        "probe_count": 0,
    }
    by_family: dict[str, dict[str, int]] = {}
    for case in cases:
        status, probes = triage(case)
        counts["probe_count"] += probes
        counts[{"signal": "confirmed_signals", "review": "reviews",
                "no_anomaly": "no_anomaly", "undetermined": "undetermined"}[status]] += 1
        slot = by_family.setdefault(case.family, {
            "n": 0, "signal": 0, "review": 0, "no_anomaly": 0, "undetermined": 0
        })
        slot["n"] += 1
        slot[status] += 1
        if case.truth and status in {"signal", "review"}:
            counts["anomalies_visible_as_signal_or_review"] += 1
        if case.truth and status not in {"signal", "review"}:
            counts["anomalies_not_flagged"] += 1
        if case.truth and status == "signal":
            counts["true_anomaly_signals"] += 1
        if not case.truth and status == "signal":
            counts["normal_false_signals"] += 1
        if not case.truth and status == "review":
            counts["normal_cases_sent_to_review"] += 1

    normal_count = sum(not c.truth for c in cases)
    anomaly_count = sum(c.truth for c in cases)
    counts["normal_false_signal_rate"] = (
        round(counts["normal_false_signals"] / normal_count, 4) if normal_count else None
    )
    counts["anomaly_visible_rate"] = (
        round(counts["anomalies_visible_as_signal_or_review"] / anomaly_count, 4)
        if anomaly_count else None
    )
    counts["review_rate"] = round(counts["reviews"] / len(cases), 4) if cases else None
    counts["by_family"] = by_family
    counts["status"] = "synthetic_only"
    counts["interpretation"] = (
        "Review is a visible unresolved state, not a confirmed anomaly and not a clean bill of health."
    )
    return counts


def run(seeds: int = 20) -> dict:
    return evaluate(generate_cases(seeds))
