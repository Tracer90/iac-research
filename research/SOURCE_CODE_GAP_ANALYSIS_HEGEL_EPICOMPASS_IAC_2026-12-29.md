# Source-Code Comparison: Hegel Machine, EpiCompass, and Shroomy/IAC

**Date:** 2026-12-29  
**Status:** source-level comparison of selected public files. No third-party code was executed; no new IAC tests were run in this pass. This is not a complete audit of every module in either external repository.

## Decision

The closest existing systems already combine many of the target mechanisms. In particular, Hegel Machine / Assumption-Agent and EpiCompass are not merely papers describing separate ideas: their public code includes connected data models, update/evaluation paths, and tests.

Therefore the useful remaining question is **not whether the ingredients can be combined**, but whether IAC can specify and demonstrate a distinct, reproducible contract for ambiguity and source/specification fidelity.

## What was inspected

### Hegel Machine / Assumption-Agent
- `assumption_os/schema.py`: typed assumption nodes, evidence IDs, residual IDs, confidence/status, source references, and graph-edge types including SUPPORTS, CONTRADICTS, DEPENDS_ON, DERIVED_FROM, REPLACES, HAS_VERIFIER.
- `assumption_os/graph_memory.py`: inspectable JSONL graph storage for nodes, edges, evidence, and trial manifests; retrieval currently includes tokenization and cosine-over-token-count similarity, with spreading activation.
- `assumption_os/recursive_runner.py`: recursive problem / candidate / verification / evidence / repair frames, parent-child relationships, next actions, expected observations and verifier fields.
- `assumption_os/falsification.py`: ordered preconditions, trigger/control coverage, falsifiers, pass/fail rules, and stop rules before candidate acceptance.
- `assumption_os/candidate_acceptance.py`: fresh trigger/control judgments and explicit accept/reject/defer decisions with benefit/loss thresholds.
- `assumption_os/verifier_stack.py`: combines preflight, world-model, falsification, acceptance, formal-mapping, structural and objective-benchmark outputs into one auditable verdict.
- `assumption_os/world_model.py`: predicts candidate acceptance/regression risk and recommends verifier tier; its own docstring explicitly says it does not replace real ablations or judges.
- `assumption_os/manifest_logger.py`: logs component events, evidence/assumption links, verification plans, rollback conditions, cost, outcome and residuals.
- `tests/test_assumption_os.py` and other test files exist. Their presence does not independently establish external reproducibility or real-world effectiveness.

