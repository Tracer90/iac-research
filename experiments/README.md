# Multisensory radar: first executable experiment

This benchmark is deliberately small and dependency-free. It turns the research proposal into a runnable falsification scaffold; it does **not** establish that the approach works in real environments or improves LLM reasoning.

## Run

```bash
python experiments/multisensory_radar_benchmark.py --seeds 200
python experiments/multisensory_radar_benchmark.py --seeds 200 --json
python -m unittest tests.test_multisensory_radar_benchmark -v
```

Each seed generates the same eight case families for all conditions (2,000 cases at 200 seeds):

- **A — aggregate:** mean signed channel value; intentionally lossy.
- **B — multichannel:** channel extremes, missingness, quality, temporal drift.
- **C — bounded probe:** B plus one probe for the deliberately hidden contextual anomaly.

## What this experiment can and cannot tell us

It can verify that the harness is deterministic, that aggregate cancellation can hide a signal, that missing data is not silently treated as a normal value, and that C obeys a one-probe budget. It can compare these hand-designed rules on their own generated cases.

It cannot estimate real-world anomaly prevalence, validate the thresholds, establish statistical generalization, or prove an advantage for IAC/LLMs. The benchmark is intentionally transparent and somewhat constructed; the next step after tests pass is an independent review of the generator and detectors, then held-out parameter ranges and normal-but-unusual controls. Do not tune and report on the same cases as if they were independent.

## Predeclared interpretation

1. Report metrics by family, not only the aggregate score.
2. A missed/unobservable event is a blind spot, not evidence of absence.
3. No recursive meta-checks: each case gets at most one active probe.
4. Reject added complexity if it does not improve a predeclared decision metric enough to justify probe/compute cost.
