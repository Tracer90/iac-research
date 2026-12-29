# Shroomy/IAC — Evidence Reconciliation and Ambiguous-Signal Hypothesis

**Date:** 2026-12-29  
**Status:** research note; reconciliation performed against current PR metadata and retrieved repository artifacts. No A/B experiment run. No claim of model superiority.

## 1. Repository state checked

- PR #18, `research/mathematical-radar-dec-2026`: open, not merged, head `10a9a24a8a4c3823b300c3c4016f3bf70573ba0e`. Its stated scope is a mathematical research radar and falsifiable experiments; no implementation or performance improvement is claimed.
- PR #27, `research/signal-logistics-diffusion-2026-12-25`: open draft, not merged, head `a5fe6fec564ee78d3eb122a74955beef53cd16ad`. Its body explicitly says the Specification Fidelity protocol is reconstructed, has not been executed, and the synthetic challenge is not real-world validation.
- The PRs have different heads and bases. They are separate research branches, not one merged canonical state.

## 2. Specification Fidelity artifacts: do not conflate versions

Two 16-case artifacts exist with different contents and purposes:

1. `research/SPEC_FIDELITY_CASES_16.md` on `research/mathematical-radar-dec-2026`: mathematical source/encoding mismatches, dependency invalidation, and clean controls. Its paired Gold Key is public and was read during an assistant-only pre-run audit; it is not a blind key.
2. `research/SPECIFICATION_FIDELITY_BLIND_AB_PROTOCOL_V1_2026-12-25.md` on `research/signal-logistics-diffusion-2026-12-25`: reconstructed protocol and a different SF01–SF16 stimulus list. The file explicitly states that it is not a recovered historical frozen artifact and has not been executed.

**Decision for continuity:** preserve both unchanged as distinct versions. Do not merge their cases, labels, or results. Before a confirmatory test, choose one target question and freeze one case bank. Resolve the old mathematical Case 07 ambiguity before using that bank. The public Gold Key cannot serve as a concealed key; a genuinely private key, independent review, fixed scoring rules, and a custodian are required. If those conditions cannot be met, label the exercise exploratory.

## 3. Evidence ledger

| Claim | Status | Basis / limitation |
|---|---|---|
| The two research PRs exist and are open, unmerged | Observed in repository metadata | PR metadata checked 2026-12-29 |
| PR #27 includes a reconstructed protocol and reports isolated unit tests / synthetic checks | Reported by PR description | Not independently rerun in this reconciliation |
| The paired Specification Fidelity experiment has been completed | Not supported | PR #27 explicitly says no paired outputs were collected |
| The diffusion-inspired architecture is superior | Unknown / untested | Synthetic challenge is not comparative real-world evidence |
| The human visual-perception analogy proves that brains use diffusion-model denoising | Unsupported | Analogy motivates a hypothesis; it does not identify a biological mechanism |

## 4. Hypothesis: ambiguous signal → candidate-image construction

**H-AMB-01 (hypothesis, not established fact):** When visual input is weak, occluded, blurred, or noisy, perceived structure may be influenced more strongly by prior expectations and context than it is under clear input. Multiple plausible interpretations may compete, and small changes in signal or context may change the selected interpretation.

This records the user's observation of sometimes seeing shifting or distorted forms in ambiguous visual conditions (for example, through a narrow gap or light through closed eyelids). It is not a diagnosis and does not establish that the brain implements a machine-learning diffusion algorithm.

### Operational decomposition

1. **Signal:** controllable image clarity, occlusion, contrast, and noise.
2. **Prior/context:** a neutral instruction versus a suggestion of a possible pattern, randomized across trials.
3. **Candidate interpretation:** participant's reported image/label, confidence, and response time.
4. **Correction:** reveal the original clear image or provide a higher-quality signal; record whether the interpretation changes.
5. **Error signal:** mismatch between reported interpretation and known stimulus, with confidence tracked separately.

### Minimal falsifiable test

Use consented participants and generated ambiguous images with known ground truth. Randomize signal degradation and contextual hints; keep the answer key hidden from participants and the evaluator until responses are frozen. Include clear-image controls and repeat trials with new images. Predefine the primary outcome as the change in identification accuracy between neutral and hinted conditions under degraded input; separately record false-pattern reports, confidence calibration, and response time.

Prediction: if contextual priors materially affect interpretation, hints should change reports more under degraded input than under clear controls. If no such interaction appears in adequately powered, replicated trials, revise or narrow the hypothesis. Do not use subjective recollection alone as proof.

This test studies a general perception hypothesis; it does not claim to measure the user's brain or reproduce a biological diffusion process.

## 5. Relation to diffusion models and IAC

The useful shared abstraction is **candidate reconstruction under uncertainty with iterative correction**:

- diffusion models: a learned denoising process transforms a noisy latent/sample over multiple steps;
- human perception: ambiguous sensory signals can be interpreted using context and prior experience, but the mechanism is not assumed to be the same;
- Shroomy/IAC: maintain candidate interpretations with provenance and confidence, seek discriminating evidence, and update or invalidate claims locally when evidence changes.

The project should treat the analogy as a source of testable design ideas, not as evidence of mechanistic equivalence.

## 6. Next actions and stop conditions

1. Keep PR #18 and PR #27 separate; do not merge merely to make the repository look unified.
2. Select one Specification Fidelity case bank for the first confirmatory experiment.
3. Freeze the exact A/B prompts, runtime/configuration, case-bank hash, scoring rubric, and numeric success/failure/indeterminate criteria before execution.
4. Obtain independent review and a private answer key; repair or remove Case 07 if using the mathematical bank.
5. Collect raw paired outputs before scoring. Report per-case results and denominators, including false alarms, unsupported acceptance, abstention, dependency-local invalidation, failures, and costs.
6. Keep the ambiguous-signal hypothesis as a separate research track until its minimal test is specified and run.

**Stop condition:** no performance claim, no claim of independent validation, and no claim that the experiment is complete until real outputs, frozen configuration, and scoring evidence are present.
