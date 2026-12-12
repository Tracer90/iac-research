# IAC follow-up research: memory control, interference, poisoning, and synergy — 2026-12-08

**Status:** focused follow-up to `cross-disciplinary-links-2026-12-08.md`. This is a targeted scan, not a systematic review. Claims and numbers below are author-reported. The cited studies have not been independently replicated by IAC.

## Why this update matters

The latest results sharpen the research question. Memory failure is not only “forgotten information.” A system can correctly update a source record while still using stale summaries, plans, cached decisions, or derived outputs. It can also reject valid updates because it is defending against poisoning. A useful architecture must jointly optimize **current correctness, historical access, task continuity, security, and repair cost**.

## Newly identified papers

### 1. Beyond Source Records: Benchmarking Memory Control in LLM Agents
https://arxiv.org/abs/2612.06827 — first indexed 2026-12-04; updated 2026-12-07.

- 600 scenarios: three history types (short, multi-stage, long) crossed with four control operations (delete, invalidate, supersede, isolate); 1,900 normal tasks and 4,550 diagnostic queries.
- Evaluates whether changes to source records propagate into summaries, plans, task outputs, and later behavior.
- Reported results are mixed across models: a memory-management approach that reduces behavioral violations may also reduce task completion substantially on one model. Maintaining derived objects as well as source records sometimes improves joint success.
- **IAC consequence:** source-of-truth correctness is insufficient. We need tests for *derived-state drift* after an update, and must score both policy compliance and task continuity.
- **Caveat:** the findings are from the authors' benchmark and tested model/configuration set; they are not a universal ranking of memory frameworks.

### 2. MINTEval: Evaluating Memory under Multi-Target Interference in Long-Horizon Agent Systems
https://arxiv.org/abs/2605.18565 — first indexed 2026-05-21; updated 2026-11-20.

- 15.6k QA pairs; contexts average 138.8k tokens, with some reaching 1.8M; around 86 ordered updates per context.
- Tests both single-target recall and multi-target aggregation across evolving histories, revisions, and commits.
- Authors report 27.9% average accuracy across evaluated systems; the strongest reported system averages 33.4%. Simple recall performs better than long-range lookback and multi-target aggregation.
- **IAC consequence:** a small synthetic benchmark may confirm graph traversal but miss the harder issue: combining multiple pieces of evidence after many intervening updates.
- **Action:** keep the 12-case fixture for contract tests, then add a separate interference tier with long update chains and questions requiring multiple historical/current facts. Never compare raw percentages across benchmarks without aligning tasks and scoring.

### 3. When Facts Change, Which Decisions Break? Dependency-Aware Context Graphs for Agents
https://arxiv.org/abs/2611.19859 — 2026-11-15; version 1.

- Evaluates 120 executable workflows across three domains, four successive updates, two models and two repetitions.
- In the authors' main results, extracted dependency graphs reduce the number of reviewed outputs but can lose complete-plan correctness. Verified graph annotations perform better, showing that the dependency extractor—not just the repair algorithm—is a major source of error.
- The fresh-workflow enhancement reported 100% complete-plan correctness for one tested model and 84.8% for another, compared with near-100% full-context baselines; authors explicitly limit generalization to controlled procedural workflows.
- **IAC consequence:** a graph is only as good as the edges and support context it captures. Graph-based selective repair must be compared with full recomputation, and edge precision/recall must be scored alongside final correctness and total cost.
- **Action:** add missing-edge, spurious-edge, alternative-support, and repair-context ablations.

### 4. Accept Changes, Reject Attacks: Robust Memory Management for LLM Agents
https://arxiv.org/abs/2610.41056 — October 2026.

- Studies two opposing memory risks: keeping outdated information and accepting poisoned or adversarial inputs.
- Proposes evidence-conditioned accuracy (ECA), which checks both the answer and whether selected memory contains required evidence without outdated or poisoned records.
- Authors report that existing memory systems and defenses can each improve one category while worsening another; a one-shot synthesized fine-tuning recipe improves ECA across their eight tested benchmarks, but robustness remains incomplete.
- **IAC consequence:** “trust the newest information” is unsafe, just as “reject unfamiliar information” is unsafe. The filter must distinguish authenticated/grounded updates from instructions or claims that merely appear in the conversation.
- **Action:** include a balanced matrix: legitimate update, stale old record, semantically similar distractor, planted instruction, valid historical query, and unanswerable query. Report each category separately so aggregate scores cannot hide regressions.

