# Hidden-dependency probes — research note

**Date:** 2026-12-10  
**Status:** Experiment added to a separate research branch; execution status must be read from CI, not inferred from code creation.

## Question

Can a validator detect a dependency omitted from a producer's declared provenance?

## Hypothesis

Perturbing undeclared inputs can expose some hidden dependencies, but finite probes cannot prove independence. A dependency may be conditional, interaction-only, masked by the chosen values, or hidden by nondeterminism.

## Test design

The synthetic harness `benchmarks/hidden_dependency_probes.py` compares:
- a linear function `f(x,y)=10x+y`, where changing undeclared `y` should reveal sensitivity;
- a conditional function that changes only when `y == 7`, while the probe set checks only `y=1,2` from baseline `y=0`.

The second case is an explicit false-negative control: no sensitivity is observed under the selected probes even though an independent oracle evaluation at `y=7` changes the output.

## Interpretation rules

- `SENSITIVITY_FOUND`: evidence that at least one tested undeclared input can affect the output; reject the completeness claim or expand the dependency declaration.
- `NO_SENSITIVITY_OBSERVED`: means only that tested perturbations did not change the observed output. It is **not** proof of independence and must not be promoted to `VERIFIED_COMPLETE`.
- Missing probe coverage is reported separately.
- This deterministic arithmetic harness does not establish semantic dependency discovery for natural-language reasoning, nor any IAC quality or speed improvement.

## Proposed policy

Treat perturbation as an adversarial check that can invalidate a dependency claim, not as the sole mechanism that certifies completeness. For cache reuse, require exact dependency capture from a trusted computation boundary or use fail-closed recomputation when completeness cannot be independently established.

## Falsifiable next step

After CI runs, expand probes across:
1. multiple baselines and boundary values;
2. pairwise and higher-order interactions;
3. conditional branches and cancellation cases;
4. deterministic seeded randomized functions with an independent oracle.

Report both true detections and false negatives. Do not report the fraction of generated cases as a real-world probability.
