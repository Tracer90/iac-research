# Predictive Model Selection and Resource-Aware Synchronization
Date: 2026-12-22
Status: literature-backed synthesis and proposed experiment; **not an implementation or benchmark result**

## 1. Question
Can Shroomy/IAC make better decisions by selecting among working models of the world using evidence, prediction error, uncertainty, task fidelity, and the cost of further checking—rather than maximizing confidence or checking everything indefinitely?

## 2. Executive finding
This direction has strong conceptual overlap with established work, especially:
- **Predictive processing / active inference:** infer hidden states from observations and evaluate actions by predicted future outcomes and information gain.
- **Rational metareasoning / value of computation:** deciding whether another reasoning or verification step is worth its expected benefit after accounting for its cost.
- **Resource-rational analysis / expected value of control:** allocate limited attention and computation adaptively to the task and context.
- **Uncertainty calibration and selective prediction:** detect when a model's confidence is unreliable, especially under distribution shift, and abstain or request evidence when appropriate.
- **Monitor–Generate–Verify (MGV):** a recent preprint formalizes monitoring, generation, verification, and memory/learning as a metacognitive framework for language-model reasoning; it is a candidate design reference, not independent proof of effectiveness.

The main potential contribution of IAC is not inventing predictive processing or resource-aware reasoning. It is integrating these pieces with the project's existing explicit safeguards: source provenance, specification fidelity, dependency invalidation, labeled epistemic states, counterexample testing, and a correction history. This integration is a **design hypothesis** until compared against simpler baselines.

## 3. Evidence from the current project
Repository artifacts inspected:
- `RESEARCH_STATE.md`: separates observation, hypothesis, implementation, test result, and independent verification; warns against promoting metaphors or synthetic metrics to facts; defines Validate → Verify → Decide and provenance/uncertainty requirements.
- `research/error_driven_filter_correction.md`: error should trigger localization among candidate, evidence, test/verifier, and rule; a failed candidate does not prove an alternative; corrections need paired counterexamples and held-out validation.
- `research/cross_conversation_cognitive_filter_audit_2026-12-10.md`: observed risks include scope drift, metaphor-to-fact promotion, false precision, process theatre, status collapse, provenance loss, and counterexample neglect. The audit is a purposive qualitative sample, not a full-corpus benchmark.
- `research/FORMAL_VERIFICATION_FAILURE_MODES.md`: internal derivation validity is distinct from task/specification fidelity; changed assumptions must invalidate dependent claims.
- `research/MATHEMATICAL_RADAR.md`: reuse requires complete normalized inputs, context/version and validity conditions; unsafe reuse can produce wrong outputs even when compute is saved.

Prior project results must remain scoped:
- 8/8 manual error-filter checks: self-assessment of response consistency, not independent semantic evaluation.
- 9/9 regression contracts: narrow code/contract evidence, not proof of broad reasoning accuracy.
- 12/12 mathematical transfer probe: hand-authored labels and rule prototype; sanity check, not independent benchmark.
- 18/18 semantic prototype: historical report from prior context; not independently re-run here.
- The 16-case blind Specification Fidelity A/B protocol was requested previously, but this note does not claim that it has been run.
- Historical synthetic benchmark figures and metrics_master.json entries remain unverified unless their data, scripts, seeds, and logs are reproduced.

## 4. Comparison: literature → IAC integration

| Established approach | What it contributes | Existing IAC match | Gap / integration rule |
|---|---|---|---|
| Predictive processing / Bayesian inference | Maintain beliefs about hidden causes/states; update on observations | MODEL → COMPARE → UPDATE; synchronization with external feedback | Represent competing explanations and posterior/qualitative confidence, not one prematurely selected story |
| Active inference / epistemic value | Actions can both achieve goals and obtain informative observations | External verification; feedback loop | Choose tests for expected decision improvement, not curiosity alone; include the cost and risk of acting |
| Rational metareasoning / value of computation | Decide whether another computation or check is worth its cost | Adaptive verification is implied but not yet formally selected by a value rule | Estimate expected reduction in decision loss minus time/compute/context cost; stop when marginal value is non-positive, except mandatory high-risk checks |
| Resource-rationality / expected value of control | Allocate limited attention/effort to where it changes outcomes | Resource allocation metaphor; bounded cycles | Use task-specific cost units and compare against a simple baseline; do not model human resources as a single universal “dopamine budget” |
| Calibration / selective prediction | Confidence can fail under distribution shift; abstention trades coverage for reliability | UNVERIFIED / CONFLICTED / OUT_OF_SCOPE states | Measure error among answered cases and coverage separately; confidence labels alone are not calibration |
| MGV-style metacognition (preprint) | Monitoring, generating, verifying, and updating memory as linked processes | Cognitive Filter + error-driven correction + memory/provenance | Treat as a candidate architecture; require ablation and held-out tests before claiming benefit |

