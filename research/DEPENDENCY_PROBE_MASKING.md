# Masking and nonzero-baseline diagnostic

**Status:** Bounded deterministic synthetic diagnostic. It must not be interpreted as a real-world probability or LLM evaluation.

## Question
Can a dependency probe miss a real dependency because (a) the chosen baseline masks an interaction, or (b) the probe moves multiple inputs together so their effects cancel or preserve the output?

## Setup
The benchmark has five known functions: additive at a zero baseline, a product at zero and nonzero baselines, a difference-squared cancellation function at a nonzero baseline, and a conditional function at a nonzero baseline. It compares coordinate perturbations, 16 seeded random joint perturbations, and—only for the cancellation case—four deliberately correlated shifts. Each function definition is an independent synthetic oracle. The run is bounded: five cases and at most 16 random probes per case.

## Observed results (seed 20261210; random budget 16)

| Case | Baseline | Strategy | Probes | Changed outputs | Detected? |
|---|---|---|---:|---:|---|
| Additive | (0,0) | Coordinate | 8 | 8 | Yes |
| Additive | (0,0) | Random joint | 16 | 13 | Yes |
| Product | (0,0) | Coordinate | 8 | 0 | **No — masked** |
| Product | (0,0) | Random joint | 16 | 16 | Yes |
| Product | (1,1) | Coordinate | 8 | 8 | Yes |
| Product | (1,1) | Random joint | 16 | 14 | Yes |
| Difference-squared | (1,1) | Coordinate | 8 | 8 | Yes |
| Difference-squared | (1,1) | Random joint | 16 | 13 | Yes |
| Difference-squared | (1,1) | Correlated shift | 4 | 0 | **No — masked** |
| Conditional | (1,0) | Coordinate | 8 | 0 | **No — missed** |
| Conditional | (1,0) | Random joint | 16 | 0 | **No — missed** |

The test harness was run locally: all 4 unit tests passed. These are fixed illustrative cases, not a statistically meaningful sample. In particular, the conditional miss is a deliberate reminder that a finite probe budget can fail even when the evaluator knows a dependency exists.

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
