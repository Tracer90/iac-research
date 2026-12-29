# Shroomy/IAC — Does the Full Combination Already Exist? (2026-12-29)

**Status:** focused prior-art comparison of papers and public repositories. This is not an exhaustive systematic review, novelty search, or independent replication of the reported experiments.

## Answer

**Yes, close integrated systems already exist.** The strongest matches found in this pass are:

1. **The Hegel Machine / Assumption-Agent** — closest overall to a persistent, evidence-linked, revisable hypothesis system with active discriminating probes, candidate gates, regression checks, and recursive improvement.
2. **EpiCompass** — a working research-agent scaffold with an explicit hypothesis/evidence tree, belief revision, exploration of unresolved questions, epistemic-gain candidate selection, final self-verification, and a regression check.
3. **EvoBelief** — persistent falsifiable world-model rules with evidence provenance, decision-time predictions, active tests, and a lifecycle for accepting, narrowing, or retiring rules.
4. **InfoGatherer** — handles underspecified queries by maintaining structured uncertainty over incomplete/contradictory evidence and choosing retrieval or follow-up questions.
5. **SARSI** — a broader self-improvement architecture proposal with a provenance-grounded self-model, calibrated uncertainty, external verification, held-out benchmarks, promotion gates, and rollback.

This means the broad claim “nobody has combined these kinds of mechanisms” is **not defensible** on the evidence found. A narrower claim about a specific integration, invariant, or measured behavior may still be researchable.

## Closest systems

### 1. Hegel Machine / Assumption-Agent — strongest overlap