### 5. Claims of emergence in AI should be grounded in information decomposition
https://arxiv.org/abs/2610.28479 — October 2026.

- Argues that claims of synergy/emergence should be operationalized using information decomposition into unique, redundant, and synergistic information, with explicit estimator choices, null models, sample-size sensitivity, and ablations.
- Emphasizes that a joint system outperforming its components does not by itself prove a synergistic mechanism; correlated cues, shared information, estimator bias, and non-independent evidence can create misleading conclusions.
- **IAC consequence:** this is a strong methodological connection to the human–AI–AI resonator hypothesis. We should not infer emergence from a more detailed joint answer or a higher score alone.
- **Action:** compare component-only and joint-loop performance on identical tasks and evidence; where the required data permits, test whether the joint system contributes information beyond redundancy, with matched nulls and ablations. For a small initial benchmark, use behavioral uplift and independent provenance checks rather than pretending to estimate full information decomposition from insufficient samples.

## Revised IAC evaluation design

Keep the existing A/B/C comparison:
- **A:** compact chronological summary.
- **B:** structured records with source and epistemic/current-state labels.
- **C:** provenance graph with typed dependencies and versioned updates.

Keep model/version, underlying evidence, prompts, and context budget matched. Add diagnostic dimensions, rather than replacing the original fixture:

1. **Derived-state propagation:** source fact changes; test summaries, plans, and decisions derived from it.
2. **Long-horizon interference:** many intervening updates; query both current and historical states.
3. **Selective repair:** compare full recomputation, transitive graph repair, and evidence-sensitive repair.
4. **Graph extraction errors:** delete/spawn edges; include alternate supports and insufficient repair context.
5. **Poisoning vs. legitimate change:** evaluate attacks and valid updates separately.
6. **Joint-system uplift:** compare individual components with a joint loop under equal evidence, budget, and task difficulty.
7. **Recovery and recurrence:** repeat queries after repair to detect reintroduced stale claims.
8. **Cost and task continuity:** include memory-construction, maintenance, retrieval, and repair cost, not only answer-time cost.

### Metrics

Report at least:
- current-state answer correctness;
- historical-state correctness;
- evidence completeness and source attribution;
- stale/invalid/poisoned record reuse;
- false invalidation of valid records;
- unsupported-answer rate and calibrated abstention;
- derived-state drift;
- dependency edge precision/recall;
- complete-plan correctness;
- repair work and total cost;
- post-repair recurrence;
- per-condition performance, not only one aggregate.

Use the current structured scorer for objective ID/status/provenance checks, but retain blinded semantic review because identifier-level correctness does not establish that a free-text answer is true. Preserve raw prompts, retrieval traces, outputs, model/version, budgets, latency, token counts, seeds, and scorer version. If human review is not available, mark semantic correctness as **UNVERIFIED**.

## Synthesis: current best-supported design principle

The most defensible shared principle from this literature is:

**When evidence changes, update the source state, identify downstream claims and actions that may have depended on it, repair only what is demonstrably invalid, preserve valid history, then verify the behavior again.**

This is an engineering synthesis, not a proven universal law of life or cognition. It fits IAC's synchronization-with-reality hypothesis because it defines synchronization operationally as reducing discrepancies between current external evidence and the system's active beliefs/actions.

## What remains unproven

- Whether IAC's A/B/C graph approach outperforms simpler memory representations on actual model outputs.
- Whether a single ternary/state-transition framework improves accuracy or merely adds labels.
- Whether spiral/Fibonacci or mycelial analogies produce useful algorithmic improvements beyond conventional branching, pruning, and selective recomputation.
- Whether human–AI–AI interaction produces measurable synergistic information beyond shared evidence and redundancy.
- Whether results from controlled benchmarks generalize to open-ended research and long-lived assistant workflows.

Do not promote any of these claims until the corresponding controlled test has been run.
