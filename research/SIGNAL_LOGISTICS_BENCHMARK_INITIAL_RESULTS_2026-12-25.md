# Signal Logistics Benchmark — Initial Synthetic Run

**Status:** executed synthetic exploratory benchmark; not real-world validation.
**Date:** 2026-12-25
**Code:** [signal_logistics_benchmark.py](../experiments/signal_logistics_benchmark.py)

## Setup

- 500 cases per split; seeds fixed before the run: development 20261225, validation 20261226, held-out 20261227.
- Each case has two binary-valued channels A/B and a context label identifying which channel is more reliable by construction.
- The context-selected channel is correct with probability 0.82; the other channel with probability 0.64.
- Four policies: pass through A; context-blind consensus with abstention on disagreement; context-selected route; context-selected route with abstention when confidence < 0.75.
- Evaluator labels are stored separately from observation-only policy inputs.
- Parameters were fixed in code; no held-out tuning performed.

## Held-out results (n = 500)

| Policy | Accuracy on decisions | Coverage | Correct across all cases | FP rate across all cases | FN rate across all cases | Abstentions |
|---|---:|---:|---:|---:|---:|---:|
| Pass-through A | 72.8% | 100% | 72.8% | 13.4% | 13.8% | 0 |
| Fixed consensus | 90.91% | 55.0% | 50.0% | 3.0% | 2.0% | 225 |
| Context route | 82.4% | 100% | 82.4% | 9.4% | 8.2% | 0 |
| Context route + abstention | 82.45% | 63.8% | 52.6% | 7.0% | 4.2% | 181 |

Rates are proportions of all 500 cases, not conditional rates among decided cases.

## Interpretation

1. On this generated distribution, context routing improves full-coverage accuracy over the fixed pass-through baseline (82.4% vs 72.8%). This is expected because the generator explicitly makes context predictive of channel reliability; it is a plumbing check, not an independent discovery.
2. Fixed consensus has high accuracy among decided cases but abstains on 45% of cases. Accuracy-on-decisions alone is misleading; report coverage and all-case metrics alongside it.
3. The confidence-threshold policy reduces false positives and false negatives compared with context routing, but covers only 63.8% of cases. Whether that tradeoff is preferable depends on the costs of errors and abstentions, which this toy test does not model.
4. This does **not** show that signal logistics or diffusion-inspired reassembly is generally superior. No diffusion model is trained; no natural-language or real-world data are tested.

## Limitations / next bounded step

- Only one synthetic task family and one fixed parameter regime.
- Context is deliberately informative; the benchmark does not test misleading context, context shift, or an unusual-but-valid case family.
- Confidence is generated from the same declared context rule and is not empirically calibrated.
- Next step: add one adversarial/context-shift family and one unusual-but-valid family, then run once with predeclared metrics. Do not expand further automatically; after that, move to a reproducible comparison on real tasks with independent labels.
