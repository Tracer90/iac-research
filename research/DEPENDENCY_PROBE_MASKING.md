# Masking and nonzero-baseline diagnostic

**Status:** Bounded deterministic synthetic diagnostic. It must not be interpreted as a real-world probability or LLM evaluation.

## Question
Can a dependency probe miss a real dependency because (a) the chosen baseline masks an interaction, or (b) the probe moves multiple inputs together so their effects cancel or preserve the output?

## Setup
The benchmark has five known functions: additive at a zero baseline, a product at zero and nonzero baselines, a difference-squared cancellation function at a nonzero baseline, and a conditional function at a nonzero baseline. It compares coordinate perturbations, 16 seeded random joint perturbations, and—only for the cancellation case—four deliberately correlated shifts. Each function definition is an independent synthetic oracle. The run is bounded: five cases and at most 16 random probes per case.

## Interpretation rules
- A probe set that does not change the output has only failed to detect a dependency; it has not proved independence.
- A zero baseline can hide a multiplicative dependency: for f(a,b)=a*b at (0,0), changing one coordinate while the other remains zero leaves the output unchanged.
- Correlated probes can preserve an output despite real dependencies: for f(a,b)=(a-b)^2 at (1,1), shifting both coordinates by the same amount keeps the output at zero. Coordinate probes can expose the dependency.
- Nonzero baselines can expose some interactions but do not guarantee detection of conditional effects.
- The probe strategies have different evaluation costs; report counts and costs together, not a single unqualified “accuracy” score.

## Stop condition
This diagnostic is complete when the deterministic tests pass and the expected blind spots are reproduced. Do not add more probe families unless an observed result changes the next engineering decision. Next decision: use multiple baselines and interaction-aware probes in the held-out reasoning benchmark, while retaining UNKNOWN when dependency completeness is not established.

## Scope boundary
This is a proof-of-mechanism demonstration on five hand-designed functions. It does not estimate the frequency of these patterns in natural language, measure hallucination rates, or establish that IAC improves reasoning.
