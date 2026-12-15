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