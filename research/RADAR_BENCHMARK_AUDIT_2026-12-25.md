# Audit of the Multisensory Radar Synthetic Benchmark

**Audit date:** 2026-12-25  
**Repository:** Tracer90/iac-research  
**Audited ref:** `experiment/multisensory-radar-benchmark-dec-2026`  
**Status:** source-level review only; benchmark was NOT executed in this audit.

## Executive finding

The existing benchmark is a useful deterministic toy harness for comparing simple anomaly detectors, but it does **not** yet test the broader Shroomy/IAC hypothesis that feedback-adaptive strategy selection improves generalization. Do not treat the reported historical A/B/C numbers from conversation summaries as independently reproduced by this audit.

## Confirmed from source inspection

1. **The three conditions are not the proposed fixed/context-selected/feedback-adaptive comparison.**
   - A is an aggregate-threshold detector.
   - B is a hand-written multi-channel rule detector.
   - C is B plus one thresholded probe when B does not already signal.
   - C does not learn or update its strategy from feedback. Describe it as a bounded-probe heuristic, not a general adaptive controller.

2. **No held-out evaluation is implemented.**
   - `run(seeds)` generates one set of cases and scores all three detectors on that same set.
   - The script explicitly says thresholds are illustrative and not tuned on held-out data.
   - Therefore the current run can compare behavior on its generated distribution, but cannot establish transfer to new families, parameter ranges, or contexts.

3. **The context-dependent family lacks an explicit context variable.**
   - `Case` contains values, history, channel qualities, truth, and a probe value; it has no task/context state.
   - The `contextual_hidden` case is represented by a fixed probe response of 3.0, rather than a condition whose meaning changes with context.
   - This does not test whether a system uses context correctly.

4. **The probe creates a known ambiguity with the benign unusual case.**
   - Both `normal_but_unusual` and `contextual_hidden` use a probe response of 3.0.
   - C applies the same `abs(response) > 2.0` rule to both.
   - Whenever the initial B detector does not flag either case, C has no evidence in the probe value alone to distinguish them; the design therefore permits a false alarm on the benign case. This is a useful failure mode to preserve, not silently tune away.

5. **The oracle and detector inputs need clearer separation.**
   - The `truth` label is held in the same `Case` object as detector inputs. The current detector functions do not appear to read it, but a stronger benchmark should pass a separate observation-only view to detectors and keep labels exclusively in the evaluator.
   - This reduces accidental label leakage as the benchmark grows.

6. **Current metrics are incomplete for the stated research question.**
   - Accuracy, recall, false-alarm rate, misses, false alarms, and probe count are recorded.
   - There is no calibration score, abstention/unknown behavior, explicit correction-after-contradiction measure, cost model, or held-out transfer score.
   - Family-level counts exist, but the benchmark does not yet separate discovery from final evaluation.

## Interpretation boundary

- **Supported:** source inspection shows the current harness is deterministic by seed and compares three hand-designed detector rules on synthetic cases.
- **Not supported:** that C is a learned/adaptive strategy; that the benchmark establishes generalization; that any historical aggregate score demonstrates real-world IAC or LLM improvement.
- **Not checked here:** actual execution output, runtime behavior, CI status, or independent reproduction of previously reported metrics.

## Minimal corrective plan

1. Keep this benchmark as a **baseline toy harness**; do not overwrite its historical results.
2. Introduce a versioned generator with explicit task context, observation noise, sensor reliability, and a hidden ground-truth label unavailable to detectors.
3. Separate discovery seeds from held-out seeds and include a held-out parameter range plus at least one held-out anomaly family.
4. Give the benign-unusual and anomalous cases distinguishable only through a predeclared, task-relevant context or follow-up measurement; include a matched ambiguous condition where abstention is the correct response.
5. Compare:
   - A: fixed aggregate baseline;
   - B: fixed multi-channel rule baseline;
   - C: bounded probe policy with a predeclared decision-value rule;
   - D: context-selected policy;
   - E: feedback-adaptive policy that updates from outcomes, with the update rule specified before testing.
6. Use identical observation/action budgets where possible; report per-family confusion matrices, recall, false-alarm rate, abstention, correction after contradiction, held-out transfer, probe count, and runtime.
7. Pre-register thresholds and scoring. Preserve seeds, raw case records, predictions, and exact commands. Run the benchmark and an independent reproduction before upgrading claims.

## Current decision

**DEFER / NEEDS_EVIDENCE.** The source is promising as a toy detector comparison, but insufficient to answer the adaptive-strategy hypothesis. The next step is a controlled benchmark revision and actual execution—not another conceptual synthesis.

## Reviewer checklist

- [ ] Accept the source-level findings.
- [ ] Correct any misread of the existing design.
- [ ] Decide whether to retain C as a bounded-probe baseline and add D/E, or replace it with a cleaner protocol.
- [ ] Keep all results marked NOT RUN until the command output and raw artifacts exist.
