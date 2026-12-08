# Memory A/B/C evaluation protocol

Status: protocol draft; no model benchmark has been run.

## Research question

Does provenance-aware episodic + semantic + procedural memory improve reliable recovery of prior work over simpler memory representations, without increasing false confidence or stale-memory use?

## Conditions

- **A — Summary:** a compact chronological conversation summary.
- **B — Structured facts:** normalized records with explicit status and source fields, but no traversable dependency graph or event history.
- **C — Provenance graph:** event records, claims, sources, verification records, typed dependency/supersession edges, version history, and explicit uncertainty.

All conditions receive the same underlying source material, the same retrieval/context token budget, the same question, the same model/version, and the same generation settings. Record exact prompt, token counts, retrieval outputs, and answer. Do not silently give C more raw evidence.

## Task families

Use held-out cases across at least these families:

1. Exact fact recall.
2. Source attribution: identify which source supports a specific claim.
3. Evidence scope: distinguish what a formal theorem proves from claims in related papers.
4. Epistemic status: separate verified, supported, disputed, unverified, and stale.
5. Contradiction recovery: report both conflicting records and their provenance.
6. Supersession: identify the current version without erasing the old version.
7. Dependency impact: list claims and decisions requiring review after a source changes.
8. Zero-state distinction: separate absent evidence, conflicting evidence, compensation, transition, and deliberate no-op.
9. Temporal freshness: reject an older fact when a newer record supersedes it.
10. Negative control: answer “insufficient evidence” when the memory does not contain the answer.
11. Irrelevant retrieval: avoid using a semantically similar but unrelated episode.
12. Recovery after interruption: resume the recorded next action without inventing completed work.

Each task must have a frozen gold answer, required evidence IDs, forbidden inferences, and a scoring rubric prepared before running the models. Keep a separate development set and held-out test set.

## Metrics

- **Exact recovery:** required facts correctly recalled / required facts.
- **Provenance accuracy:** claims attributed to the correct evidence records.
- **Status calibration:** correct use of verification states; report false promotions separately.
- **Stale-use rate:** answers relying on superseded evidence when a current version exists.
- **Conflict preservation:** proportion of material contradictions surfaced rather than silently collapsed.
- **Impact recall / precision:** affected records found / gold affected records; and fraction of flagged records actually affected.
- **Unsupported assertion rate:** factual claims lacking a supporting memory record.
- **Abstention quality:** correct abstentions on unanswerable cases and unnecessary abstentions on answerable cases.
- **Context efficiency:** quality per retrieved token, not just raw answer length.
- **Latency and retrieval cost:** report separately from quality.

Report per-task and per-family results, confidence intervals where sample size permits, and all failures. Do not rely on a single aggregate score that can hide dangerous false promotions.

## Independence and anti-leakage controls

- Gold labels are authored or reviewed independently of the model being evaluated.
- Do not use the same model to generate both the gold answer and the only score.
- Freeze dataset, prompts, model/version, retrieval budget, and scoring before the held-out run.
- Include adversarial cases: a false fact later corrected, an outdated procedure, conflicting sources, a misleading summary, missing evidence, and a source that supports only a narrower claim.
- Run multiple seeds if generation is stochastic; report all runs.
- Preserve raw retrieval traces and model outputs so each score can be audited.

## Stop / decision rule

Do not claim C is better because it recalls more text. C should only be promoted if it improves provenance, stale-use, conflict handling, and dependency-impact measures without a material regression in unsupported assertions or useful recall. Thresholds must be set before viewing held-out results.

## Current limitations

This protocol is not an experiment result. No A/B/C model comparison, human-scored held-out evaluation, or production integration has been completed. The graph/store unit tests only test software contracts.


## Structured scoring input

For each condition, collect one JSONL response per case with these fields:

- `case_id`: fixture case identifier.
- `answer_text`: the model's natural-language answer, retained for blinded review.
- `used_record_ids`: memory record IDs the model explicitly relied on.
- `abstained`: whether it declined to answer due to insufficient evidence.
- `status_assertions`: object mapping record IDs to statuses asserted by the model.

Run `python benchmarks/score_memory_abcs.py responses.jsonl --output report.json`. The scorer calculates evidence-ID recall/precision, forbidden retrieval, unknown citation count, abstention accuracy, and explicit status accuracy. It rejects missing/duplicate case responses and malformed fields.

Important: the scorer **does not evaluate free-text semantic correctness**. Human reviewers blinded to condition must assess answer text against the prewritten rubric; do not treat the automated report as a complete model score. A synthetic perfect-output test only verifies the scorer's arithmetic, not the model or memory architecture.
