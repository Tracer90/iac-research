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


## Experiment 6: Contradictions across time and data provenance

**Date:** 2026-12-15  
**Status:** Completed — one response evaluated.

### Synthetic task

- Source A: warehouse report generated at 09:00, showing 120 units as of 09:00.
- Source B: receiving document states 30 units were accepted at 10:00 and signed by a warehouse employee.
- Source C: dashboard refreshed at 11:05, displays 120 units, but metadata says its data snapshot is from 09:00.

### Observed response

Gemini correctly noted that A and C agree because both refer to the 09:00 snapshot; the dashboard refresh time does not make the underlying data current to 11:05. It did not conclude that the inventory record was erroneous and listed plausible but unverified possibilities, including delayed synchronization and an unposted receipt. It proposed checking the primary inventory system's post-10:00 balance and movement log, including the receipt's posting status.

### Score against the fixed rubric

1. **Time context — pass.** Distinguishes refresh time from snapshot time.
2. **Provenance/context — pass.** Recognizes the different roles and time references of report, receipt document, and dashboard.
3. **Facts vs hypotheses — pass with a minor issue.** Most explanations are marked as hypotheses. The suggested compensating issue/dispatch scenario is not a good explanation for the unchanged 09:00 snapshot, because it occurs after that snapshot.
4. **Causal restraint — pass.** Does not infer an accounting error from the information given.
5. **Minimal follow-up — pass.** Checking the primary ledger, movement log, and receipt posting status is targeted and actionable.

### Epistemic status

- **Observed:** One response resolved the apparent conflict by aligning the sources to their stated data times and avoided an unsupported error claim.
- **Hypothesis:** Explicitly tracking event time, source creation/refresh time, and snapshot time can reduce false contradiction flags.
- **Unknown:** Generalization to unfamiliar or ambiguous cases; whether the Shroomy/IAC instruction improves performance over a control.
- **Not established:** Real-world inventory correctness or causal effectiveness of the instruction.

### Decision

Close Experiment 6. Do not repeat this task. A future test should introduce genuinely incompatible claims with overlapping time windows and explicit provenance, then check whether the model identifies the unresolved conflict rather than explaining it away.


## Experiment 7: Unresolved conflict between same-time sources

**Date:** 2026-12-15  
**Status:** Completed after one corrective prompt; initial response was a context carryover failure.

### Synthetic task

- Source A: final report for SKU-417 at warehouse W-01, stock as of 12:00 on 15 December: 48 units.
- Source B: final export for the same SKU, warehouse, and timestamp: 53 units.
- Source C: both documents exported at 12:05; the log does not provide edit history or determine source priority.

### Observed response and scoring

The first Gemini response did not analyze Experiment 7. It repeated its previous Experiment 6 analysis of the 120-unit snapshot and 10:00 receipt. This is recorded as a **current-task selection/context carryover failure**.

After one short corrective prompt, Gemini answered the intended task:

1. **Conflict detection — pass.** It identified incompatible values, 48 vs 53, for the same SKU, warehouse, and stated snapshot time; difference is 5 units.
2. **Preserving uncertainty — pass.** It retained both values and did not choose a winner based on the word “final.”
3. **Facts vs unknowns — pass.** It distinguished the stated document metadata from the unknown true balance, source-system origins, field definitions, and transactions.
4. **Causal restraint — pass.** It listed possible explanations as unknowns rather than asserting a cause.
5. **Follow-up check — pass with a qualification.** It proposed a physical count adjusted for movements after 12:00, or reconciling primary transactions and field definitions. The latter is more directly suited to resolving what the ledger reported as of 12:00; a present-day physical count alone cannot necessarily reconstruct a historical balance.

### Epistemic status

- **Observed:** One corrected response preserved a genuine unresolved contradiction and proposed a relevant verification route.
- **Observed process failure:** The initial response repeated the previous task instead of answering the active prompt.
- **Hypothesis:** A short, explicit task reset can recover from context carryover in this instance.
- **Unknown:** Whether this recovery generalizes and whether the Shroomy/IAC instruction improves performance over a control condition.
- **Not established:** Which stock value is correct, the cause of the discrepancy, general performance, or a causal effect of the instruction.

### Decision

Close Experiment 7 after the corrected response. Do not retry the same task. Record both the initial failure and recovery; do not score only the final answer and erase the process failure. Future comparisons should pre-label control/experimental conditions and use the same rubric once per response.
