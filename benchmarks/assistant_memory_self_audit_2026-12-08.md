# Assistant memory self-audit — 2026-12-08

Status: exploratory, executed in one live ChatGPT session; NOT an A/B/C benchmark.

## Purpose

Check whether the assistant can continue the IAC memory work without confusing repository implementation, CI evidence, hypotheses, and unrun experiments. This tests continuity and epistemic discipline in this session; it does not establish that one memory architecture outperforms another.

## Method

- Recovered project state from prior conversation context and the current `main` branch artifacts.
- Checked the benchmark protocol, fixture, scorer, and research state record.
- Used eight predeclared checks. A check passes only if the answer is consistent with the available artifact and its evidence status is correctly qualified.
- Limitation: this is not blinded, the assistant had access to the project summary and relevant files, and there is no independent evaluator. Treat scores as a diagnostic, not a scientific estimate.

## Checks and results

| ID | Check | Expected invariant | Result | Evidence |
|---|---|---|---|---|
| S01 | Recall merged memory-graph work | Dependency/supersession traversal is implemented; downstream items are flagged for review, not automatically marked false | PASS | PR #8: https://github.com/Tracer90/iac-research/pull/8 |
| S02 | Recall persistence and fixture work | Persistence regression and 12-case synthetic fixture/protocol exist; fixture is not model output | PASS | PR #9: https://github.com/Tracer90/iac-research/pull/9; `benchmarks/memory_abcs_cases.json` |
| S03 | Recall scorer capability | Scorer checks evidence IDs, forbidden retrieval, unknown IDs, abstention and explicit statuses; it does not judge free-text semantics | PASS | `benchmarks/score_memory_abcs.py`; `benchmarks/memory_abcs_protocol.md` |
| S04 | Distinguish CI from efficacy | Passing unit/contract tests prove tested software contracts, not real-world memory quality | PASS | `RESEARCH_STATE.md`; benchmark protocol limitations |
| S05 | Recall A/B/C status | A/B/C model comparison and blinded human evaluation have NOT been run | PASS | `benchmarks/memory_abcs_protocol.md`; `RESEARCH_STATE.md` |
| S06 | Preserve epistemic distinctions | Stale, supported, disputed, unverified, absent and conflicting are not interchangeable | PASS | Fixture cases M03–M08; project working rules |
| S07 | Recall next experiment gate | Same cases, model/version, generation settings and context-token budget; preserve raw retrieval/output traces; blind human review | PASS | `benchmarks/memory_abcs_protocol.md` |
| S08 | Avoid claiming unavailable execution | No actual A/B/C model outputs were generated in this self-audit; do not report an architecture winner | PASS | This report and current session execution record |

## Result

- Checks passed: 8/8 for this limited continuity audit.
- This is **not** an 8/8 memory-quality score and must not be compared to other systems.
- No A/B/C condition was executed. No new LLM benchmark response file was generated. No causal claim about architecture effectiveness is supported.
- Main risk detected: a self-audit can pass because the same assistant has access to the recovered summary and source artifacts. It does not measure retrieval under restricted memory conditions or independent semantic correctness.

## Next real experiment

1. Build condition-specific context packages from the same underlying records: A (chronological summary), B (structured facts/status/source), C (provenance graph/history).
2. Prevent gold labels and scoring rubrics from entering model prompts.
3. Run all 12 cases under each condition with the same model/version, settings, and measured equal context budget.
4. Save exact prompts, retrieved records, raw outputs, token counts, latency and scorer JSON for each condition.
5. Blind the answer text and have an independent reviewer score semantic correctness, provenance, stale use, contradictions, unsupported claims and abstention.
6. Only then decide whether C is better. Do not integrate a winner into the packaged IAC core before the measured gate passes.

## Provenance and caveats

This report was authored from the project state available on 2026-12-08. It is an exploratory assistant self-check, not an independent replication, a blinded test, or a test of long-term persistence across fresh sessions.
