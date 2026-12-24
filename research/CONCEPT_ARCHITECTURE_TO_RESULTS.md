# Shroomy/IAC: Concept Architecture → Principles → Processes → Actions → Results

**Date:** 2026-12-24  
**Status:** architecture proposal / research synthesis. Not a validated unified theory.  
**Scope:** integrate recent dialogue on reciprocal self–reality synchronization, adaptive pattern search, generative reconstruction, cultural evolution/replicators, cognitive trade-offs, the 3–6–9/ABC exploratory bridge, external memory, and human review.

## 0. Epistemic contract
This document organizes a research program; it does not certify its concepts as true. Keep five states distinct:
1. **Observation** — what was said, measured, or directly retrieved.
2. **Interpretation** — a proposed meaning of an observation.
3. **Hypothesis** — a claim that could be wrong and has a testable consequence.
4. **Implementation** — a concrete representation, procedure, or code.
5. **Result** — an outcome of an executed test with data, method, and provenance.

Use UNVERIFIED when a check has not run. Repeated copies of one source are not independent corroboration. A coherent explanation is not proof. A failed test is evidence and must not be erased.

## 1. Complex concepts (working map)
### C1. Reciprocal self–reality synchronization
A system updates its model of the world using observations while updating its model of its own limits, biases, tools, and uncertainty. The loop is reciprocal, iterative, resource-bounded, and never guarantees perfect correspondence with reality.

### C2. Structure formation from partial signals
Dots, fragments, anomalies, noise, and isolated facts can prompt candidate structures. The system should preserve multiple interpretations long enough to compare them against new evidence. Pattern salience is a search cue, not a truth criterion.

### C3. Adaptive strategy selection
There is no assumed universal search operation. Depending on task and context, a system may trace/copy, imitate, fit, recombine, generate alternatives, search counterexamples, prune, reorganize, or abstain. Selection among strategies is itself a testable controller problem.

### C4. Reconstruction versus generation
Reconstruction is constrained by evidence about a specific source; generation proposes plausible content; interpretation assigns meaning; verification checks against independent evidence or held-out observations. Never present generated details as recovered source facts.

### C5. Biological and cultural evolution as different coupled processes
Genes, brains, learning, language, technologies, and cultural practices change on different timescales and through different mechanisms. Replicator metaphors can generate hypotheses, but cultural transmission is not necessarily exact copying: people transform information, and institutions, incentives, and agency matter.

### C6. Resource and cognitive trade-offs
Capabilities depend on available data, tools, energy/time, context, learned skills, and constraints. Improving one measure can impose costs elsewhere. “Not currently possible,” “not yet tested,” “conditional,” and “proven impossible under assumptions” must remain distinct.

### C7. Mathematical invariants and representation
A visible pattern may reflect a genuine invariant, arithmetic constraints, a chosen encoding, or observer selection. Test candidate structure under transformations, alternative representations, null models, and held-out data.

### C8. External memory and provenance graph
Durable records preserve claims, sources, context, versions, contradictions, dependencies, tests, and review decisions. Memory should support correction and retrieval, not silently convert old hypotheses into facts. Affected dependent claims should be flagged for review without automatically changing their truth status.

### C9. Human–AI research partnership
The assistant generates and organizes candidate explanations, retrieves sources, specifies tests, records provenance, and audits its outputs. The human reviewer challenges framing, detects missing context, and decides which disputes deserve further work. Neither participant is assumed infallible; disagreements become explicit review items.

## 2. Principles derived from the concepts
**P1 — Synchronization is discrepancy correction, not perfect agreement.** A model may be internally consistent and still wrong; independent checks are required.
**P2 — Preserve alternatives before commitment.** Do not compress several metaphors or hypotheses into one architecture prematurely.
**P3 — Evidence outranks fluency, salience, and popularity.** An elegant pattern, emotional resonance, repeated meme, or high-confidence answer is not proof.
**P4 — Every important claim carries provenance and status.** Record source, scope, timestamp/version when relevant, inference path, contradictions, and test state.
**P5 — Separate epistemic status from decision/action.** UNVERIFIED is not FALSIFIED; SUSPECT is not a verdict; OUT_OF_SCOPE is not failure. Zero must have explicit semantics (absent, balanced, conflict, transition, or deliberate no-op).
**P6 — Choose methods conditionally.** Strategy depends on task, context, evidence, uncertainty, and resources; test whether adaptive selection actually helps.
**P7 — Predictions must risk being wrong.** State a falsifiable prediction before examining held-out outcomes where practical.
**P8 — Keep negative results and corrections.** Do not tune a test after seeing results without recording the change; preserve failed runs, seeds, raw outputs, and reasons for revisions.
**P9 — Human review is a control loop, not a manual verification bottleneck.** Automate routine retrieval/checks where possible; escalate material ambiguity, high risk, contradictions, or model changes to the reviewer.
**P10 — Metaphors are bridges, not mechanisms.** Map each analogy to operational variables before claiming that two domains share a causal process.

