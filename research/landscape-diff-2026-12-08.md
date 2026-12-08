# Research landscape and architecture delta — 2026-12-08

**Status:** exploratory synthesis; not a novelty claim, benchmark result, or independent scientific review.  
**Purpose:** compare the current IAC direction, the related NOESIS repository, and publicly described agent-memory/cognitive-evaluation work. Preserve hypotheses separately from implementation and evidence.

## 1. Current research question

Can a human–AI research loop maintain useful conceptual continuity while remaining corrigible by external evidence, and can a memory/filter architecture measurably reduce:
- unsupported assertions and false promotion of uncertain claims;
- stale-memory use after facts or plans change;
- silent collapse of contradictions or distinct epistemic states;
- loss of dependencies between source, claim, decision, and later action;
- fabricated claims that a task was executed or completed?

This is narrower and more testable than claims of universal cognition, zero hallucination, or a universal law of synchronization.

## 2. Working model to test

Current compact filter: **Validate → Verify → Decide**.

- Validate input/schema and scope.
- Verify semantics against traceable evidence or an executable check.
- Decide whether to answer, qualify, ask for evidence, defer, or abstain (OUT_OF_SCOPE where appropriate).

Memory conditions under planned comparison:
- **A — Summary:** compact chronological summary.
- **B — Structured facts:** facts with source and epistemic status.
- **C — Provenance graph:** source/event/claim/decision records, versions, typed dependencies and supersession.

A critical state invariant: zero is not a single epistemic meaning. Preserve distinctions such as absent, balanced/compensated, conflicting, transitioning, and deliberate no-op. The ternary representation and synchronization principle remain hypotheses until operational definitions and controlled tests support them.

## 3. What is already implemented in IAC (repository evidence)

In Tracer90/iac-research:
- Persistent dependency traversal and regression coverage exist; tests verify that discovering downstream dependencies does not silently rewrite epistemic statuses.
- A 12-case synthetic fixture and a written A/B/C protocol exist.
- The structured scorer measures evidence-ID recall/precision, forbidden retrieval, unknown IDs, abstention accuracy, and explicit status accuracy.
- CI has passed the documented memory tests and reproducibility checks.

**Boundary:** this proves those code contracts and fixture/scorer behaviors. It does not show that model condition C outperforms A or B, that free-text answers are semantically correct, or that hallucinations are reduced in real use. The actual A/B/C model comparison and blinded semantic evaluation have not been run.

References:
- RESEARCH_STATE.md
- benchmarks/memory_abcs_protocol.md
- benchmarks/memory_abcs_cases.json
- benchmarks/score_memory_abcs.py
- https://github.com/Tracer90/iac-research/pull/8
- https://github.com/Tracer90/iac-research/pull/9
- https://github.com/Tracer90/iac-research/pull/11

## 4. Related project: NOESIS

The public repository Tracer90/synchronization-theory calls its system NOESIS and describes a seven-layer cognitive architecture, perception/filtering/decision/action/feedback/learning, state machines, memory, meta-observation, and synchronization.

There is meaningful conceptual overlap with IAC: multilevel state, feedback, cognitive filtering, memory, invariants, and a reality-correction loop. However, names and diagrams do not establish that the implementations or scientific claims are equivalent.

The NOESIS README and research index report high performance figures and claims including formal stability and “zero hallucination by construction.” Treat these as **repository-authored claims**, not independently verified results. The presence of a metric file, a fixed seed, or a formal-looking equation is not enough on its own: verification requires the exact source, definitions, assumptions, tests/proofs, data-generation process, execution logs, and independent reproduction. Also reconcile differing metric values across the IAC and NOESIS repositories before using any as evidence.

References:
- https://github.com/Tracer90/synchronization-theory
- https://github.com/Tracer90/synchronization-theory/blob/main/research/INDEX.md
- https://github.com/Tracer90/synchronization-theory/blob/main/metrics/metrics_master.json
- https://github.com/Tracer90/iac-research/blob/main/metrics_master.json

## 5. Public research overlap and candidate gap

The current public literature already covers substantial parts of this direction. The project should not claim novelty merely for proposing graph memory, episodic memory, confidence/status labels, self-evaluation, or feedback.

Relevant examples discovered in the literature search:
- **LongMemEval** evaluates long-term interactive conversational memory: https://arxiv.org/abs/2410.10813
- **A-MEM** proposes evolving interconnected memory for agents: https://arxiv.org/abs/2502.12110
- **Agent Zero Memory** describes parallel episodic, associative, and procedural/provenance-aware memory: https://arxiv.org/abs/2608.29606
- **PACMI** addresses provenance-aware cascading invalidation of stale dependent memories: https://arxiv.org/abs/2610.05732
- **Eywa** frames memory as evidence-first and provenance-grounded: https://arxiv.org/abs/2605.30771
- **MIRROR** studies metacognitive calibration across multiple behavioral measurements: https://arxiv.org/abs/2604.19809
- **Agentic Self-Awareness** studies matching task feasibility judgments with warranted action or deferral: https://arxiv.org/abs/2610.19226

These are discovery leads and author-reported research, not a complete systematic review or independent replication. Read the full methods, evaluation data, baselines, and limitations before claiming that any reported result is established.

### Candidate differentiated contribution

A defensible contribution may lie not in one isolated component, but in a **joint, adversarial evaluation of continuity + provenance + state distinctions + dependency impact + justified abstention**, using the same evidence and context budget across memory conditions. This remains a candidate contribution, not a novelty claim; first compare it against existing benchmarks and systems.

## 6. Important failure mode found in the packaged IAC core

The current repository's recovery log records that the previous negative_check implementation incorrectly treated “no falsifiable predictions” as FALSIFIED. A narrow correction changed the default to UNVERIFIED when there was no evidence or direct contradiction. Regression contracts passed, but this did not create an external fact verifier or prove general accuracy.

This is directly relevant to the broader research: absence of evidence, inability to test, contradiction, and falsification must remain distinct. Do not equate heuristic severity, model confidence, syntactic validity, or internal consistency with truth.

## 7. Closed/private information boundary

Research can use public papers, public code, user-provided files, and private repositories/accounts that the user explicitly connects and authorizes. It cannot infer unpublished proprietary results or access another organization's private systems merely because they might be relevant. There is no blanket policy barrier to researching public or authorized material; the constraint is actual access, authorization, and confidentiality. Treat unknown private material as unknown rather than filling the gap with speculation.

## 8. Next experiment gate

1. Freeze 12-case dataset, model/version, generation settings, context budget, scoring rubric, and gold labels before the run.
2. Build A/B/C context packages from exactly the same underlying evidence; do not leak gold labels or rubric into prompts.
3. Save exact prompts, retrieved records, raw answers, token counts, latency, and machine-readable scorer outputs.
4. Score structured provenance automatically; have an independent reviewer, blind to condition, judge free-text semantics, stale-use, conflict handling, unsupported assertions, and abstention quality.
5. Report per-case and per-family failures, not just one aggregate.
6. Only expand to 100+ cases or connect the prototype to the packaged core after the pilot demonstrates that the experiment is reproducible and that the measures discriminate meaningful failures.

## 9. Decision rule

Promote the graph/provenance condition only if it improves source attribution, stale-memory handling, conflict preservation, and dependency-impact quality without materially increasing unsupported claims or unnecessary abstention. Otherwise retain the simpler representation or revise the hypothesis.

**Current conclusion:** the project is aligned with active research directions, but many component ideas already exist publicly. The most useful next step is a disciplined comparative experiment and reconciliation of the IAC/NOESIS metric provenance—not stronger architectural claims.
