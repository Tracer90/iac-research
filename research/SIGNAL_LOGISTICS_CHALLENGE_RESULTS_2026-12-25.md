# Bounded Synthetic Challenge: Context Shift and Rare Valid Signals

**Date:** 2026-12-25  
**Status:** exploratory synthetic failure-mode probe only; not real-world validation.  
**Code:** [signal_logistics_challenge.py](../experiments/signal_logistics_challenge.py)

## Predeclared design

One deterministic run, seed `20261228`, 500 cases per family.

1. **Context shift / misleading context:** two channels retain nominal accuracies 0.82 and 0.64, but context points to the better channel only 30% of the time. Compare pass-through A, context routing, and consensus with abstention on disagreement.
2. **Unusual-but-valid signals:** 20% of signals are rare but valid; evidence accuracy is 0.90 independently of rarity. Compare a frequency-only policy that rejects rare cases with a provenance-aware policy that retains them.

Metrics: accuracy among decisions, coverage, false-positive and false-negative rates across all cases, and abstention count. Rates across all cases are not conditional on decisions.

## Results: context shift (n = 500)

| Policy | Accuracy on decisions | Coverage | FP / all cases | FN / all cases | Abstentions |
|---|---:|---:|---:|---:|---:|
| Pass-through A | 73.2% | 100.0% | 15.8% | 11.0% | 0 |
| Context route | 69.2% | 100.0% | 17.6% | 13.2% | 0 |
| Fixed consensus | 89.57% | 55.6% | 3.8% | 2.0% | 222 |

**Observation:** context routing falls below the pass-through baseline when the context signal is deliberately made misleading. Consensus lowers the all-case error rates but abstains on 44.4% of cases. This demonstrates why context must be treated as evidence with reliability limits, not as unquestioned routing authority.

## Results: unusual-but-valid signals (n = 500)

| Policy | Accuracy on decisions | Coverage | FP / all cases | FN / all cases | Abstentions |
|---|---:|---:|---:|---:|---:|
| Frequency-only filter | 88.94% | 81.4% | 5.0% | 4.0% | 93 |
| Provenance-aware retain | 89.4% | 100.0% | 5.6% | 5.0% | 0 |

**Observation:** rejecting signals by rarity alone loses coverage, including valid rare signals. Retaining them increases coverage but also includes more errors. A real system would need an independent validation/provenance mechanism; this toy policy is explicitly given that distinction by construction.

## Conclusion

The challenge exposes two failure modes worth preserving in the architecture:
- context can become an adversarial or shifted routing cue;
- rarity is not equivalent to noise.

Candidate design rule: route using context only with tracked reliability and a fallback/abstention path; do not discard unusual signals solely because they are uncommon. Preserve provenance and distinguish unresolved from invalid.

## Limits and next step

This is synthetic, not a blind trial, and assumptions are deliberately encoded in the generator. It does not validate the overall theory or a trained diffusion/reassembly model. Per the bounded-test plan, stop expanding synthetic cases here and move to a reproducible real-task comparison with independently assigned labels.
