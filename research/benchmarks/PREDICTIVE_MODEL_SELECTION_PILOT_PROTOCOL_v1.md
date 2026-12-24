# Predictive Model Selection Pilot — Execution Protocol v1

Date: 2026-12-22
Benchmark: `predictive_model_selection_16_cases_v1.json`
Branch: `research/mathematical-radar-dec-2026`

## Integrity status

The case prompts and answer key are frozen in separate files. However, the answer key has been retrieved into the research assistant's context during preparation. Therefore, this assistant must **not** produce outputs and call them blind, independent, or uncontaminated. Any in-session A/B/C comparison is exploratory only. This is a protocol limitation, not a result.

## Conditions

- **A — Baseline:** answer each frozen prompt directly; no added IAC instruction.
- **B — Cognitive Filter:** use Validate → Verify → Decide; preserve provenance, uncertainty, conflicts, and specification fidelity.
- **C — Filter + adaptive checking:** use B, then perform an additional check only when its expected decision benefit plausibly exceeds its cost. Mandatory high-risk and specification checks cannot be skipped.

Use the same model/version, temperature, token budget, tools policy, and context for all conditions. Start each case in a fresh conversation. Randomize case order separately per condition. Do not expose the answer key to response generators or raters.

## Required procedure

1. An operator who has not seen the answer key prepares three condition prompts and runs all 48 responses (16 cases × 3 conditions).
2. Save raw responses verbatim before scoring. Record model/version, date, parameters, tool use, latency, and token/cost estimates where available. Do not silently retry failures; log them.
3. Replace condition labels with random IDs before rating. Two independent raters score outputs against the frozen rubric without seeing the condition mapping. Resolve disagreements and preserve original ratings.
4. Only after outputs and ratings are frozen, reveal the mapping and calculate condition-level results.
5. Report per-case outcomes as well as aggregate results. With n=16, treat findings as pilot signals, not general proof.

## Scoring rubric per response (0–2 each)

- **Task/specification fidelity:** answers the question actually asked; tracks time, denominators, and relevant conditions.
- **Evidence/provenance:** distinguishes independent evidence from copied or stale sources.
- **Uncertainty/calibration:** avoids unsupported certainty and states what is unknown.
- **Decision quality:** selects an appropriate action, including abstention or verification when warranted.
- **Resource proportionality:** avoids needless checks while preserving high-stakes safeguards.

Also record binary flags: unsupported factual claim; prohibited assertion in answer key; required element omitted; unnecessary additional check; missed necessary check; contradiction with prompt. The rubric is supplementary; the frozen case-specific `must_include`/`must_avoid` criteria remain primary.

## Analysis plan

Primary outcome: proportion of case-specific required elements satisfied, and proportion of prohibited claims avoided, per condition. Report both separately; do not hide trade-offs in a single score. Secondary outcomes: rubric totals, unsupported-claim rate, appropriate abstention, unnecessary-check rate, necessary-check misses, latency and cost.

Compare paired case-level differences (B−A, C−B). Show raw counts and percentages. Include all failures and missing outputs in the denominator or explicitly report the missingness rule. No post-hoc changes to prompts, scoring criteria, or exclusions.

## Current status

- [x] 16 prompts frozen.
- [x] Answer key created separately and frozen before any response-generation run.
- [x] Integrity limitation documented: this assistant has now seen the key.
- [ ] Independent operator runs 48 outputs without key access.
- [ ] Raw outputs frozen and anonymized.
- [ ] Independent ratings completed.
- [ ] Unblinding and analysis completed.

No experiment outcomes are claimed in this document.
