# Multisensory radar: first executable experiment

This benchmark is deliberately small and dependency-free. It turns the research proposal into a runnable falsification scaffold; it does **not** establish that the approach works in real environments or improves LLM reasoning.

## Run

```bash
python experiments/multisensory_radar_benchmark.py --seeds 200
python experiments/multisensory_radar_benchmark.py --seeds 200 --json
python -m unittest tests.test_multisensory_radar_benchmark -v
python -m unittest tests.test_abstention_policy -v
python -m unittest tests.test_noisy_probe_sensitivity -v
python -c "from experiments.noisy_probe_sensitivity import run; import json; print(json.dumps(run(200), indent=2))"
```

Each seed generates the same nine case families for all conditions (1,800 cases at 200 seeds):

- **A — aggregate:** mean signed channel value; intentionally lossy.
- **B — multichannel:** channel extremes, missingness, quality, temporal drift.
- **C — bounded probe:** B plus one probe for the deliberately hidden contextual anomaly.

Case families: normal, normal-but-unusual control, single spike, slow drift, cross-channel conflict, missing signal, sensor corruption, aggregate cancellation, and contextual hidden anomaly. The normal-but-unusual control returns the same high probe value as the hidden anomaly but is labelled normal; this intentionally exposes a false alarm in C rather than giving C the truth label.

## Visible abstention / triage (synthetic-only)

The module `experiments/abstention_policy.py` returns four visible states: **signal**, **review**, **no_anomaly**, and **undetermined**. If the probe response is unusual but cannot distinguish a hidden anomaly from a normal-but-unusual case, it returns **review** rather than silently asserting either outcome. If the probe is missing, it returns **undetermined**. Review is not counted as a confirmed signal, but it is also not hidden as a clean result. Metrics report false confirmed signals, reviews, anomaly visibility, and cases sent to review.

This is a policy prototype, not a calibrated detector. A high probe value is deliberately shared by one anomalous and one normal family, so the correct conclusion is ambiguity—not certainty. Review burden and missed anomalies must be reported alongside false alarms; abstention must not be used to inflate accuracy by quietly dropping hard cases.

## Noisy probe sensitivity (synthetic-only)

Run the predeclared sweep with:

```bash
python -c "from experiments.noisy_probe_sensitivity import run; import json; print(json.dumps(run(200), indent=2))"
```

The sweep adds deterministic, zero-mean Gaussian noise to probe measurements at fixed sigma values `0.0, 0.25, 0.5, 1.0, 1.5`. It reports false confirmed signals, review burden, anomaly visibility, and unflagged anomalies separately. Sigma values are declared in code before evaluation; do not select a best sigma after inspecting results and then report it as independent validation.

This is a **sensitivity analysis**, not a held-out real-world test. The noise distribution is artificial and not estimated from physical sensors. The normal-but-unusual and contextual-hidden cases remain observationally indistinguishable at the probe level. No model can reliably separate identical evidence without an additional discriminating measurement or prior information that is itself justified.

## What this experiment can and cannot tell us

It can verify deterministic handling of a hand-designed toy generator, demonstrate aggregate cancellation, and test that ambiguous/missing evidence remains visible. It can compare hand-designed rules on their own generated cases.

It cannot estimate real-world anomaly prevalence, validate thresholds, establish statistical generalization, or prove an advantage for IAC/LLMs. The benchmark is intentionally transparent and constructed. An independent review of the generator and detectors, realistic noise estimates, and genuinely held-out parameter ranges are still needed.

## Predeclared interpretation

1. Report metrics by family, not only the aggregate score.
2. A missed/unobservable event is a blind spot, not evidence of absence.
3. No recursive meta-checks: each case gets at most one active probe.
4. An unresolved signal must remain visible as review/undetermined; it must not be converted into "normal".
5. Reject added complexity if it does not improve a predeclared decision metric enough to justify probe/compute cost.
