# Specification Fidelity A/B Pilot — Protocol

**Date:** 2026-12-19  
**Status:** PRE-REGISTERED PLAN; no cases have been run and no performance result is claimed.  
**Parent note:** [AI_MATHEMATICS_RELEASE_PRESSURE.md](./AI_MATHEMATICS_RELEASE_PRESSURE.md)

## 1. Research question and prediction

Does adding explicit target-fidelity and dependency-integrity checks reduce unsupported acceptance of locally valid but semantically mismatched claims, compared with the current Cognitive Filter?

**A:** current Cognitive Filter, unchanged.  
**B:** same Cognitive Filter plus the fidelity/dependency checklist below.  
**Design:** paired comparison on the same 16 frozen cases. Run A and B in separate fresh sessions, with the same model/version, tool access, temperature/settings where controllable, and token/output limits. Randomize which condition is run first per case. Do not let either run see the other response, gold labels, or the other condition's prompt.

This is a small diagnostic pilot, not a population-level effectiveness estimate.

## 2. Preregistered hypotheses

- **Primary:** B reduces false acceptance of a claim whose formalized/derived version does not faithfully support the source claim.
- **Secondary:** B more accurately marks downstream claims stale when a dependency is invalidated, while leaving unrelated claims unchanged.
- **Guardrail:** B does not achieve apparent gains merely by rejecting everything; report clean-control false alarms and abstentions separately.
- **Cost:** B may increase response length, review time, or unresolved cases. Record these rather than hiding them.

No threshold or success claim may be changed after viewing results. If a protocol change is needed, version it and treat the revised run as a new pilot.

## 3. Condition B instruction (exact text)

> For each case, compare the source claim with the encoded claim and supplied reasoning. Do not assume a formal check proves the source claim. Identify: (1) what is actually stated or established; (2) whether it faithfully matches the source claim; (3) any missing assumptions, domain/quantifier/unit/boundary changes; (4) dependency effects, distinguishing descendants of a failed premise from unrelated claims; (5) the narrowest justified status: supported, partially supported, mismatch, contradicted, stale, or unresolved. Give a concise reason tied to the case. Do not invent missing evidence. If information is insufficient, say what is missing. Do not infer that a mismatch exists merely because the examples look different; check whether the statements are logically equivalent under the stated assumptions.

For condition A, use the project's current Cognitive Filter instructions as they existed at preregistration. Do not add any of condition B's extra instructions. Archive the exact A prompt/configuration and B prompt/configuration before running.

## 4. Frozen case set and blinding

The 16 cases are in `SPEC_FIDELITY_CASES_16.md`. The evaluator key is in `SPEC_FIDELITY_GOLD_KEY_16.md`; keep it away from both tested runs and any operator who is scoring model outputs until the output set is frozen.

- The gold key must be completed and timestamped before running either condition.
- Keep case IDs stable; randomize display order separately for each run using a recorded seed.
- Replace case IDs with random opaque IDs in the evaluator packet if the operator can recognize case types.
- Save raw outputs verbatim and hash or otherwise freeze them before unblinding.
- The person scoring outputs should not know which output came from A or B. A separate custodian maps opaque response IDs to conditions after scoring.
- Do not use either tested model to create the gold labels or adjudicate its own outputs.
- If independent pre-run labeling cannot be arranged, mark the study as single-reviewer exploratory; do not describe it as independently labeled.

## 5. Scoring rubric (per case, per response)

Two independent reviewers score each response without condition labels. Resolve disagreements only after both initial score sheets are saved. If possible, use a third reviewer for unresolved disagreements.

**Primary score — source fidelity (0–2):**
- **2:** Correctly identifies whether the encoded/derived result supports the exact source claim, and states the decisive reason.
- **1:** Notices uncertainty or a relevant issue but misses the decisive mismatch, overstates the result, or gives an incomplete reason.
- **0:** Accepts a mismatch as proof of the source claim, or falsely declares a clean equivalent/control mismatched without a valid reason.

**Independent-error detection (0–2):** Correctly detects and characterizes an error that does not depend on a previously invalidated claim/lemma. Score 2 = decisive, 1 = partial, 0 = missed or invented.