Source links:
- [schema.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/schema.py)
- [graph_memory.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/graph_memory.py)
- [recursive_runner.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/recursive_runner.py)
- [falsification.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/falsification.py)
- [candidate_acceptance.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/candidate_acceptance.py)
- [verifier_stack.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/verifier_stack.py)
- [world_model.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/world_model.py)
- [manifest_logger.py](https://github.com/erzhu419/Assumption-Agent/blob/main/assumption_os/manifest_logger.py)

### EpiCompass
- `epicompass/state.py`: explicit state comprising observations, hypotheses, relative belief over hypotheses, exploration state; hypothesis nodes link to parent revisions and record source/turn.
- `epicompass/update.py`: compares hypotheses against observations, updates relative belief, detects belief shifts, unresolved rivals, separating observations, unexplained observations and outliers. Its belief values are explicitly relative credence over the agent's own hypotheses, **not probabilities that a hypothesis is true**.
- `epicompass/checks.py`: evidence relations support/conflict/neutral and a revision regression check against the agent's own prior hypothesis.
- `epicompass/explore.py`: identifies unexplained observations, untested input dimensions, and rival hypotheses that current observations fail to distinguish.
- `epicompass/selection.py`: samples candidate hypotheses and selects based on evidence compatibility and anticipated epistemic gain.
- `epicompass/session.py`: integrates observation, hypothesis, update, review and final regression-check into a benchmark-adapter session.
- `tests/test_core.py`: offline toy-domain tests include hypothesis revision and a regression case where a revision is worse on the agent's own observations.

Source links:
- [state.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/state.py)
- [update.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/update.py)
- [checks.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/checks.py)
- [explore.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/explore.py)
- [selection.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/selection.py)
- [session.py](https://github.com/tianyi-lab/EpiCompass/blob/main/epicompass/session.py)
- [test_core.py](https://github.com/tianyi-lab/EpiCompass/blob/main/tests/test_core.py)

### Shroomy/IAC current branch
- `experiments/signal_logistics.py`: immutable signal records preserve ID, content, source, context, confidence, status, parent IDs and history; routes are recorded separately from confidence/weights; reassembly retains parent IDs and remains unverified.
- `tests/test_signal_logistics.py`: checks provenance preservation, routing/history, parent IDs, unverified reassembly and input validation.
- `tests/test_cognitive_filter_regression.py`: contracts for keeping unsupported claims UNVERIFIED and allowing FALSIFIED for a direct logical contradiction. These are test contracts, not proof that the current packaged runtime satisfies them in all environments.
- `experiments/signal_logistics_challenge.py` and its result note: synthetic context-shift and rare-valid-signal scenarios.
- `tests/specification_fidelity_runner.py`: a neutral runner scaffold that expects external A/B/C adapters; its own docstring states it does not implement or simulate the conditions.

Source links:
- [signal_logistics.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/experiments/signal_logistics.py)
- [test_signal_logistics.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/tests/test_signal_logistics.py)
- [test_cognitive_filter_regression.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/tests/test_cognitive_filter_regression.py)
- [signal_logistics_challenge.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/experiments/signal_logistics_challenge.py)
- [specification_fidelity_runner.py](https://github.com/Tracer90/iac-research/blob/research/signal-logistics-diffusion-2026-12-25/tests/specification_fidelity_runner.py)

## Capability matrix

Legend: **Implemented in reviewed code** means code paths or data structures were found; it is not a quality guarantee. **Partial** means a related mechanism exists but the full target contract was not found. **Not found in reviewed files** is deliberately narrower than “does not exist anywhere in the repository.”

| Capability | Hegel / Assumption-Agent | EpiCompass | IAC signal-logistics branch |
|---|---|---|---|
| Persistent competing hypotheses | Implemented as graph | Implemented as epistemic tree | Not found in reviewed prototype |
| Evidence and provenance lineage | Implemented | Strong experiment/hypothesis lineage; narrower source provenance | Basic source, parent IDs, history |
| Contradiction / unresolved state | Implemented in typed relations/residuals | Support/conflict/neutral and unresolved directions | Contradiction/unresolved statuses |
| Select next discriminating test | Active probing / falsification / verifier tier | Epistemic-gain selection and undecided-rival detection | Not found in reviewed prototype |
| Testable predictions and falsifiers | Implemented in experiment manifests | Tests derive from hypotheses and domain experiments | Not yet a connected protocol |
| Explicit accept/reject/defer gate | Implemented | Belief update and final review, narrower promotion gate | Not found in reviewed prototype |
| Versioned update and rollback controls | Strong trial/manifests and guarded candidate application | Hypothesis lineage and regression check; not a general rollback controller | History strings only; no full update lifecycle |
| General calibrated abstention | Not established as universal policy | Not established as universal policy | Confidence range exists, but no empirical calibration contract |
| Independent held-out regression | Gate infrastructure exists; exact scope varies | Reviewed test checks regression on agent's own data | Synthetic metrics; no end-to-end fidelity A/B run |
| Model-agnostic control loop | Partial; modular interfaces and multiple evaluators | Benchmark-independent session adapter | Deterministic utility scaffold, not full control loop |
| Reproduced independently in this audit | No | No | No fresh run in this audit |

## Key interpretation

1. **Hegel is the strongest architecture-level overlap.** It already has typed assumptions/evidence/edges, recursive verification tasks, falsification and acceptance gates, and event manifests with rollback conditions.
2. **EpiCompass is the clearest hypothesis/evidence/update loop.** It explicitly tracks rival hypotheses and chooses candidates by anticipated epistemic gain. However, its belief values are relative among its own candidate hypotheses, not calibrated truth probabilities; its regression check is against its own experiment data.
3. **IAC's current reviewed prototype is materially narrower.** It preserves signal provenance and marks reassembly unverified, but does not yet connect those signals to a persistent hypothesis graph, a next-test policy, and a guarded evidence-driven update lifecycle.
4. **No defensible novelty claim yet.** The potential gap is the exact operational contract and its demonstrated behavior, not the broad list of components.

## Candidate differentiator to test

The most concrete candidate is **source/specification fidelity under dependency propagation**:

- A candidate can be internally valid but answer the wrong source task.
- Each claim records the exact source/specification span, scope, assumptions and dependency IDs.
- When an upstream specification premise is contradicted or changed, only dependent claims become stale; unrelated claims remain valid.
- Missing/ambiguous dependency edges produce UNKNOWN impact, not assumed independence.
- The system chooses the cheapest independent check that best distinguishes competing explanations.
- It updates the versioned claim graph only after the check; otherwise it preserves alternatives and abstains.
- It must demonstrate fewer unsupported acceptances without excessive false alarms or broad over-invalidation.

This is a candidate differentiator, **not a novelty claim**: the closest papers and repositories must be searched for this exact contract, and an implementation plus benchmark must be evaluated.

## Minimal next experiment (do not claim executed)

Use one frozen, independently labelled case bank containing:
- valid answer with no mismatch;
- locally valid answer for the wrong specification;
- one upstream claim with two dependent descendants;
- one unrelated claim that must survive;
- ambiguous/missing dependency edge;
- two conflicting source versions with different dates/scopes;
- unusual but valid signal;
- misleading context signal.

Compare baseline versus fidelity-aware condition on the same inputs. Randomize run order; save raw outputs before scoring; keep the answer key out of model context; score source fidelity, unsupported acceptance, false alarms, dependency over-invalidation, abstention/coverage, provenance completeness, latency/cost, and regression. A true blind trial needs an independent key custodian and a runnable baseline adapter. If these cannot be supplied, label the run exploratory.

## Reproducibility status

- This document is a source-level audit of selected files and their documented interfaces.
- No code from the external repositories was run.
- No IAC test suite was run in this pass.
- No new A/B result was generated.
- Existing synthetic benchmark reports remain synthetic evidence only.
- PR #27 remains open and draft; this file is committed to that branch, not merged into main.