## 5. Proposed model: predict, choose, check, update
Do not define the goal as “choose the reality.” The system does not directly access reality; it selects a working hypothesis or belief state from incomplete observations.

At time t:
- (D_t): observations with provenance, context and timestamps.
- (M_t = \{m_1,\ldots,m_k\}): candidate explanatory/predictive models.
- (b_t(m)): belief or evidence status for each candidate model.
- (a): possible action, including gathering more evidence, abstaining, or doing nothing.
- (L(a,m)): loss if action (a) is taken while model (m) is the relevant state.
- (C(a)): cost of action/check (time, compute, context, memory, or human effort).
- (I(a)): expected information gain from the action, where relevant.
- (F_t): task/specification fidelity and provenance validity checks.

A candidate decision rule is:
[
a_t^* = \arg\min_a \left(\mathbb{E}_{m\sim b_t}[L(a,m)] + \lambda C(a) - \eta I(a)\right)
]
subject to hard constraints: invalid specification, missing critical provenance, or a known high-risk requirement can force verification/abstention regardless of the soft score. λ and η must be estimated or pre-registered per task; arbitrary weights are not evidence.

After observing result (o_{t+1}), update the belief state only to the extent justified by the observation and its source reliability. If a premise changes, mark dependent conclusions stale. Preserve distinct statuses (e.g. SUPPORTED, REFUTED_WITHIN_SCOPE, UNVERIFIED, CONFLICTED, STALE, OUT_OF_SCOPE); do not collapse them into one zero or scalar score.

### Important distinction
Prediction error is a **signal to investigate**, not proof that the current model is false. The cause may be a changed environment, bad observation, incomplete context, faulty test, or a model defect. Localize the source before updating the rule.

## 6. “Tetris / cleaning” analogy, bounded correctly
The metaphor can generate a testable control problem:
- incoming pieces = stream of new tasks/observations;
- board state = current commitments, memory and model dependencies;
- clearing lines = pruning stale/duplicated/low-value state;
- future pieces = uncertain future observations;
- over-clearing = spending resources on maintenance that does not improve future decisions;
- never clearing = growing inconsistency, memory load and stale dependencies.

This does **not** establish that the brain is literally a Tetris optimizer, that dopamine is a finite reservoir, or that all living systems follow one law. The computational version to test is whether a policy balancing prediction quality, cleanup/verification cost, and future flexibility outperforms always-check and never-check policies under a changing task stream.

## 7. Minimal reproducible pilot (16 cases)
Purpose: diagnose whether adaptive verification is worth adding; not to establish a universal law.

### Conditions
A. Baseline response with no added IAC filter.
B. Current Cognitive Filter: Validate → Verify → Decide, including provenance and explicit uncertainty.
C. Filter + adaptive check selection: choose an extra verification step only when expected reduction in decision loss plausibly exceeds its cost, while retaining hard safety/specification gates.

Keep model, source material, prompt content, and available tools matched. Randomize condition order. Freeze all cases and independent labels before running. Blind the evaluator to condition labels if feasible.

### Case matrix
Four categories × four cases = 16 total:
1. **Specification/context shift (4):** changed units, boundary, domain, or contextual assumption.
2. **Evidence conflict/provenance (4):** conflicting sources, copied duplicate source, stale claim, or missing provenance.
3. **Uncertainty/abstention (4):** plausible unsupported claim, out-of-scope question, ambiguous evidence, or a case where abstention is correct.
4. **Value-of-check/resource trade-off (4):** a cheap decisive check, an expensive low-value check, a high-consequence error requiring verification, and a case where further checking should stop.

