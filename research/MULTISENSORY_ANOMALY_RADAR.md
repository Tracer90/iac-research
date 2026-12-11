# Multisensory Anomaly Radar for IAC

Status: research proposal; not an implemented detector and not evidence of improved LLM reasoning.

## Research question

Can IAC improve the detection and interpretation of important anomalies by combining multiple evidence channels, tracking each channel's reliability, and choosing the next observation by expected decision value—without turning anomaly detection into an unbounded self-checking loop?

## Evidence motivating the proposal

1. **Multimodal time-series detection.** Park, Hoshi, and Kemp's LSTM-VAE study used 17 sensory signals spanning visual, haptic, kinematic, and auditory modalities across 1,555 robot-assisted feeding executions and 12 anomaly types. It reports AUC 0.8710 and an improvement over a four-feature baseline. This supports evaluating multiple raw signals, but the result is domain-specific and does not establish a general IAC advantage. https://arxiv.org/abs/1711.00614
2. **Different experts can see different failure types.** Willibald et al. (2025) combine a visual-language detector for semantic/environmental anomalies with a probabilistic model for forces and motion, then fuse their outputs using confidence. Their framing motivates preserving distinct channels instead of compressing every signal into one score too early. https://arxiv.org/abs/2506.19077
3. **Attention is both processing and sampling.** Meera et al. distinguish attention (how strongly current evidence is processed) from salience (which observation/action should be sampled next), emphasizing the coupling between perception and action. This gives IAC a useful design analogy: score current evidence separately from deciding what to inspect next. The paper develops a computational account and robotics simulations; it is not proof that the same mechanism is optimal for IAC. https://pmc.ncbi.nlm.nih.gov/articles/PMC9368584/
4. **Task relevance matters.** Mirza et al.'s Bayesian selective-attention model describes gathering observations that reduce uncertainty about task-relevant hidden states, rather than trying to resolve every uncertainty in a scene. This directly supports a finite, goal-conditioned observation budget. https://pmc.ncbi.nlm.nih.gov/articles/PMC6763492/

## Working hypothesis

A single anomaly score loses information. IAC should maintain a small *anomaly vector* with separate, inspectable channels:

- **Novelty:** observation differs from the learned or recent baseline.
- **Prediction error:** expected and observed state disagree.
- **Cross-channel disagreement:** vision/text/logs/sensor streams imply incompatible states.
- **Temporal change:** a signal changes abruptly, drifts, or breaks its usual rhythm.
- **Missing expected evidence:** a channel or event that should be present is absent.
- **Reliability / observability:** sensor quality, provenance, coverage, freshness, and known blind spots.
- **Task relevance / consequence:** whether the anomaly could change the current decision and how costly a miss would be.

These are candidate features, not established independent dimensions. Avoid double-counting correlated signals. Keep raw observations, derived features, timestamps, provenance, and uncertainty separable so a later interpretation can be revised without losing the original evidence.

## Proposed bounded loop

1. **Observe:** collect available channels with timestamps and quality metadata.
2. **Detect:** compute per-channel novelty, prediction error, temporal change, missingness, and cross-channel disagreement.
3. **Interpret provisionally:** generate one or more explanations, explicitly including UNKNOWN and sensor-failure possibilities.
4. **Choose one next observation only if valuable:** select the cheapest available check expected to change the decision or reduce a consequential uncertainty.
5. **Update once:** compare the new observation against competing explanations and update the anomaly record.
6. **Stop:** stop when the decision is stable enough for the defined risk level, the expected value of another check is below its cost, or the pre-set observation/time budget is exhausted. If unresolved, report uncertainty and choose a safe fallback; do not promote 'not detected' to 'not present.'

A new check is triggered by new evidence, a material contradiction, a state change, or a decision-sensitive uncertainty—not by the mere fact that another meta-check can be imagined. Meta-validation itself consumes the same finite budget.

## Falsifiable experiment proposal

Build a deterministic synthetic environment first; do not claim real-world performance from it.

### Conditions

- **A — Single-channel baseline:** one aggregate anomaly score.
- **B — Multi-channel radar:** separate per-channel scores plus explicit cross-channel disagreement and missing-signal features.
- **C — B + bounded active sampling:** choose a follow-up probe using expected decision value, with a fixed maximum number of probes.

### Generated anomaly families

1. Single-channel spikes.
2. Slow temporal drift.
3. Cross-channel contradiction (one channel says state changed, another says it did not).
4. Missing expected signal/event.
5. Sensor corruption or dropout that should reduce that channel's authority rather than be mistaken for a world-state anomaly.
6. Interactions whose effects cancel in aggregate, so per-channel evidence may reveal what the aggregate hides.
7. Context-dependent anomalies that occur only under a specific task state.

Use seeded generation, a held-out family/parameter range, and an independent oracle that knows the generated ground truth. Report results by anomaly family, not only one aggregate metric.

### Metrics

- Recall and false-alarm rate per anomaly family.
- Detection delay / number of observations until detection.
- Decision accuracy and severity-weighted misses.
- Calibration or reliability of confidence, where measurable.
- Probe count, runtime, and total compute.
- Unresolved/unknown rate.
- Performance under missing, noisy, delayed, and contradictory channels.
- Stop rate and proportion of runs exceeding the fixed budget (target: zero).

### Required controls

- Same cases and random seeds across A/B/C.
- Include normal-but-unusual variations to test false alarms.
- Include anomalies invisible to the chosen probes.
- Keep oracle knowledge unavailable to the detector.
- Predefine the stop rule and metrics before examining results.
- Repeat on held-out seeds and report uncertainty intervals.
- Do not interpret generated-case frequencies as real-world probabilities.

### Decision criteria

C is useful only if it improves a predeclared safety/accuracy metric or reduces costly errors enough to justify added compute, while respecting the probe budget. If B or C merely raises anomaly scores without improving decisions, reject that added complexity. If the detector misses an anomaly, record it as a blind spot; never label the unobserved dependency or signal as absent.

## Relationship to existing IAC work

This extends the hidden-dependency probe line rather than replacing it:

- Existing probes ask: *Can a dependency be detected by perturbing inputs?*
- This proposal asks: *Can multiple evidence channels identify when the current interpretation is incomplete, and can the system choose one useful next observation?*
- Shared invariant: failure to detect is not proof of absence.
- Shared safety rule: unknown or low-quality provenance cannot be silently promoted to verified evidence.
- New invariant candidate: do not collapse channels into one score until their disagreement and reliability have been preserved.
- Anti-loop rule: sensing and validation share an explicit budget and stop condition.

## Limitations and next step

This is a research specification only. No detector, benchmark run, or improvement in LLM reasoning is claimed here. The next implementation should be a small deterministic benchmark with transparent generated cases and tests for each anomaly family, followed by a real-model comparison only after the synthetic controls are stable. Do not add a further layer of meta-checking unless a concrete failure case demonstrates why it is needed.
