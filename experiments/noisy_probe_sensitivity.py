"""Deterministic noise-sensitivity sweep for the visible-abstention policy.

All results are synthetic. Sigma values are declared in code before evaluation;
they are not selected from a search for the best score. This is a sensitivity
analysis, not a held-out real-world validation.
"""
from __future__ import annotations

import random
from dataclasses import replace

from experiments.abstention_policy import triage
from experiments.multisensory_radar_benchmark import Case, generate_cases

# Predeclared noise levels; keep fixed for this run rather than tuning to outcomes.
NOISE_SIGMAS = (0.0, 0.25, 0.5, 1.0, 1.5)


def noisy_case(case: Case, sigma: float) -> Case:
    """Apply deterministic zero-mean Gaussian noise to the probe measurement."""
    if sigma < 0:
        raise ValueError("sigma must be >= 0")
    if case.probe_value is None:
        return case
    # Stable per-case RNG avoids depending on iteration order.
    seed_text = f"{case.case_id}|sigma={sigma:.3f}"
    seed = sum((i + 1) * ord(ch) for i, ch in enumerate(seed_text))
    rng = random.Random(seed)
    return replace(case, probe_value=case.probe_value + rng.gauss(0.0, sigma))


def evaluate_noise(cases: list[Case], sigma: float) -> dict:
    counts = {
        "cases": len(cases), "signals": 0, "reviews": 0, "no_anomaly": 0,
        "undetermined": 0, "false_confirmed_signals": 0,
        "anomalies_visible": 0, "anomalies_not_flagged": 0,
        "normal_cases_sent_to_review": 0, "probes": 0,
    }
    for original in cases:
        case = noisy_case(original, sigma)
        status, probes = triage(case)
        counts["probes"] += probes
        counts[{"signal": "signals", "review": "reviews",
                "no_anomaly": "no_anomaly", "undetermined": "undetermined"}[status]] += 1
        if original.truth and status in {"signal", "review"}:
            counts["anomalies_visible"] += 1
        if original.truth and status not in {"signal", "review"}:
            counts["anomalies_not_flagged"] += 1
        if not original.truth and status == "signal":
            counts["false_confirmed_signals"] += 1
        if not original.truth and status == "review":
            counts["normal_cases_sent_to_review"] += 1

    anomalies = sum(c.truth for c in cases)
    normals = len(cases) - anomalies
    counts["anomaly_visible_rate"] = round(counts["anomalies_visible"] / anomalies, 4) if anomalies else None
    counts["false_confirmed_signal_rate"] = round(counts["false_confirmed_signals"] / normals, 4) if normals else None
    counts["review_rate"] = round(counts["reviews"] / len(cases), 4) if cases else None
    counts["noise_sigma"] = sigma
    counts["status"] = "synthetic_sensitivity_only"
    return counts


def run(seeds: int = 200) -> dict:
    if seeds < 1:
        raise ValueError("seeds must be >= 1")
    cases = generate_cases(seeds)
    return {
        "status": "synthetic_sensitivity_only",
        "seed_count": seeds,
        "case_count": len(cases),
        "predeclared_noise_sigmas": list(NOISE_SIGMAS),
        "results": [evaluate_noise(cases, sigma) for sigma in NOISE_SIGMAS],
        "limitations": [
            "Noise is an artificial Gaussian perturbation, not estimated from real sensors.",
            "Probe responses and thresholds remain hand-designed.",
            "The normal-but-unusual control is observationally indistinguishable from contextual-hidden at the probe level.",
            "No real-world calibration or external validity is established.",
        ],
    }
