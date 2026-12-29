"""Bounded synthetic challenge for context shift and rare-but-valid signals.

This is a toy failure-mode probe, not a real-world validation.
Run: python experiments/signal_logistics_challenge.py
"""
import json
import random

SEED = 20261228
N = 500

def flip(rng, truth, accuracy):
    return truth if rng.random() < accuracy else 1 - truth

def score(cases, predictors):
    out = {}
    for name, predictor in predictors.items():
        correct = fp = fn = abstain = decided = 0
        for case in cases:
            truth = case[0]
            pred = predictor(case)
            if pred is None:
                abstain += 1
                continue
            decided += 1
            correct += int(pred == truth)
            fp += int(pred == 1 and truth == 0)
            fn += int(pred == 0 and truth == 1)
        out[name] = {
            "accuracy_on_decisions": round(correct / decided, 4) if decided else None,
            "coverage": round(decided / len(cases), 4),
            "false_positive_rate_all_cases": round(fp / len(cases), 4),
            "false_negative_rate_all_cases": round(fn / len(cases), 4),
            "abstentions": abstain,
        }
    return out

def main():
    rng = random.Random(SEED)

    # Challenge A: context identifies the better channel only 30% of the time.
    shift = []
    for _ in range(N):
        truth = rng.randint(0, 1)
        better = rng.choice(("A", "B"))
        a = flip(rng, truth, .82 if better == "A" else .64)
        b = flip(rng, truth, .82 if better == "B" else .64)
        context = better if rng.random() < .30 else ("B" if better == "A" else "A")
        shift.append((truth, a, b, context))

    shift_scores = score(shift, {
        "pass_through_A": lambda c: c[1],
        "context_route": lambda c: c[1] if c[3] == "A" else c[2],
        "fixed_consensus": lambda c: c[1] if c[1] == c[2] else None,
    })

    # Challenge B: rare signals are valid; evidence quality is independent of rarity.
    rare_valid = []
    for _ in range(N):
        truth = rng.randint(0, 1)
        is_rare = rng.random() < .20
        evidence = flip(rng, truth, .90)
        rare_valid.append((truth, evidence, is_rare))

    rare_scores = score(rare_valid, {
        "frequency_filter": lambda c: None if c[2] else c[1],
        "provenance_aware": lambda c: c[1],
    })

    print(json.dumps({
        "status": "bounded synthetic challenge; not real-world validation",
        "seed": SEED,
        "n_per_family": N,
        "design": {
            "context_shift": "Context points to the better channel only 30% of the time; channel reliabilities are 0.82 and 0.64.",
            "unusual_valid": "20% of signals are rare but valid; evidence accuracy is 0.90 regardless of rarity. Frequency-only policy rejects rare cases."
        },
        "context_shift_metrics": shift_scores,
        "unusual_valid_metrics": rare_scores,
        "limitations": [
            "Synthetic assumptions are encoded by construction; policies are intentionally simple.",
            "The provenance-aware policy is given validity information by design; this tests a failure mode, not a deployable classifier.",
            "No natural-language tasks, real data, human labels, or trained diffusion model."
        ]
    }, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
