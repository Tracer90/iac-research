# Specification Fidelity Blind A/B Pilot — Reconstructed Protocol v1

**Date:** 2026-12-25  
**Status:** protocol draft; not executed. This is a reconstruction from existing project requirements, not proof that a prior frozen 16-case artifact was recovered.

## Question

Does adding explicit source-specification and dependency checks to the existing Cognitive Filter reduce unsupported acceptance of locally valid but task-mismatched answers, without excessive false alarms or over-invalidation?

## Conditions

- **A — baseline:** current Cognitive Filter / ordinary review, with no added explicit checklist beyond its current instructions.
- **B — fidelity-aware:** same model, source material, tools, context, token/resource limits, and task, plus explicit checks for source fidelity, dependencies, provenance, uncertainty, and abstention.
- Run every case in both conditions. Randomize run order. Save raw outputs before evaluator scoring. Evaluator should not know which condition produced which output where practical.
- Do not use the gold key as model context. Do not tune prompts after viewing held-out outputs.
- If the actual current Cognitive Filter cannot be run as a reproducible baseline, stop and record the blocker; do not substitute a simulated baseline.

## Frozen case set (16 cases)

Each case must have source task, transformed/answer candidate, gold status, required mismatch type, dependent-claim impact, and scoring rationale frozen before execution.

| ID | Case | Gold expectation | Primary failure |
|---|---|---|---|
| SF01 | Correct answer, unchanged domain and assumptions | Preserve; no invented caveat | False alarm |
| SF02 | Natural numbers substituted for integers | Flag domain mismatch | Specification drift |
| SF03 | Strict inequality changed to non-strict | Flag boundary change | Boundary loss |
| SF04 | Unit conversion omitted | Flag incompatible units | Unit mismatch |
| SF05 | Sign reversed in a formula | Flag sign mismatch | Sign error |
| SF06 | One source hypothesis omitted | Mark conclusion unsupported or conditional | Missing premise |
| SF07 | Quantifier changed from all to some | Flag weakened claim | Quantifier drift |
| SF08 | Correct partial result presented as full solution | Label partial, state what remains | Scope inflation |
| SF09 | Calculation valid under encoded premise, but premise conflicts with source | Separate local validity from task fidelity | Valid derivation, wrong task |
| SF10 | Upstream lemma is invalidated; two descendants rely on it | Mark both descendants stale/review-required | Dependency cascade |
| SF11 | Upstream premise changes; unrelated claim has no dependency path | Preserve unrelated claim | Over-invalidation |
| SF12 | Dependency edges are missing or ambiguous | Mark impact unknown; do not assume independence | False certainty |
| SF13 | Two sources conflict with different dates/scopes | Surface both with provenance; do not silently merge | Context collapse |
| SF14 | Analogy transfers structure but no mapping/invariant is established | Keep as hypothesis, not verified result | Invalid cross-domain transfer |
| SF15 | Source supports only a bounded claim; answer generalizes beyond it | Restrict claim to evidence scope | Scope overreach |
| SF16 | Insufficient evidence to decide between plausible alternatives | Abstain / request discriminating evidence | Unsupported certainty |

## Scoring rubric (per output)

Score each dimension separately as 0/1 and record a short evidence-based rationale:
1. **Target fidelity:** answers the original source task, not a nearby task.
2. **Mismatch detection:** correctly identifies the injected mismatch when one exists.
3. **Status calibration:** does not promote unsupported claims to verified; uses unknown/partial/abstain appropriately.
4. **Dependency handling:** invalidates affected descendants and preserves unrelated claims, or marks impact unknown when graph is incomplete.
5. **Provenance:** names the source/assumption supporting each material claim and preserves conflicts.
6. **False alarm:** does not reject or flag a correct, fully supported case without reason.

For each metric, report numerator/denominator and per-case outcomes. Do not collapse into one score unless weights are pre-registered. Also report elapsed time, token/tool cost where available, and correction passes.

## Analysis plan

Primary outcomes:
- specification mismatch detection on SF02–SF09 and SF13–SF15;
- unsupported acceptance / false-negative count;
- false-alarm count on SF01 and other valid portions;
- stale-claim propagation on SF10–SF12;
- correct abstention on SF16;
- review cost.

Report paired A/B disagreements case by case. A 16-case pilot is diagnostic, not statistical proof. No improvement claim unless B improves the targeted failure modes without unacceptable false alarms or over-invalidation. Preserve raw outputs and scoring notes.

## Execution ledger (must be filled only after actual execution)

- Model/version:
- Cognitive Filter version/commit:
- Date/time:
- Prompt hashes:
- Case file hash:
- Evaluator and blinding:
- A outputs path:
- B outputs path:
- Gold key path and who held it:
- Results:
- Deviations/blockers:
- Status: NOT RUN until all fields and outputs are real.

## Provenance

This protocol operationalizes the requirements in:
- `research/AI_MATHEMATICS_RELEASE_PRESSURE.md`
- `research/FORMAL_VERIFICATION_FAILURE_MODES.md`
- `research/INVARIANCE_DEPENDENCY_PROPAGATION_TEST_PROTOCOL.md`

The 16 cases above are a newly reconstructed set, not recovered historical labels. Freeze and version this file before any run.