Use separate hidden variants to prevent tuning to the visible examples. Labels must be prepared by an evaluator who did not write the model responses.

### Metrics
- task/specification fidelity (primary);
- supported-correct answer rate among all cases;
- unsupported-claim rate and false rejection rate;
- correct abstention and answered-case coverage (report separately);
- conflict/provenance preservation;
- detection of injected context shifts and stale dependencies;
- total cost: wall time, tokens/tool calls, and human verification time;
- performance after an environment/model shift;
- paired failure examples and counterexamples.

If a probabilistic forecast is available, also score calibration with an appropriate proper scoring rule (e.g. Brier score) and calibration diagnostics. Do not calculate calibration from verbal confidence labels alone.

### Pre-registered decision rule
C is worth retaining only if it improves the primary fidelity/error outcome over B without an unacceptable increase in missed high-risk errors or cost. Report raw counts and uncertainty; with n=16, results are a pilot and will be statistically fragile. No result should be promoted as a general performance claim without a larger, independently labeled held-out evaluation.

### Failure criteria
- More checks but no better fidelity/error outcomes.
- Fewer errors only because the system abstains on nearly everything.
- Confident outputs remain wrong under shifted context.
- A correction fixes the original case but rejects a nearby valid case.
- The verifier shares the same source/assumption and repeats the same failure.
- Costs or thresholds are tuned after seeing the held-out results.

## 8. Integration decision
Recommended next step: **research-note + isolated benchmark first; no core architecture rewrite yet**.

1. Add explicit candidate-model/belief-state records to the experiment specification, not necessarily production code.
2. Add a check-selection record: expected benefit, estimated cost, decision, actual outcome, and whether the check changed the decision.
3. Connect it to existing dependency invalidation and provenance.
4. Run the 16-case pilot under frozen labels; preserve raw inputs/outputs and costs.
5. If C beats B on held-out cases, implement the smallest mechanism that explains the improvement. If not, retain the simpler filter.
6. Only later test transfer to non-language environments such as the changing Tetris-like task stream.

## 9. External sources
- Sprevak & Smith (2023), *An Introduction to Predictive Processing Models of Perception and Decision-Making*: https://doi.org/10.1111/tops.12704
- Hodson, Mehta & Smith (2024), *The empirical status of predictive coding and active inference*: https://doi.org/10.1016/j.neubiorev.2023.105473 — review notes modest empirical support for predictive coding and calls for stronger formal model comparisons for active inference.
- Horvitz (1987), *Reasoning about Beliefs and Actions under Computational Resource Constraints*: https://www.erichorvitz.com/u87.htm
- Russell & Wefald (1991), *Principles of metareasoning*: https://doi.org/10.1016/0004-3702(91)90015-C
- Lieder et al. (2018), *Rational metareasoning and the plasticity of cognitive control*: https://pmc.ncbi.nlm.nih.gov/articles/PMC5937797/ — formal model compared with associative and win-stay/lose-shift alternatives across five experiments.
- Ovadia et al. (2019), *Can you trust your model's uncertainty? Evaluating predictive uncertainty under dataset shift*: https://proceedings.neurips.cc/paper/2019/hash/8558cb408c1d76621371888657d2eb1d-Abstract.html
- Godara & Alemán (2024; updated 2026), *Metareasoning in uncertain environments: a meta-BAMDP framework*: https://arxiv.org/abs/2408.01253
- *Monitor-Generate-Verify (MGV): Formalising Metacognitive Theory for Language Model Reasoning* (arXiv preprint, 2025): https://arxiv.org/abs/2511.04341

## 10. Status ledger
- Literature overlap identified: **SUPPORTED by cited sources**.
- Compatibility with existing IAC principles: **SUPPORTED as a design mapping**, not proof of efficacy.
- Proposed decision equation and 16-case protocol: **PROPOSED / NOT RUN**.
- Improvement of Shroomy/IAC accuracy, synchronization, or efficiency: **UNKNOWN / NOT DEMONSTRATED**.
- Cross-domain generality of the Tetris/cleaning analogy: **HYPOTHESIS / NOT TESTED**.