- Paper: *The Hegel Machine: Epistemic Recursive Self-Improvement Where the History of Assumptions Is the Theory Itself* (December 2026 preprint): https://arxiv.org/html/2612.13350
- Code: https://github.com/erzhu419/Assumption-Agent
- The paper describes a living theory graph, guarded validity regions, retained limiting cases, branch-versus-reweight decisions, finite-pool disagreement-based active probing, and historical-regression diagnostics.
- The public repository contains concrete modules for an assumption/evidence graph, typed evidence and trial manifests, recursive hypothesis/verification frames, a candidate acceptance gate, a unified verifier stack, a world model, trajectory search, and tests. Examples: [schema.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/schema.py), [recursive_runner.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/recursive_runner.py), [verifier_stack.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/verifier_stack.py), [candidate_acceptance.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/candidate_acceptance.py), [tests](https://github.com/erzhu419/Assumption-Agent/tree/main/tests).
- **Limits:** its strongest demonstrated setting is continual scientific/model discovery with executable assumptions and physical/simulated regimes. The paper's reported results are author-reported preprint results; this review did not reproduce them or independently audit the full run artifacts. Its existence does not establish that it solves arbitrary multimodal perceptual ambiguity or general-purpose claim checking.

**Assessment:** strongest direct counterexample to any broad claim that an integrated, recursive, evidence-linked hypothesis architecture has not been built.

### 2. EpiCompass — strong match for epistemic exploration

- Paper: *Steering Automated Scientific Discovery via Audited Epistemic Exploration* (2026): https://arxiv.org/html/2611.25214
- Code: https://github.com/tianyi-lab/EpiCompass
- Implemented features include a hypothesis tree; per-experiment support/conflict/neutral evidence; belief and exploration updates; selection by anticipated epistemic gain; a review of the complete tree before final submission; and a check for revisions that worsen the agent's own measured fit. The public code exposes these functions through a benchmark-independent session object: [session.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/session.py), [belief.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/belief.py), [core tests](https://github.com/tianyi-lab/EpiCompass/blob/main/tests/test_core.py).
- Its README describes adapters for DiscoverPhysics, ActiveSciBench-Chem, and NewtonBench, and says the component does not see ground truth or change model parameters.
- **Limits:** this is a scientific discovery scaffold, not a general perception or all-purpose self-maintaining OS. Its explicit experiment-evidence tree is not the same as a complete source-lineage/provenance system; the reviewed code does not establish general calibrated abstention or broad recursive modification of the underlying agent.

**Assessment:** strong implemented precedent for “keep alternatives alive, update beliefs from evidence, explore unresolved directions, verify before commitment.”

### 3. EvoBelief — falsifiable persistent world models

- Paper: https://arxiv.org/html/2610.12789
- Maintains explicit hypotheses about environment dynamics, triggers new hypotheses from surprising outcomes or decision-relevant unknowns, records predictions and evidence provenance, and updates a rule lifecycle using later observations and tests.
- **Limits:** environment/world-model focus, rather than a general system for reconstructing arbitrary ambiguous input; its hypothesis representation and tests are scoped to observable environment transitions.

### 4. InfoGatherer — ambiguity and structured evidence fusion

- Paper: https://arxiv.org/abs/2603.05909
- Uses Dempster–Shafer belief assignments over an evidential network to combine incomplete and potentially contradictory evidence from retrieval and targeted user questions, without forcing a premature definitive answer.
- **Limits:** primarily underspecified document-grounded decision support. It does not by itself provide the full recursive self-improvement, versioned knowledge lifecycle, and regression architecture under consideration.

### 5. SARSI — broad self-improvement design

- Paper: https://arxiv.org/html/2607.12254
- Proposes a persistent machine-readable self-model that tracks observed/retrieved/inferred/assumed/unknown/conflicting claims, calibrated uncertainty, provenance, external verification, held-out benchmarks, promotion gates, and rollback.
- **Limits:** explicitly a position/system-design paper and roadmap, not evidence that the whole proposed architecture has been implemented and validated as one system.

## Comparison against the candidate bundle

Legend: **Strong** = directly represented in the paper/code reviewed; **Partial** = a related mechanism exists but with a narrower meaning or missing part; **Not established** = not supported by the material reviewed.

| Capability | Hegel Machine / Assumption-Agent | EpiCompass | EvoBelief | InfoGatherer | SARSI |
|---|---|---|---|---|---|
| Keep competing hypotheses | Strong | Strong | Strong/partial (rule hypotheses) | Partial (evidential uncertainty) | Proposed |
| Link claims to evidence/history | Strong | Strong for experiment evidence | Strong for rule/test provenance | Strong evidential network | Proposed |
| Select a discriminating next test | Strong | Strong (epistemic gain) | Strong (active tests) | Strong (retrieve/ask) | Proposed |
| Revise, narrow, or retire beliefs | Strong | Strong | Strong | Partial | Proposed |
| Calibrated abstention as a general policy | Partial / not established generally | Not established generally | Not established generally | Structured uncertainty, not a universal abstention policy | Proposed |
| Guard updates with independent evaluation / regression | Strong mechanisms in repo and paper | Partial (self-data regression check) | Strong within its environment/task protocol | Not central | Proposed |
| General-purpose, model-agnostic control protocol | Partial | Partial / benchmark adapter scaffold | Partial / environment-specific | Partial / document-grounded tasks | Proposed |
| Independent reproduction verified in this review | No | No | No | No | No |

“Strong” here means the capability is explicitly represented in the reviewed artifact; it does not mean the capability is universally reliable or independently validated.

## Check against the current Shroomy/IAC branch

Branch: https://github.com/Tracer90/iac-research/tree/research/signal-logistics-diffusion-2026-12-25

The current signal-logistics prototype is a **deterministic research scaffold**, not a trained diffusion model or a validated cognitive architecture. It preserves signal IDs, source, context, confidence, status, parent IDs, and history, and records routes/reassembly. The regression tests encode a useful epistemic distinction: without evidence, a claim remains `UNVERIFIED`; a direct logical contradiction may be `FALSIFIED`.

The synthetic benchmark report itself says the data were generated with a deliberately informative context, confidence is not empirically calibrated, and no natural-language or real-world data were tested. Therefore it establishes plumbing and metric behavior only, not superiority of the overall architecture.

Sources:
- [signal_logistics.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/experiments/signal_logistics.py)
- [test_cognitive_filter_regression.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/tests/test_cognitive_filter_regression.py)
- [initial synthetic benchmark report](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/research/SIGNAL_LOGISTICS_BENCHMARK_INITIAL_RESULTS_2026-12-25.md)

Against the broader candidate bundle, the current branch has provenance-preserving signal objects, routing, reassembly, and some epistemic status contracts. The reviewed files do **not** yet establish an integrated implementation of a persistent competing-hypothesis graph, active selection of discriminating tests, calibrated uncertainty, and versioned promotion/rollback with independent held-out regression checks.

## What might still be distinctive?

Do not claim novelty for the broad bundle. The plausible research target is a **precisely specified, model-agnostic contract** that makes these pieces interact in a particular way and proves a benefit under controlled tests. Candidate differentiators to investigate—not novelty claims yet:

1. **Specification fidelity under ambiguity:** separate “internally valid derivation” from “faithful to the original task/source/specification,” and propagate a spec mismatch to dependent claims.
2. **Provenance-aware cross-context synchronization:** repeated/copied reports must not count as independent evidence; model revisions must preserve lineage and validity scope.
3. **A bounded correction protocol:** distinguish unknown, contradictory, falsified, and out-of-scope states; select one discriminating check; update once; stop unless new evidence, high risk, or material contradiction appears.
4. **A benchmark that isolates these effects:** frozen cases, independent labels, held-out/context-shift cases, calibrated coverage and abstention, dependency-aware error propagation, cost, and regression/rollback metrics.

Each candidate needs a feature-by-feature implementation comparison and a preregistered experiment. The presence of similar components elsewhere does not establish that this exact operational contract is already implemented, but neither does this scan establish that it is novel.

## Decision

**Prior-art conclusion: integrated precedents exist; novelty of the full Shroomy/IAC combination is unresolved.** Hegel Machine / Assumption-Agent is the closest architecture-level comparator; EpiCompass is the clearest focused implementation of an explicit hypothesis/evidence/revision loop. The next efficient step is not more broad theorizing: run a structured source-code comparison of these two systems against the four candidate differentiators above, then test only the remaining gap.
