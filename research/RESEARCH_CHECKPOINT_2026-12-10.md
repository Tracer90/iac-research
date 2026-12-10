# Shroomy/IAC research checkpoint — 2026-12-10

## Purpose
Carry forward the current research state between chats without repeating completed tests or falling into recursive self-checking.

## Current repository state
Repository: `Tracer90/iac-research`.

- PR #18, **Add mathematical radar and falsifiable IAC experiments** — open, not merged; base `main`; head `research/mathematical-radar-dec-2026`.
- PR #19, **Add adversarial probes for hidden dependencies** — open, not merged; base PR #18's branch.
- PR #20, **Measure dependency probe coverage and interaction blind spots** — open, not merged; base PR #19's branch; head `research/dependency-probe-coverage-dec-2026`.
- Keep `main` unchanged until the research proposal is reviewed. Do not claim a later commit passed CI unless its own run/status confirms it.

## Evidence already obtained
1. Synthetic cache sweeps show reduced execution counts when repeated pure computations can be reused; timing is local/noisy and is not evidence of LLM speedup.
2. Adversarial metadata tests show incomplete or lossy dependency keys can return stale values.
3. A conservative provenance gate safely falls back to recomputation when completeness is unknown, but cannot protect against a false completeness certificate.
4. Hidden-dependency probes demonstrate that finite perturbation tests can miss real dependencies.
5. The deterministic probe-coverage sweep used 250 generated cases per class (1,000 total), with a known synthetic oracle:
   - additive: all strategies detected 250/250;
   - pairwise interaction: coordinate 0/250, pairwise and random joint 250/250;
   - three-way interaction: coordinate and pairwise 0/250, random joint 250/250;
   - conditional: coordinate 0/250, pairwise 50/250, random joint 16 probes 156/250, random joint 64 probes 243/250.
   These are results for deliberately generated functions, not real-world rates, hallucination rates, or IAC reasoning accuracy.
6. CI run https://github.com/Tracer90/iac-research/actions/runs/48593148518 passed tests on commit `7fd369029bcbed1e32e29c1a26c2d305f5cbf538`. The current PR #20 head is newer; do not extend that pass claim to newer commits without checking.

## Invariant: stop recursive self-checking
Verification exists to change a decision, reduce a named risk, or produce external evidence. Each experiment must define its question, independent oracle/control, metric, budget, and stop condition before running.

- Do not add another layer of meta-verification merely because it is possible.
- Reopen a completed check only if new evidence, a contradiction, a material code change, or a decision-relevant blind spot appears.
- A finite probe miss means “not detected,” never “independent” or `VERIFIED_COMPLETE`.
- When the budget ends, report residual uncertainty and proceed; do not convert uncertainty into a demand for infinite tests.
- Keep a concise ledger: claim, evidence, status, limitation, next decision.

## Current interpretation
The synthetic work supports the narrow claim that dependency completeness is difficult to establish by finite probing and that probe design affects detection. It does **not** yet show that the method improves natural-language reasoning or an actual LLM.

## Next bounded step
Do one targeted synthetic extension covering cancellation/masking and at least one nonzero baseline, with fixed seed, known oracle, bounded evaluation budget, and explicit cost-adjusted detection metrics. Reuse existing harness where possible; avoid expanding test families without a stated decision they will inform.

In parallel, prepare (do not overbuild) a small held-out reasoning benchmark comparing:
A. baseline model;
B. Cognitive Filter;
C. filter + verification/feedback + safe reuse.

Use identical tasks/model/settings, independently authored expected answers and evaluation, and report correctness, unsupported claims, contradictions, calibration/uncertainty, latency, and cost. Do not claim IAC improvement until measured.

## Status vocabulary
- `OBSERVED`: directly measured in a stated run.
- `SUPPORTED_SYNTHETIC_ONLY`: reproduced on generated functions, not transferred to real reasoning.
- `HYPOTHESIS`: plausible but not yet tested.
- `UNKNOWN`: insufficient evidence.
- `OUT_OF_SCOPE`: not established by this experiment.

## Latest user direction
Avoid an endless loop of self-checks. Prioritize a bounded experiment that can change the next decision and preserve this checkpoint in GitHub so the next chat can resume without reconstructing the history.
