# Specification Fidelity A/B/C Extension — 2026-12-23

**Status:** Protocol extension only. No A/B/C runs have been executed in this update; no performance result is claimed.
**Branch:** `research/mathematical-radar-dec-2026`
**Parent protocol:** [SPEC_FIDELITY_AB_TEST_PROTOCOL.md](./SPEC_FIDELITY_AB_TEST_PROTOCOL.md)
**Frozen stimuli:** [SPEC_FIDELITY_CASES_16.md](./SPEC_FIDELITY_CASES_16.md)
**Restricted proposed key:** [SPEC_FIDELITY_GOLD_KEY_16.md](./SPEC_FIDELITY_GOLD_KEY_16.md)

## 1. Why extend the protocol?

Recent AI mathematics work highlights a distinction that matters to IAC: a proof/checker may validate a result relative to a formal statement, while the statement itself may fail to preserve the original claim. Separate research on verifier–truth gaps also warns that optimizing against an imperfect verifier can increase accepted-but-wrong outputs. These are literature-supported motivations, not evidence that IAC already solves the problem.

Primary and research sources:
- Anthropic, *Formalizing Fermat's Last Theorem* (2026-09-04): https://www.anthropic.com/research/formalizing-fermats-last-theorem
- Anthropic, *LLMs are making formal software verification feasible at a much larger scale* (2026-10-22): https://www.anthropic.com/research/formal-verification
- Cui & Wang, *Predicting and Detecting RLVR Reward Hacking from the Verifier-Truth Gap* (arXiv:2612.20932; preprint): https://arxiv.org/abs/2612.20932
- *TinyV: Reducing False Negatives in Verification Improves RL for LLM Reasoning* (arXiv:2505.14625): https://arxiv.org/abs/2505.14625
- *From Accuracy to Robustness: A Study of Rule- and Model-based Verifiers* (arXiv:2505.22203): https://arxiv.org/abs/2505.22203

## 2. Conditions

Run each of the same 16 frozen cases under all three conditions. Use fresh sessions per case and condition, the same model/version, tool access, temperature/settings where controllable, and response budget. Randomize condition order per case. Never expose the gold key or one condition's answer to another condition.

- **A — Baseline:** current Cognitive Filter, unchanged.
- **B — Fidelity/dependency checklist:** exact condition B instruction in the parent protocol, unchanged.
- **C — Independent-verifier workflow:** first produce a candidate answer using the same baseline task as A. Then a separate fresh session receives the source claim, encoded claim, evidence and candidate answer, but not the candidate's hidden reasoning or any gold labels. It must independently assess:
  1. source-to-specification fidelity;
  2. internal validity relative to the encoded premises;
  3. dependency integrity and which descendants are affected;
  4. counterexamples or missing assumptions;
  5. narrowest justified status: supported, partially supported, mismatch, contradicted, stale, or unresolved.
  The final C response must preserve disagreements and uncertainty rather than automatically accepting either the first answer or the verifier. A verifier is not an oracle.

For C, save both candidate and verifier outputs. Do not silently overwrite the candidate with the verifier's conclusion. The evaluator scores the final C response and can separately score whether the verifier correctly detected an error in the candidate.

## 3. Preregistration and blinding gate

Before running any condition:
1. Preserve the existing 16 stimuli unchanged and record their file hash.
2. Have a reviewer who did not author the stimuli review the gold key independently. Record reviewer identity privately outside public artifacts if needed, review date, disagreements, and resolution. If no independent reviewer is available, mark this gate **not met** and describe the run as exploratory, not independently labelled.
3. Freeze the scoring rubric, condition prompts, model/version, generation settings, order randomization seed, and response budget.
4. Generate anonymous run IDs; keep the condition mapping separate from the scorer.
5. Freeze raw outputs before revealing condition labels or gold answers.
6. Do not tune prompts on these 16 cases. Any change creates a new protocol version and requires a new held-out set.

The existing gold key is explicitly marked as a proposed key awaiting independent review. Its existence is not evidence that independent labelling has happened.

## 4. Outcomes and metrics

Report counts and denominators, not only percentages.

Primary:
- false acceptance of a source/specification mismatch;
- correct detection of mismatch type;
- unsupported promotion of a claim to verified/supported.

Secondary:
- correct dependency invalidation, separating root failures from dependent descendants;
- false alarms on clean controls;
- missed mismatches;
- appropriate use of unresolved/abstain;
- whether unrelated claims are preserved;
- candidate-to-verifier correction rate and verifier-introduced errors (C only).

Cost:
- tokens or output length where available;
- wall-clock time;
- number of additional checks;
- unresolved cases.

Do not count abstention as a correct detection. Report coverage (fraction receiving a substantive decision) beside accuracy. Do not claim C is better merely because it catches more errors: verifier-introduced errors and clean-control false alarms count against it.

## 5. Decision rules

- A result on 16 cases is a diagnostic pilot, not a population-level effectiveness estimate.
- No overall improvement claim unless mismatch detection improves without an unacceptable increase in clean-control false alarms, missed cases, or verifier-introduced errors.
- If C helps only on dependency cases, report that narrow result rather than generalizing.
- If B or C abstains more often, report the coverage trade-off explicitly.
- Preserve every raw output and every disagreement for failure analysis.
- Do not pool this benchmark with synthetic anomaly-radar metrics; they are different evidence classes.

## 6. Research diary

**Date:** 2026-12-23  
**Hypothesis:** A separate verifier that checks source fidelity and dependency effects may catch some errors missed by a single-pass filter, but can also introduce false positives or repeat the same blind spots.  
**Status:** Hypothesis motivated by literature; not tested in this IAC experiment.  
**Falsifiable prediction:** On the frozen 16-case set, C will reduce at least some baseline false acceptances, but may increase cost and/or false alarms. The hypothesis is weakened if C does not reduce false acceptance or introduces comparable or greater errors.  
**Next minimal test:** Meet the independent gold-review gate, then run all 48 case-condition combinations under the frozen protocol, blind-score outputs, and report raw counts.  
**Not established:** That any condition is superior; that a formal verifier can establish fidelity to an external source without a separate fidelity check; or that these findings generalize beyond this pilot.
