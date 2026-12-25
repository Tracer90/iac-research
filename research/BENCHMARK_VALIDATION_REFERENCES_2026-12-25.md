# Benchmark Validation Notes: Held-Out Data, Context Shift, and Adaptive Evaluation

**Date:** 2026-12-25  
**Project:** Shroomy/IAC / NOESIS  
**Status:** literature cross-check; recommendations for protocol design, not evidence that IAC works.

## What the external sources support

### 1. A clean holdout is necessary, but not sufficient
DataEval's documentation on leakage summarizes several failure modes: training/test overlap, preprocessing fitted on all data, duplicates across splits, test data that does not represent the deployment target, and repeated use of a holdout to guide model selection. It cites Kapoor & Narayanan (2022), Recht et al. (2019), and Dwork et al. (2015).  
Source: https://dataeval.readthedocs.io/en/latest/concepts/Leakage.html

A 2025 *Journal of Big Data* review likewise describes leakage from improper splitting, dependent samples, model selection, and time-series partitioning, emphasizing that performance must be measured on genuinely unseen data.  
Source: https://link.springer.com/article/10.1186/s40537-025-01193-8

**IAC consequence:** separate generator seeds alone are not enough if the same family logic and parameter ranges appear on both sides. The held-out design should include new parameter ranges and a predeclared context/family shift. If the team repeatedly changes rules after seeing holdout scores, the holdout becomes part of development; preserve a final untouched test set or use a limited-access review protocol.

### 2. Context shift is a separate evaluation target
The paper *Identifying the Context Shift between Test Benchmarks and Production Data* argues that benchmark/production mismatches can arise from semantically meaningful changes in the data-generating process, and recommends evaluating context explicitly rather than relying only on aggregate benchmark scores.  
Source: https://mattgroh.com/pdfs/contextshift.pdf

**IAC consequence:** a “contextual hidden anomaly” must contain an explicit task/context variable that changes the interpretation or decision relevance of an observation. A family label hidden only from the detector is not itself a usable context signal. Tests should include cases where the same raw observation means different things under different stated contexts.

### 3. Agent evaluation needs contamination controls too
Princeton's *Emerging Trends in AI Agent Evaluation* overview recommends secret/untouched holdouts, reporting test overlap and benchmark-specific development exposure, inspecting agent trajectories, and refreshing public test sets.  
Source: https://sage.cs.princeton.edu/trends/

**IAC consequence:** when evaluating a model or agent with persistent memory/retrieval, trial labels and answers must not leak into prompts, memory, source index, tool state, or later trials. Store trial fixtures separately from any retrieval corpus the tested system can access. The human reviewer should see the protocol and aggregate results, but not need to expose hidden labels to the system under test.

## Protocol additions for the radar/adaptive-strategy benchmark

1. **Discovery / validation / final test split:** split by seed and by selected parameter/family ranges; keep the final test untouched until the design is frozen.
2. **Context counterfactuals:** create matched cases with the same or near-identical observation but different explicit task contexts. Predefine when the correct action is detect, ignore, probe, or abstain.
3. **Observation-only interface:** detectors receive only permitted observations and context; evaluator retains truth labels and hidden generator metadata.
4. **Holdout access budget:** record every evaluation against the final holdout. Tune only on discovery/validation sets.
5. **No single aggregate winner:** report per-family results, false alarms, misses, abstention, correction after contradiction, probe budget, and transfer under shift.
6. **Independent reproduction:** a second script/run should recompute metrics from saved raw cases and predictions, without invoking the detector again.
7. **Scope boundary:** synthetic results validate code and compare methods under declared assumptions; they do not establish real-world sensor performance or general LLM reasoning gains.

## New testable hypothesis

**H-CTX:** When task context changes the decision relevance of a signal, a context-conditioned policy will outperform a context-blind policy on held-out counterfactual pairs, without an unacceptable increase in false alarms or probe cost.

**Null H0:** Once signal values and their reliability are controlled, explicit context does not improve the predeclared held-out metrics over the context-blind baseline.

**Minimal falsification:** construct matched pairs where the observation is held constant and only context changes. If context-aware decisions do not improve expected utility (using costs declared before the run), or increase false alarms beyond the predeclared tolerance, do not accept H-CTX.

**Status:** hypothesis/protocol proposal; experiment NOT RUN.
