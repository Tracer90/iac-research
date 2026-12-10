# Dependency-probe coverage sweep

**Date:** 2026-12-10  
**Status:** Synthetic experiment committed; numerical results are pending the CI run for this branch.

## Research question

How does the choice of perturbation strategy affect the chance of detecting omitted dependencies, especially when effects require interactions between multiple inputs?

## Experiment

A deterministic seeded generator creates four classes of integer functions:
- **additive:** an omitted variable contributes independently;
- **pairwise interaction:** the hidden effect appears as a product of two inputs;
- **three-way interaction:** the hidden effect appears only through a product of three inputs;
- **conditional:** an effect appears only when two hidden variables equal selected target values.

The evaluator knows the generated function definition and acts as an independent oracle. The tested strategies are:
- coordinate-wise perturbations;
- systematic pairwise perturbations;
- 16 random joint perturbations;
- 64 random joint perturbations.

For each generated case, the baseline output is compared with all probe outputs. A case is detected if at least one probe changes the output. The report includes detection and false-negative counts plus average probe evaluations.

## Falsifiable predictions

1. Coordinate-only probes should miss pure pairwise and three-way multiplicative interactions at an all-zero baseline because changing one factor while the others remain zero does not change the product.
2. Pairwise probes should improve detection of pairwise interactions but can still miss a three-way interaction when one factor remains zero.
3. Joint random probes should detect some higher-order interactions; increasing the probe budget should generally improve coverage for this generated distribution, at increased evaluation cost.
4. Conditional dependencies may be missed even by multiple probes if the selected values do not activate the condition.

These are predictions to compare with the measured output, not results assumed in advance.

## Interpretation boundary

The generated function family is deliberately small and synthetic. Rates depend on the chosen function distribution, baseline, value domain, and probe budget. They are **not** estimates of real-world dependency prevalence, model hallucination rates, or IAC reasoning accuracy.

A probe miss means only “not detected by this probe set.” It must not be re-labelled “independent” or `VERIFIED_COMPLETE`. An observed change can disprove a dependency-completeness claim; finite non-observation cannot generally prove completeness.

## Next step after CI

Inspect exact per-class counts and any failures. If the suite passes, extend with:
- interactions involving 4+ variables;
- cancellation and masking;
- multiple baselines, including nonzero baselines;
- deterministic seeded metamorphic functions;
- cost-adjusted detection curves (detections per function evaluation).

Only after validating the synthetic harness should a small held-out reasoning task set be considered, with independently authored gold answers and a separate evaluator.
