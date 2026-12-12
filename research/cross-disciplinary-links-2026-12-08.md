# Cross-disciplinary evidence map for IAC — 2026-12-08

**Status:** targeted literature scan, not a systematic review. Papers are treated as author-reported findings; results have not been independently reproduced here.  
**Purpose:** map recent work to testable IAC design choices without treating analogy as proof or replacing the canonical Shroomy/IAC project.

## Executive synthesis

The strongest near-term connection is not a universal theory of synchronization. It is a convergent engineering problem found in several fields:

1. **Memory needs provenance and time:** a fact can be historically true but no longer current.
2. **Updates must propagate selectively:** correcting one premise can invalidate descendants, but blindly rewriting every structural descendant can waste work or damage valid state.
3. **Robustness comes from feedback plus recovery:** systems need to detect a mismatch, identify affected state, repair it, and verify that the repaired system still works.
4. **Collective behavior can carry information absent from any one component:** this is a useful multi-agent hypothesis, but results from simulated biological agents do not establish that human–AI dialogue has the same mechanism.
5. **The evaluation design is the bottleneck:** IAC's existing 12-case fixture and A/B/C protocol are a starting point; they do not yet demonstrate that the graph representation improves real model answers.

These findings support a sharper research program: test **continuity + provenance + state preservation + selective repair + external feedback** as a combined system. They do not establish that ternary logic, Fibonacci/spiral structure, or “synchronization is life” is a universal law.

## Evidence map

### 1. Agent memory: provenance, temporal validity, and cascading invalidation

**PACMI — Provenance-Aware Cascading Memory Invalidation for Long-Term LLM Agents**  
https://arxiv.org/abs/2610.05732 (October 2026)

- Proposes typed provenance dependencies and four validity states: active, superseded, needs-verification, and historical-only.
- Evaluates 100 cases / 300 queries across five domains, with current-state, stale-premise, and historical-state questions.
- The authors report improved answer performance over selected baselines. Important caveat from the paper: parts of the benchmark make state assignment a deterministic function of a supplied dependency topology, so some metrics measure correct propagation of known structure rather than proving that graph provenance itself is superior. The reported premise-checker scores are conditional on inferred graph states.
- **IAC mapping:** strongly overlaps our dependency graph, supersession, status preservation, and “do not erase history” principles.
- **Action:** add cases where the same update must invalidate a stale decision but preserve a related valid fact and historical evidence. Score state correctness separately from answer correctness.

### 2. Memory repair: structural descendants are not always the same as wrong descendants

**When Does a Memory Descendant Need Repair? Structural Lineage vs. Stale State in Persistent Agent Memory**  
https://arxiv.org/abs/2611.35443 (November 2026)

- Separates structural dependency, update sensitivity, and actual stale-state error.
- The authors report that targeted material-support provenance can cover most stale values while tracking fewer structural descendants in controlled settings; results vary by logical structure and benchmark. Their claims depend on assumptions about locally correct updates and sufficient support certificates.
- **IAC mapping:** challenges the simplistic rule “update every descendant.” The useful invariant is not maximum graph traversal; it is **repair all state that became wrong, preserve state that remains supported, and retain enough lineage to explain why**.
- **Action:** extend the planned experiment with a repair-efficiency axis: stale descendants left active, valid records unnecessarily changed, post-repair answer accuracy, nodes reprocessed, and compute/time cost. Compare full transitive invalidation against evidence-sensitive selective repair.

### 3. Evidence-grounded temporal graph memory

**SodaMem: Evidence-Grounded Temporal Graph Memory for LLM Agents**  
https://arxiv.org/abs/2608.08055 (August 2026)

- Uses typed fact events, provenance spans, mention/occurrence/validity times, SUPERSEDES / CONTRADICTS / UPDATES edges, hybrid retrieval, and a planner–reader answering loop.
- Reports 92.8% (464/500) on LongMemEval-S for one configuration, best of three runs. Critical caveats: the same model is used as reader and judge; ingestion and judging costs are excluded; comparison costs for other systems are reconstructed estimates, not a unified bake-off.
- **IAC mapping:** much of the memory feature set we are building is already present in active public work. A graph alone is not a novelty claim.
- **Action:** use the paper as a baseline/specification checklist. IAC's possible differentiator must be demonstrated by a controlled joint evaluation of epistemic state distinctions, dependency repair, abstention, and recovery across interruptions—not by graph structure alone.

### 4. Self-organising fault tolerance and repair

**Self-Organising Digital Circuits**  
https://arxiv.org/abs/2608.02606 (May 2026; updated August 2026)

- Studies learned local reconfiguration of graph-structured digital circuits under injected faults. The authors report recovery under tested damage regimes and compare against non-repair and backpropagation baselines.
- This is a computational circuit study, not evidence that an LLM or biological organism uses the same mechanism. Results are tied to the paper's Boolean tasks, training setup, and fault model.
- **IAC mapping:** supports testing recovery as a first-class capability rather than only testing whether a filter rejects a bad input.
- **Action:** after injecting a memory/source corruption or stale premise, measure detection, localization, repair, retained unaffected state, recurrence, and post-repair behavior. Do not copy the paper's headline accuracy into IAC metrics.

