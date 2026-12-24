# Blind Direction Selection: External Benchmark Scan and First Priority

**Date:** 2026-12-24  
**Status:** RESEARCH SCAN COMPLETE; NEW BLIND RUN NOT YET EXECUTED  
**Branch:** research/blind-direction-selection-dec-2026  
**Protocol:** `research/benchmarks/BLIND_DIRECTION_SELECTION_PROTOCOL_v1.md`

## Decision

**First direction: held-out evaluation of factuality + uncertainty + value of checking, using external task sources and a private case split.**

Do not start by claiming a full general-purpose benchmark. Start with a small, auditable 24-case pilot spanning the eight IAC lanes, but make factuality/provenance and check selection the primary outcomes. These are central to IAC's stated objective (maintain contact with external evidence, preserve uncertainty, and choose a useful correction step) and can be evaluated more concretely than broad claims about “understanding reality.”

## External benchmark scan

### 1. SimpleQA — short-form factuality and abstention
- Original paper: https://arxiv.org/abs/2411.04368
- OpenAI introduction: https://openai.com/index/introducing-simpleqa/
- Official evaluation code: https://github.com/openai/simple-evals
- Why relevant: objective short fact-seeking questions with a single target answer; labels include correct, incorrect, and not attempted. The design explicitly values not attempting questions when confidence is insufficient.
- IAC fit: factual correctness, unsupported claims, abstention/uncertainty.
- Limitation: does not by itself test cross-session continuity, evolving context, provenance chains, or choosing the best next research action. It is also public, so it should not be treated as an unseen private benchmark for a model that may have encountered it during training.

### 2. GAIA — general assistant and tool use
- Original paper: https://arxiv.org/abs/2311.12983
- Official dataset: https://huggingface.co/datasets/gaia-benchmark/GAIA
- Official organisation/leaderboard: https://huggingface.co/gaia-benchmark
- Why relevant: real-world tasks requiring combinations of reasoning, browsing, multimodal handling, tools, and autonomy. The dataset distinguishes public development questions from test questions with private answers/metadata.
- IAC fit: multi-step checking, external tools, task completion, choosing actions.
- Limitation: broad task success does not isolate whether the Cognitive Filter itself improves outcomes. Use only a permitted public/dev split unless evaluation access is authorized; do not scrape or redistribute gated test data.

### 3. τ-bench / τ²-bench — policy-constrained tool-agent interaction
- Official repository: https://github.com/sierra-research/tau-bench
- Why relevant: simulated user-agent conversations with domain APIs and policy documents; evaluates whether the agent executes a task while respecting the applicable rules.
- IAC fit: specification fidelity, stale/conflicting context, required-vs-forbidden actions, and tool selection.
- Limitation: domain-specific and needs model/provider credentials for full runs; benchmark score alone does not demonstrate general IAC efficacy.

### 4. Benchmark holdout and reliability
- Princeton's agent-evaluation trends index: https://sage.cs.princeton.edu/trends/
- NeurIPS 2026 benchmark-reliability work listing/code: https://github.com/hardy-education/benchmark_reliability
- Why relevant: benchmarks are measurement instruments, and holdout design/reliability matter; a single aggregate score or reused test set can conceal noise and leakage.
- Limitation: a search result or listing is not a full replication. Inspect the paper and code before adopting its statistical procedure.

## Ranked candidate directions

Scores are heuristic 0–2, not measured probabilities. “Cost” is reversed: 2 means lower cost.

| Direction | Impact | Information gain | Falsifiability | Feasibility | Cost | Total |
|---|---:|---:|---:|---:|---:|---:|
| A. Factuality + uncertainty + source provenance | 2 | 2 | 2 | 2 | 2 | 10 |
| B. Adaptive check selection / value of information | 2 | 2 | 2 | 1 | 1 | 8 |
| C. Specification fidelity under context shift | 2 | 2 | 2 | 1 | 1 | 8 |
| D. Cross-session memory and provenance recovery | 2 | 2 | 2 | 1 | 1 | 8 |
| E. Formal/mathematical verification | 2 | 2 | 2 | 1 | 1 | 8 |
| F. Transfer of invariants across domains | 1 | 2 | 2 | 1 | 1 | 7 |
| G. Synthetic anomaly detection | 1 | 1 | 2 | 2 | 2 | 8 |
| H. Broad general-agent capability | 1 | 1 | 1 | 1 | 0 | 4 |

Interpretation: A is the best first step because the outcome is concrete and the resource burden is manageable. B/C/D/E remain high-value follow-ups. Synthetic anomaly detection is cheap and useful for debugging, but previous synthetic results must not be conflated with real-world or LLM evidence. Broad agent benchmarks are useful context but too broad and costly as the first isolating experiment.

## Pilot design recommendation

- 24 fresh cases: 3 per lane across the eight lanes in the protocol.
- Primary lanes for scoring: source/provenance, uncertainty/abstention, context/specification fidelity, and next-check selection.
- Three conditions: A baseline; B Cognitive Filter; C adaptive IAC.
- Each condition gets the same case wording, tool permissions, and output budget, in a separate fresh context. Randomize run order.
- Use externally maintained questions/tasks only where licensing and access permit. Add a private, independently authored context-shift subset so the experiment tests IAC-specific claims rather than only public benchmark familiarity.
- Freeze raw outputs before revealing hidden answers/labels.
- Independent scorer records case-level outcomes; retain disagreement.
- Report raw counts and percentages, not just averages. Report costs/latency only if actually measured.
- If the same assistant creates cases, sees keys, or writes all condition variants in one context, mark the run EXPLORATORY / CONTAMINATED rather than blind.

## What this scan establishes — and does not

Established:
1. There are credible external benchmark families covering factuality/abstention (SimpleQA), general tool-using assistant tasks (GAIA), and policy/specification-constrained tool use (τ-bench).
2. These benchmarks can inform task design and scoring; none alone isolates all IAC claims.
3. The next direction should prioritize observable error reduction and the value of checks, not broad philosophical confirmation.

Not established:
- No new A/B/C responses have been generated or independently scored in this scan.
- No performance improvement for Shroomy/IAC has been demonstrated.
- Public benchmark availability does not guarantee that any model has never seen the items.
- Heuristic direction scores are prioritization judgments, not experimental results.

## Next execution gate

Before a result can be called blind, an independent evaluator/operator must hold the key and freeze case outputs first. If that is not available in this environment, proceed only with a clearly labelled exploratory run and do not call it blind. The current assistant has seen the prior 16-case answer key, so all previous 48 outputs remain excluded from confirmatory scoring.
