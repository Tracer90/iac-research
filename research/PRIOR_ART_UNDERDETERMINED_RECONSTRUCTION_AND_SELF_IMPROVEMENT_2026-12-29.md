# Shroomy/IAC: Prior Art on Iterative Improvement Without an Ideal Reference
Date: 2026-12-29
Status: focused literature scan; not an exhaustive systematic review; no new experiment run.

## Question
Do existing AI systems already implement the pattern: retain multiple interpretations when observations are underdetermined, update beliefs from evidence, and improve without treating a single reconstruction as ground truth?

## Findings

### 1. Diffusion inverse problems: PC-DAPS
Paper: Merve Kocabas et al., “Beyond Best-of-k: Prior-Consistent DAPS for Ambiguous Nonlinear Inverse Problems” (arXiv:2610.31592, 2026-10-22).
https://arxiv.org/abs/2610.31592
The method keeps multiple candidate reconstructions (“particles”) during diffusion sampling, delays commitment while noise is high, and prunes candidates that are inconsistent with the learned prior without accessing the ground-truth image. It specifically addresses premature selection of a plausible but prior-inconsistent mode.
Boundary: this is a specialized Bayesian inverse-problem sampler. “No ground-truth access” during selection does not mean no assumptions or priors: it uses the measurement model and a learned image prior. It does not by itself provide a general evidence-provenance memory or cross-task falsifiable knowledge system.
Relevance: directly overlaps the idea that ambiguous input should not force an early single reconstruction.

### 2. Continual, falsifiable world models: EvoBelief
Paper: Janet Wang et al., “EvoBelief: Falsifiable World Models for Self-Improving LLM Agents” (arXiv:2610.12789, 2026-10-08).
https://arxiv.org/abs/2610.12789
It represents environment knowledge as falsifiable hypotheses, ties rules to evidence and decisions, validates through later observations or controlled experiments, and narrows/retires rules after counterexamples. The underlying language model can remain frozen while its explicit world model changes.
Boundary: reported results are benchmark- and environment-specific; they do not prove universal self-improvement or solve ambiguous perception in general. Correlated validators and dependence between episodes remain important evaluation risks.
Relevance: strong prior art for evidence-linked, revisable hypotheses and knowledge-level adaptation.

### 3. Uncertainty can degrade while accuracy looks stable
Paper: Ibne Farabi Shihab et al., “Continual Calibration: Coverage Can Collapse Before Accuracy in Lifelong LLM Fine-Tuning” (arXiv:2604.23987, 2026-04-27).
https://arxiv.org/abs/2604.23987
Across the studied classification-style task sequences, uncertainty coverage can degrade earlier and more sharply than top-1 accuracy. The proposed calibration replay refreshes task-specific conformal thresholds from held-out calibration examples.
Boundary: guarantees and experiments are scoped to classification-style settings with task-specific calibration data; open-ended generation remains exploratory.
Relevance: a system cannot assess improvement from answer accuracy alone; confidence reliability must be tracked separately.

### 4. General world models and multimodal prediction
Meta's JEPA/world-model discussion explicitly describes representing multiple plausible future predictions under uncertainty.
https://ai.meta.com/blog/yann-lecun-advances-in-ai-research/
Relevance: plural hypotheses are an established design principle, not a unique IAC claim.

## Synthesis for Shroomy/IAC

The broad ingredients already exist in separate lines of work:
- multiple candidates under ambiguous measurements (PC-DAPS);
- falsifiable, evidence-linked rules with counterexample-driven revision (EvoBelief);
- explicit monitoring of uncertainty reliability during updates (continual calibration);
- predictive world models that can represent multiple plausible futures (JEPA direction).

Therefore, do NOT claim that Shroomy/IAC invented multi-hypothesis reasoning, diffusion-style reconstruction, evidence-based model updates, or uncertainty calibration.

A potentially useful integration question remains: can one lightweight, model-agnostic control layer connect
1. signal quality / missingness / ambiguity,
2. a set of competing hypotheses,
3. provenance and dependencies,
4. discriminating tests or requests for new evidence,
5. calibrated confidence / abstention,
6. versioned updates and regression checks,
while preserving an explicit “underdetermined” state when available evidence cannot distinguish candidates?

This is a research hypothesis, not a demonstrated novelty claim. A repo-level integration by itself is not a scientific contribution unless compared against relevant baselines.

## Minimal falsifiable experiment

Build a fixed synthetic benchmark with known latent truth available only to the evaluator:
- Clear, noisy, occluded, and genuinely underdetermined cases.
- For underdetermined cases, define equivalence classes of latent solutions consistent with the observation; do not score against one arbitrary image as the sole correct reconstruction.
- Compare: (A) single-best-answer baseline, (B) multi-candidate baseline, (C) IAC control layer with provenance, uncertainty/abstention, and evidence-request policy.
- Randomize contexts and hide the answer key until outputs are frozen.
- Measure: constraint/measurement consistency, candidate coverage or diversity, false commitment when cases are underdetermined, calibration, response to genuinely discriminating new evidence, compute cost, and regression on clear cases.
- Pre-register scoring and stop rules. Use independent scoring where practical.

Primary prediction: C should reduce unjustified single-answer commitments on underdetermined cases and improve revision when new discriminating evidence arrives, without materially reducing accuracy on clear cases. If it does not beat B on held-out cases, the integration adds no demonstrated value.

## Current status / next action
Literature scan only. No code change to the core architecture, no benchmark run, and no performance claim. Keep this note separate from the PR's existing Specification Fidelity case banks and do not merge their datasets or treat prior synthetic tests as evidence for this hypothesis.