### 5. Collective agency and information across coupled agents

**What the flock knows that the birds do not: exploring the emergence of joint agency in multi-agent active inference**  
https://arxiv.org/abs/2511.10835 (November 2025; updated January 2026)

- A simulation of coupled active-inference agents reports coordinated response to perturbation and synergistic information about a simulated predator that is not available to every individual agent.
- The authors explicitly note that relationships between these models and broader notions of collective agency remain partly unresolved. This is a model-based result, not a demonstration of consciousness or proof that all collectives share a world model.
- **IAC mapping:** offers a disciplined way to test the human–AI–AI “resonator” hypothesis: compare the joint system's performance with each component alone, and measure whether useful information genuinely emerges from interaction.
- **Action:** on the same tasks and evidence, compare human-only/assistant-only/second-agent/joint-loop where feasible; measure error correction and new correct information, not merely the number of associations or answer length. Preserve attribution so agreement is not mistaken for independent corroboration.

### 6. Cross-scale collective models

**As One and Many: Relating Individual and Emergent Group-Level Generative Models in Active Inference**  
https://pmc.ncbi.nlm.nih.gov/articles/PMC11853804/ (2025; updated record in 2026)

- Proposes a data-driven method to infer relations between individual and group-level generative models, demonstrated with a simulated multi-agent bandit task.
- **IAC mapping:** a collective should be evaluated at both local and aggregate levels; the aggregate must not hide a failing component.
- **Action:** report per-agent and joint metrics separately, including whether the joint output is better, worse, or simply different from its components.

## Connections to IAC's existing invariants

| IAC concept | External research connection | What should be tested |
|---|---|---|
| Source → claim → decision dependency graph | PACMI; SodaMem; memory-repair work | Attribution, update propagation, historical preservation |
| Different meanings of zero / unknown | Validity lattices and explicit historical/uncertain states | Absent vs conflicting vs stale vs transition vs deliberate no-op must not collapse |
| Synchronization with reality | Active inference and perturbation-response models | Operationalize as prediction/update error and verified recovery; do not treat as a universal law |
| Human–AI–AI resonator | Collective active-inference simulations | Joint benefit over component baselines, with provenance and independent evidence controls |
| Mycelium / branching / pruning analogy | Selective memory repair and self-organising circuits | Explore branch growth/pruning only as a design hypothesis; compare against simpler policies |
| Cognitive Filter | Evidence-first memory and stale-premise checking | False claims, stale claims, contradictions, unsupported confidence, justified abstention |
| Time as a correcting variable | Temporal graph memory | Separate event time, mention time, validity interval, and time of update |
| Recovery / self-healing | Fault-tolerant circuits and rollback repair | Detect → localize → repair → verify → recurrence check |

## What this changes in the current plan

The 12-case IAC fixture already includes exact recall, source attribution, stale status, contradiction, supersession, dependency impact, zero distinctions, freshness, unanswerable negative control, irrelevant retrieval, interruption recovery, and scope/unsupported inference. Keep it as a pilot; do not silently replace it with an external benchmark.

Add a **repair and perturbation extension** before scaling to 100 cases:

1. **Minimal support vs. full lineage:** include both redundant and conjunctive dependencies. A structural descendant is not automatically an invalid descendant.
2. **Historical truth vs. current validity:** preserve the old record while preventing it from supporting a current decision.
3. **False-positive repair:** an update should not invalidate semantically similar but independent records.
4. **Corrupted dependency edge:** test whether the system detects missing/wrong provenance rather than trusting graph shape blindly.
5. **Repair recurrence:** after a repair, run the same and adjacent queries again to see if the stale claim returns.
6. **Collective uplift:** where feasible, compare individual outputs with the joint loop under equal evidence and context budget.
7. **Independent judging:** the generator should not be the only judge of its own answer.

Report per-case failures and uncertainty intervals. Keep structured scoring separate from blinded semantic review. Preserve raw prompts, retrieval traces, outputs, model/version, context budget, token count, latency, seeds, and scorer version.

## Evidence status and limitations

- This is a targeted scan of selected recent papers, not an exhaustive systematic review.
- Most results above are preprints or model/simulation evaluations; author-reported metrics are not independent replications.
- The papers establish that several IAC components overlap with active public research. They do not establish that IAC is novel, that synchronization is a universal principle, or that biological analogies transfer to LLMs.
- IAC's actual A/B/C model comparison and blinded semantic evaluation remain **NOT RUN**. Passing software contract tests does not establish improved memory quality.
- The appropriate novelty test is comparative: can the joint IAC protocol outperform simpler and recent baselines on a clearly specified failure profile, at comparable context/compute budget, with independently judged answers?

## Immediate next experiment

Before implementing new architecture, freeze a pilot that compares A (summary), B (structured source/status records), and C (provenance graph with typed dependencies) on the same source material and context budget. Include the current 12 cases plus the repair/perturbation cases above. Run identical prompts/model settings; save raw traces; score structure automatically; blind the semantic reviewer to condition. Promote graph/repair complexity only if it reduces stale-state errors and unsupported claims while preserving valid/historical information and avoiding unnecessary abstention or repair.