## 3. Processes
### Process A — Intake and decomposition
1. Capture the user's idea in its original shape.
2. Identify concepts and possible links without declaring them true.
3. Split claims into observation / interpretation / hypothesis / implementation / result.
4. Attach source and context; mark missing provenance.

### Process B — Candidate-structure search
1. Generate more than one plausible structure.
2. Name alternative explanations, including representation effects and selection bias.
3. Select a search strategy based on task and resource budget.
4. Record why the strategy was selected.

### Process C — Verification
1. Convert the leading hypothesis into a falsifiable prediction.
2. Define baseline, comparison, controls, sample/coverage, scoring, and stop conditions before the test.
3. Use independent sources or held-out cases.
4. Measure false-positive patterns as well as successful detections.
5. Preserve raw outputs, seeds, versions, and exact commands.
6. Label the outcome PASS, FAIL, INCONCLUSIVE, or NOT RUN; do not turn a software-contract pass into a semantic-validity claim.

### Process D — Update and dependency review
1. Compare prediction with outcome.
2. Record what changed and why.
3. Update only the claims supported by the evidence.
4. Identify dependent claims through the provenance graph and flag them for review.
5. Keep superseded versions and failed hypotheses available for audit.

### Process E — Human review
Use reviewer labels:
- ACCEPT — acceptable for current scope, not necessarily universal truth.
- CORRECT — revise a specific part; preserve prior version and rationale.
- REJECT — reject with reason or counterevidence where available.
- NEEDS_EVIDENCE — plausible but insufficiently supported.
- OUT_OF_SCOPE — not answerable by the current task/evidence.
- DEFER — retain as an open hypothesis.
The reviewer need not manually validate every routine fact; escalate material uncertainties and consequential decisions.

### Process F — Memory maintenance
1. Append concise decision and evidence records.
2. Link them to prior research IDs and documents.
3. Mark new claims that supersede older ones; never silently overwrite provenance.
4. Keep repository branch and test status explicit.
5. Periodically review stale or contradictory records.

## 4. Actions for the current research cycle
1. **Memory audit:** cross-check RESEARCH_STATE.md, SELF_REALITY_SYNCHRONIZATION.md, relevant benchmark protocols, and current branch history before adding a new claim.
2. **Concept integration:** link cultural evolution and adaptive pattern formation as a candidate analogy; preserve differences in causal mechanisms.
3. **3–6–9 / ABC:** formulate precise modular-arithmetic hypotheses only. Digital roots correspond to residues modulo 9; this alone does not imply a special relationship to ABC quality. Compare against arithmetic null models and alternative moduli.
4. **Adaptive-strategy experiment:** compare fixed strategy, context-selected strategy, and feedback-adaptive strategy on reproducible synthetic tasks with hidden structure and distractors.
5. **Self-audit:** run a checklist on the assistant's own response: unsupported claims, premature unification, missing alternatives, provenance gaps, status inflation, unrun tests represented as results.
6. **Reviewer handoff:** present only decisions that materially affect the next step, with compact evidence and uncertainty.

## 5. Proposed minimal experiment specification
**Question:** Does context/feedback-adaptive strategy selection improve recovery of hidden structure over a fixed strategy without increasing false pattern detections?

**Conditions:** A = fixed strategy; B = strategy selected from explicit task/context features; C = strategy selection updated from observed feedback.

**Controls:** same task distribution, information budget, action budget, scoring, and comparable compute/time. Include random distractors and distribution-shift cases.

**Primary outcomes:** held-out accuracy; false-positive pattern rate; correction after contradictory evidence; calibration/abstention; transfer to shifted context; cost/time.

**Required artifacts:** versioned dataset generator; pre-registered labels and scoring; random seeds; raw outputs; execution environment; analysis script; reviewer decisions.

**Decision rule:** claim benefit only if predeclared metrics show an improvement on held-out cases and the result reproduces. If C only improves training/discovery data or raises false positives, do not claim general improvement.

**Status:** protocol proposed; experiment NOT RUN.

## 6. Self-audit of this synthesis
- **Observed input:** recent dialogue connects self/world calibration, pattern formation from fragments, generation vs reconstruction, cognitive/resource constraints, cultural transmission, and a possible 3–6–9/ABC bridge.
- **Inference:** these topics can be organized under a research architecture of adaptive hypothesis generation plus provenance-aware verification.
- **Risk of over-unification:** high. The common architecture is a useful organizational abstraction, not evidence that the domains share one mechanism.
- **Counterpoint:** biological evolution, cultural evolution, neural cognition, generative models, and modular arithmetic require domain-specific theories and tests.
- **Correction rule:** if the shared architecture makes predictions no better than simpler domain-specific baselines, retain it as documentation vocabulary rather than a causal theory.
- **Evidence status:** conceptual synthesis only; no new experiment run; no new performance claim.

## 7. Immediate next gate
Before coding the adaptive controller, agree on the task set and score rubric, then run a small reproducible pilot with fixed seeds. Keep discovery and held-out data separate. The human reviewer should inspect the protocol and any surprising outputs before conclusions are promoted from hypothesis to evidence.