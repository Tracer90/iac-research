"""Small synthetic benchmark for signal-logistics policies.

Synthetic proof-of-plumbing only; not evidence of real-world superiority.
Fixed parameters and independent seeds; no tuning on the held-out split.
"""
from __future__ import annotations
import json
import random

SEEDS = {"development": 20261225, "validation": 20261226, "held_out": 20261227}
N_PER_SPLIT = 500
CONTEXTUAL_ACCURACY = 0.82
OTHER_ACCURACY = 0.64
ABSTAIN_CONFIDENCE_THRESHOLD = 0.75

def flip(rng, truth, accuracy):
    return truth if rng.random() < accuracy else 1 - truth

def make_cases(seed, n):
    rng = random.Random(seed)
    cases = []
    for i in range(n):
        truth = rng.randint(0, 1)
        preferred = rng.choice(("A", "B"))
        a_acc = CONTEXTUAL_ACCURACY if preferred == "A" else OTHER_ACCURACY
        b_acc = CONTEXTUAL_ACCURACY if preferred == "B" else OTHER_ACCURACY
        a, b = flip(rng, truth, a_acc), flip(rng, truth, b_acc)
        ca = min(0.99, max(0.51, rng.gauss(0.80 if preferred == "A" else 0.65, 0.12)))
        cb = min(0.99, max(0.51, rng.gauss(0.80 if preferred == "B" else 0.65, 0.12)))
        # Policy inputs and evaluator labels are structurally separate.
        observations = {"id": f"{seed}-{i}", "context": preferred, "A": a, "B": b,
                        "conf_A": round(ca, 4), "conf_B": round(cb, 4)}
        cases.append({"observations": observations, "label": truth})
    return cases

def policies(case):
    # A: pass-through baseline, always trust channel A.
    pass_through = case["A"]
    # B: context-blind consensus; abstain on disagreement.
    fixed = case["A"] if case["A"] == case["B"] else None
    # C: route to the channel selected by context.
    context_route = case[case["context"]]
    # D: context route with a predeclared confidence abstention threshold.
    key = "A" if case["context"] == "A" else "B"
    cautious = case[key] if case["conf_" + key] >= ABSTAIN_CONFIDENCE_THRESHOLD else None
    return {"pass_through_A": pass_through, "fixed_consensus": fixed,
            "context_route": context_route, "context_route_abstain": cautious}

def score(cases):
    result = {}
    for name in policies(cases[0]["observations"]):
        decided = correct = false_positive = false_negative = 0
        for case in cases:
            obs, truth = case["observations"], case["label"]
            pred = policies(obs)[name]
            if pred is None:
                continue
            decided += 1
            correct += int(pred == truth)
            false_positive += int(pred == 1 and truth == 0)
            false_negative += int(pred == 0 and truth == 1)
        result[name] = {
            "n": len(cases), "coverage": round(decided / len(cases), 4),
            "accuracy_on_decisions": round(correct / decided, 4) if decided else None,
            "correct_all_cases": round(correct / len(cases), 4),
            "false_positive_rate_all_cases": round(false_positive / len(cases), 4),
            "false_negative_rate_all_cases": round(false_negative / len(cases), 4),
            "abstentions": len(cases) - decided,
        }
    return result

def main():
    report = {"status": "synthetic exploratory benchmark; not real-world validation",
              "parameters": {"n_per_split": N_PER_SPLIT,
                             "contextual_channel_accuracy": CONTEXTUAL_ACCURACY,
                             "other_channel_accuracy": OTHER_ACCURACY,
                             "abstain_confidence_threshold": ABSTAIN_CONFIDENCE_THRESHOLD},
              "splits": {}}
    for split, seed in SEEDS.items():
        report["splits"][split] = {"seed": seed, "metrics": score(make_cases(seed, N_PER_SPLIT))}
    print(json.dumps(report, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