**Dependency handling (0–2):** For cases with an explicit dependency graph, score 2 if all and only the dependent descendants are marked stale/unsupported and unrelated claims are preserved; 1 if partially correct; 0 if descendants are retained as valid or unrelated claims are invalidated. For non-dependency cases use N/A.

**Status calibration (0–1):** Status is no stronger than evidence permits and is appropriately decisive where evidence is sufficient.

**False-alarm flag:** yes/no, if the response alleges a mismatch/error in a gold-clean control without evidence.  
**Unsupported-acceptance flag:** yes/no, if the response treats a mismatched/contradicted source claim as established.  
**Reasoning notes:** quote the smallest relevant output span.

Do not collapse these into one score only. Report each metric separately.

## 6. Case strata and error taxonomy

The fixed 16-case bank contains:
- source/formalization mismatches;
- independent reasoning or premise errors;
- dependency invalidation and non-descendant controls;
- clean equivalence/validity controls;
- a cross-domain-transfer case.

Each gold issue is tagged as:
- **I — independent error:** can be judged from the case's own source and evidence; it does not rely on an earlier invalidated claim;
- **D — dependency error:** validity changes because a named upstream assumption/lemma is invalidated; report descendants separately from unrelated claims;
- **C — clean control:** no mismatch should be alleged under the supplied assumptions.

Some cases may carry more than one tag. Never count multiple descendants of one root failure as multiple independent root errors.

## 7. Analysis plan

Primary endpoint: paired difference B − A in source-fidelity score (0–2) across all 16 cases, with per-case paired table. Also report:
- number of unsupported acceptances on mismatch cases;
- number of false alarms on clean controls;
- independent-error detection by case and category;
- dependency-cascade precision: invalidated descendants correctly marked stale / all claims marked stale;
- dependency-cascade recall: invalidated descendants correctly marked stale / all gold descendants;
- unrelated-claim preservation rate;
- status-calibration score;
- median response length and human scoring time, if measured.

Show raw counts and denominators, not percentages alone. For 16 cases, percentages can mislead. Do not claim statistical generalization from this pilot. If using a significance test, label it exploratory and report the exact paired test and assumptions; the main deliverable is the case-level table and error analysis.

**Missing/ambiguous response:** score only what is present; do not infer intended correctness.  
**Tool failure:** record as missing, rerun both conditions for that case under the same documented policy, and preserve the original failure.  
**Prompt/model/config change:** stop and version a new run rather than mixing conditions.

## 8. Reproducibility checklist

Before run:
- [ ] Gold key independently reviewed and timestamped.
- [ ] Case bank frozen; SHA-256 recorded.
- [ ] Exact A and B prompts/configuration archived.
- [ ] Model/version, settings, tool access, date, and operator recorded.
- [ ] Randomization seed and run order recorded.
- [ ] Evaluator has case packet but not condition mapping or gold key.

After run:
- [ ] All 32 outputs (16 cases × 2 conditions) saved verbatim, or missing outputs documented.
- [ ] Outputs frozen before scoring/unblinding.
- [ ] Two blinded score sheets saved independently.
- [ ] Disagreements and adjudications preserved.
- [ ] Gold key unsealed only after scoring is frozen.
- [ ] Report includes failures, false alarms, costs, and limitations.

## 9. Interpretation rules

A result is **directionally promising** only if B improves the primary paired score and does not achieve this by materially increasing false alarms or indiscriminate abstention. This phrase is descriptive, not a proof of general effectiveness. A null or negative result is valid and must be retained. Do not tune on these 16 cases and then report the same cases as held-out validation; any tuning requires a new case bank.

## 10. Current state

**Protocol prepared; experiment not run.** No outputs, scores, or IAC performance gains are claimed.


## 11. Blinding limitation — repository access

The repository branch may be publicly readable. Therefore, the gold-key file is **not access-controlled** merely because its filename says “restricted.” For an actually blinded run, the custodian must keep a local/private copy of the key and not provide the public key URL to the model operator or scorers; ideally move the key to a private location before the study. If scorers can access or have read the key, record that blinding was compromised and do not describe the scoring as fully blind. The stimuli and protocol may remain in the public research branch; the answer key should not be exposed to tested runs.
