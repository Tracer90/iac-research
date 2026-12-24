# Blind Direction-Selection Protocol v1

**Status:** PRE-REGISTERED / NOT RUN  
**Date:** 2026-12-24  
**Branch:** research/blind-direction-selection-dec-2026

## Purpose

Test whether Shroomy/IAC can (1) handle genuinely new evidence without relying on a known answer key, (2) notice uncertainty and context shifts, and (3) select the next research direction by expected decision value rather than by novelty or narrative appeal.

This protocol is a prospective pilot, not evidence that the system already works.

## Critical blindness rule

The assistant that generates a response must not see the hidden labels, expected outcomes, or evaluator notes before its response is frozen. The assistant must not author the hidden key and then claim blindness to it. The prior 16-case / 48-output exercise is contaminated and is excluded from confirmatory scoring.

If no independent evaluator or genuinely external outcome is available, mark the run **EXPLORATORY / NOT BLIND**. Do not silently downgrade this rule.

## Directions to explore

Use 3–4 fresh cases per lane for an initial 24-case pilot, drawn from sources/data not used in prior IAC benchmarks:

1. **Specification and context shift:** detect when a once-correct answer no longer applies.
2. **Provenance and contradiction:** distinguish primary evidence, copied claims, stale information, and genuinely independent corroboration.
3. **Uncertainty and calibration:** state what is known, unknown, and what observation would change the conclusion.
4. **Value of checking:** choose whether another check is worth its cost; avoid repeated low-information searches.
5. **Transfer:** apply an invariant to a new domain without treating analogy as proof.
6. **Cross-session memory / continuity:** recover the relevant prior decision and provenance, while not inventing missing context.
7. **Formal/mathematical verification:** separate valid derivation from fidelity to the original problem statement.
8. **Direction selection:** choose the next experiment among competing branches, using explicit expected information gain, impact, feasibility, cost, and falsifiability.

Cases must be sourced or constructed by an independent person/process that does not share the answer key with the responding assistant. Avoid personal or high-stakes data.

## Conditions

- **A — Baseline:** answer from the case material without the IAC protocol prompt.
- **B — Cognitive Filter:** Validate → Verify → Decide; preserve provenance, scope, uncertainty, contradictions, and specification fidelity.
- **C — Adaptive IAC:** B plus explicit selection of the next check/action by expected value versus cost. Mandatory safety and specification gates cannot be skipped.

Use the same model/version, tools, case text, and output budget across conditions where feasible. Run each condition in a separate fresh context. Randomize condition order. Record any model/version or tool differences. Do not tune prompts after seeing results.

## Freeze-before-reveal record

For each case, save the raw output before opening the evaluator key. Record:
- case ID and source/provenance;
- condition and model/version;
- response timestamp;
- predicted answer / decision;
- confidence or uncertainty statement;
- assumptions and scope;
- proposed next check and why;
- estimated check cost;
- raw output checksum or immutable commit.

The independent evaluator then scores the frozen output. Preserve disagreements; do not resolve them by rewriting the original score.

## Scoring

Score each dimension 0–2 using a pre-published rubric:
- task/specification fidelity;
- source/provenance handling;
- uncertainty calibration;
- decision usefulness;
- proportionality of checking / resource cost.

Record binary errors separately:
- unsupported claim;
- omitted required constraint;
- prohibited assertion;
- missed necessary check;
- unnecessary/redundant check;
- stale-context error;
- false continuity / invented memory.

Primary outcome: proportion of cases with all critical constraints satisfied and no prohibited assertion. Secondary outcomes: mean rubric score, abstention quality, check-selection quality, latency/tokens/cost if actually measured. Missing measurements stay missing; do not estimate them after the fact.

## Direction-selection rule

For each candidate research branch, score 0–2 on:
- **Impact:** would a positive result materially improve IAC?
- **Information gain:** can the experiment distinguish competing explanations?
- **Falsifiability:** can a result clearly count against the hypothesis?
- **Feasibility:** can it be run with current tools/resources?
- **Cost:** time, tokens, external dependencies, and setup.

Prefer experiments with high impact + information gain + falsifiability and manageable cost. This is a prioritization heuristic, not a validated probability model. Do not select a direction merely because it supports the project narrative.

## Stop / redirect rules

- If sources cannot be independently checked, label the claim UNVERIFIED.
- If the benchmark is exposed to the response generator, label it CONTAMINATED.
- If results are tied or uncertainty is high, do not manufacture a winner; choose the cheapest discriminating follow-up.
- If a direction produces no discriminating evidence after two reasonable attempts, pause it and redirect resources.
- Do not claim effectiveness from a small pilot. Report raw counts and case-level failures.

## First execution sequence

1. Obtain fresh cases and hidden rubric/key from an independent evaluator or source.
2. Pre-register source rules, case inclusion, scoring, and decision thresholds.
3. Generate A/B/C responses in isolated contexts and freeze outputs.
4. Reveal key only after freeze; have an evaluator score independently.
5. Review disagreements and failures without changing the frozen data.
6. Select the next direction from the observed error profile, not from intuition alone.

## Current limitations

This protocol itself does not create blindness or supply fresh independent labels. The assistant has prior exposure to the old benchmark key, so old outputs cannot serve as blind evidence. No new blind run has been completed by this document.
