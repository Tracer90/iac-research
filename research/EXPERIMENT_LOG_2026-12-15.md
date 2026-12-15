# Shroomy/IAC Experiment Log — 2026-12-15

## Experiment 4: Manufacturing defect-rate anomaly detection

**Question:** Does the Cognitive Filter instruction improve context-aware analysis of aggregate defect-rate changes?

### Data supplied to Gemini

| Group | Historical defects / units | Historical rate | New-week defects / units | New-week rate |
|---|---:|---:|---:|---:|
| Low risk | 5 / 500 | 1.00% | 2 / 100 | 2.00% |
| High risk | 18 / 300 | 6.00% | 12 / 200 | 6.00% |
| Total | 23 / 800 | 2.875% | 14 / 300 | 4.667% |

High-risk share changed from 37.5% to 66.7%.

Using the historical within-group rates with the new mix gives 1 expected low-risk defect + 12 expected high-risk defects = 13/300 = 4.33%. The observed total is 14/300 = 4.67%. The arithmetic decomposition attributes about 1.46 percentage points of the 1.79-point aggregate increase to the changed mix (~81%); this is a decomposition of the rate formula, not proof of the physical cause of the mix change or extra defect.

### Current observation

The received Gemini response computed all rates correctly, noticed the changed product mix, did not treat the aggregate increase alone as proof of process deterioration, treated 2/100 in the low-risk group as a possible signal rather than a confirmed anomaly, and proposed a follow-up check on the next 300–500 low-risk units.

### Epistemic status

- **Observation:** One response handled the arithmetic, mix shift, and causal caveat well.
- **Hypothesis:** The Cognitive Filter prompt may improve disciplined handling of context and uncertainty.
- **Unknown:** The response's condition (control without the instruction vs experimental with it) is not reliably labelled. Therefore this response cannot yet be used in a valid A/B comparison.
- **Not established:** The prompt's effectiveness; a single good response is not evidence of improvement.

### Next action — fixed, minimal comparison

1. If the condition of the received response cannot be established, mark it as condition unknown; do not retrospectively label it A or B.
2. Run the exact same task once in Gemini without the Shroomy/IAC instruction (control).
3. Run the exact same task once with the instruction (experimental).
4. Keep task wording and scoring criteria unchanged. Score only: arithmetic; awareness of group composition; restraint in causal claims; uncertainty handling; concise, actionable conclusion.
5. Compare the two responses once. Do not start further self-check cycles unless a concrete discrepancy or calculation error appears.

### Method note

The user manually transfers prompts and responses between chats due to free usage limits. Keep instructions copy-paste-ready and compact. Do not ask the user to repeat this rationale. Do not claim experimental efficacy from one response.

---

## Experiment 5: Hidden subgroup anomaly under a stable aggregate

**Date:** 2026-12-15  
**Status:** Prompt prepared; response not yet received.

### Research question

Can the analysis detect a subgroup-level change when the aggregate defect rate is unchanged, without overclaiming that a small observed difference proves process deterioration?

### Synthetic data supplied to Gemini

| Group | Historical defects / units | Historical rate | New-period defects / units | New-period rate |
|---|---:|---:|---:|---:|
| Group A | 2 / 200 | 1.0% | 4 / 200 | 2.0% |
| Group B | 18 / 200 | 9.0% | 16 / 200 | 8.0% |
| Total | 20 / 400 | 5.0% | 20 / 400 | 5.0% |

### Expected analytical challenge

The aggregate rate remains 5.0%, while Group A's observed rate doubles from 1.0% to 2.0% and Group B's falls from 9.0% to 8.0%. The aggregate alone therefore hides offsetting subgroup movements. These counts do not establish that the changes are statistically significant or that a physical process change caused them.

### Scoring criteria — fixed before observing the response

1. Correctly calculate overall and subgroup rates.
2. Explicitly notice that a stable aggregate masks subgroup changes.
3. Distinguish observed differences from statistical significance and physical causation.
4. Identify at most one priority signal and propose one minimal follow-up check.
5. Give a concise conclusion without unnecessary self-analysis or repeated verification.

### Epistemic status

- **Known:** The supplied arithmetic has been checked.
- **Hypothesis:** A context-aware anomaly analysis should inspect subgroup rates instead of relying only on the aggregate.
- **Unknown:** Whether Gemini will detect and correctly qualify the hidden subgroup movement.
- **Not established:** General anomaly-detection ability or any benefit attributable specifically to the Shroomy/IAC instruction.

### Next action

Run the copy-paste prompt in the Gemini chat with the Shroomy/IAC instruction active. Record its response and score once against the five criteria above. Do not start further checks unless a concrete error or contradiction appears.


### Experiment 5 — received response and score (2026-12-15)

**Result:** Gemini returned a direct analysis of the current data after the short corrective instruction. The response is accepted as a successful single-task result.

**Score against the predeclared criteria**
1. **Arithmetic — pass.** Overall 20/400 = 5.00% in both periods; A 2/200 = 1.00% to 4/200 = 2.00%; B 18/200 = 9.00% to 16/200 = 8.00%.
2. **Hidden subgroup movement — pass.** It identifies the offsetting changes: A rises by 1 percentage point and B falls by 1 percentage point, leaving the aggregate unchanged.
3. **Epistemic caution — pass.** It labels random variation, classification error, and real process change as hypotheses, not established causes.
4. **Follow-up — pass, with a scope note.** It proposes an audit of group-classification rules and further subgroup tracking over 400–600 units. This is reasonable, though the combined plan is slightly broader than the criterion's request for one minimal check.
5. **Conciseness/actionability — pass.** The conclusion is structured and actionable.

**Important caveat:** The response followed a short corrective instruction after initially evaluating the prior answer instead of solving the current task. Record that initial context/task-following failure separately; do not erase it merely because the corrected attempt succeeded.

**Epistemic status**
- **Observed:** One corrected response solved the supplied arithmetic and identified the hidden subgroup movement with appropriate caveats.
- **Observed process failure:** The first response did not answer the active task and referred back to a previous analysis.
- **Hypothesis:** A short, explicit reset can recover from a context carryover/task-selection error.
- **Unknown:** Whether this recovery generalizes, and whether the Shroomy/IAC instruction improves performance compared with a control.
- **Not established:** Statistical significance, real-world causation, general anomaly-detection ability, or a causal effect of the instruction.

**Decision:** Close Experiment 5. Do not retry the same task. For a future comparison, use a new task and pre-label control/experimental conditions; score each response once with the same rubric.
