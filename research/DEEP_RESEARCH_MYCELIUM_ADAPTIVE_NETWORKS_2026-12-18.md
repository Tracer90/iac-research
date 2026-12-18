# Deep Research: Mycelium, Adaptive Networks, and Shroomy/IAC

**Research date:** 2026-12-18  
**Status:** Literature synthesis; concept mapping and test design, not proof of a universal theory.  
**Scope:** Fungal network growth and fusion, hyphal knots, adaptive network rewiring, stigmergy/external memory, and bounded implications for a research/knowledge system.

## Executive synthesis

The literature supports several distinct mechanisms that are relevant to the user's mycelium analogy:

1. Fungal mycelia can be represented as weighted graphs whose nodes include tips, branch points, and hyphal fusion (anastomosis) points; edge weights can encode morphology and predicted transport resistance.
2. Fungal networks grow and reorganize over time. In a 2025 *Nature* study of arbuscular mycorrhizal fungi, automated tracking found travelling-wave growth, density-regulated fusion, loop formation, and changes in transport efficiency as networks matured.
3. Network topology and edge weights are separate but interacting variables. Adaptive-network and neural-network research studies local rules that add, remove, or rewire connections as system activity changes.
4. “Hyphal knot” has a specific biological meaning in mushroom development: a local aggregate of hyphae that can become a fruiting-body primordium under suitable conditions. It is not simply a synonym for any graph intersection or anastomosis point.
5. Stigmergy supplies a useful adjacent concept: traces left in a shared environment can guide later actions and act as distributed external memory. This is relevant to versioned notes, provenance, research breadcrumbs, and cross-session continuity, but is not the same mechanism as fungal growth.
6. Evidence for fungal “memory” must be stated carefully. One experiment found directional regrowth after transfer to fresh soil, but the authors explicitly discuss limitations and avoid claiming a fully isolated memory mechanism.

**Best current project interpretation:** the mycelium analogy should be represented as a multi-process adaptive network, not as “a matrix of weights” alone. It includes (a) changing weights, (b) changing topology, (c) growth under resource/context constraints, (d) local aggregation into candidate higher-order structures, and (e) persistent traces/provenance that affect later updates. Whether this architecture improves a knowledge system remains an open empirical question.

## Evidence map

### E1. Quantifying fungal networks as weighted graphs

Aguilar-Trigueros et al., “Network traits predict ecological strategies in fungi” (2022; DOI: https://doi.org/10.1038/s43705-021-00085-1; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9723744/).

The paper translates images of fungal networks into weighted graphs. Nodes correspond to hyphal tips, branch points, and anastomosis points; edges correspond to the hyphal segments connecting them. The authors measure connectivity, construction cost, transport efficiency, and robustness. They report a trade-off between highly interconnected networks (more alternative routes and robustness, but higher construction cost) and sparser networks (lower cost, more direct foraging paths).

**Relevance:** a network should not be evaluated by “more connections = better.” It should be evaluated against task-specific trade-offs: reach, transport/retrieval efficiency, robustness, resource cost, and damage tolerance.

**Limit:** these are fungal morphology and ecology measures. Mapping them to knowledge graphs is a design analogy, not a direct transfer of biological function.

### E2. Dynamic fungal network growth and fusion

Oyarte Galvez et al., “A travelling-wave strategy for plant-fungal trade” (*Nature*, 2025; DOI: https://doi.org/10.1038/s41586-025-08614-x; open full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11882455/).

The study used automated time-lapse imaging to track over 500,000 fungal nodes and measured approximately 100,000 cytoplasmic-flow trajectories. It describes growing tips as an expanding wave, with density-dependent hyphal fusion regulating the network behind the front. Over time, loops formed through anastomosis; the study reports that transport efficiency toward roots remained comparatively stable while global efficiency between arbitrary network points increased. Flow speed and hyphal width were also associated with edge betweenness centrality.

**Relevance:** growth is not just adding edges indiscriminately. Local growth and fusion can jointly shape a network whose transport properties are maintained or changed as it expands. Some newly formed loops can create shorter routes to future partners.

**Limit:** the studied system is a particular mycorrhizal fungus/host setup under controlled conditions. The paper itself identifies further questions about responses to changing partners and resource availability. Do not generalize its exact dynamics to cognition or software.

### E3. Measuring growth, branching, and anastomosis over time

Dikec et al., “Hyphal network whole field imaging allows for accurate estimation of anastomosis rates and branching dynamics of the filamentous fungus *Podospora anserina*” (*Scientific Reports*, 2020; DOI: https://doi.org/10.1038/s41598-020-57808-y; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC7035296/).

The authors used time-series imaging under controlled culture conditions to quantify network expansion, total hyphal length, node count, apex count, branching, and fusion events.

**Relevance:** the analogy can be made operational by tracking states across time, not merely inspecting a final network snapshot. For a software system, analogous metrics could include new nodes/edges, edge additions/removals, connectivity, candidate-cluster persistence, and task-level effects.

**Limit:** metrics must be defined for the target system; biological node counts are not directly interchangeable with concept counts.

### E4. Hyphal knots are not merely graph junctions

Review: “Evolutionary Morphogenesis of Sexual Fruiting Bodies in Basidiomycota: Toward a New Evo-Devo Synthesis” (2021; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8612260/).

In the described developmental pathway, primary hyphal knots are loose aggregates formed when aerial hyphae grow toward each other, branch extensively, and restrict apical growth. Secondary knots are more densely packed; under appropriate conditions, a knot can develop into a fruiting-body primordium. Anastomosis may occur between adjacent hyphae.

**Important distinction for Shroomy/IAC:**
- **Graph junction:** a branch point or fusion point in a represented network.
- **Biological hyphal knot:** a developmental aggregate with a particular organization and possible future role.
- **Proposed IAC “conceptual knot”:** a candidate higher-order node formed where several relational paths converge and persistently organize a useful function.

These are analogous at a high level but not equivalent. The useful research question is not whether a software cluster “is” a hyphal knot, but what conditions let a local aggregation become a stable, functionally productive higher-order structure.

### E5. Adaptive rewiring: weights and topology co-evolve

Li et al., “Adaptive rewiring: a general principle for neural network development” (2024; DOI: https://doi.org/10.3389/fnetp.2024.1410092; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11554485/).

This review describes adaptive rewiring models in which connections are added or removed according to interaction/activity signals. Such rules can generate modular, small-world, or centralized structures under different parameter settings. The review also cautions that some models simplify biology and often treat edge weights as fixed, even though biological connection strengths can also change.

Papadopoulos et al., “Development of structural correlations and synchronization from adaptive rewiring in networks of Kuramoto oscillators” (2017; DOI: https://doi.org/10.1063/1.4994819; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC5552408/), similarly investigates local state-dependent rewiring and the co-evolution of topology and synchronization in a specified oscillator model.

**Relevance:** the architecture needs distinct update operations:
- reweight an existing relation;
- create a relation;
- deactivate/remove a relation;
- create a candidate higher-order node;
- change a local update rule.

These operations must not be collapsed into a single “learning weight.” Their consequences should be tested separately.

**Limit:** results from specific simulated networks do not establish a general law for knowledge systems. A local rule can produce undesirable topologies too; objective, parameters, constraints, and evaluation matter.

### E6. Ecological memory and directional regrowth

“Ecological memory and relocation decisions in fungal mycelial networks: responses to quantity and location of new resources” (2019 online / 2020 issue; DOI: https://doi.org/10.1038/s41396-019-0536-3; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6976561/).

In a controlled microcosm study of *Phanerochaete velutina*, 67% of inocula regrew after transfer to fresh soil. Regrowth was more prominent on the side previously oriented toward a newly colonized resource, and a threshold in bait size affected whether the mycelium regrew. The authors call this directional persistence a kind of memory but explicitly state that the design did not isolate every possible effect of bait and soil-area differences, and they avoid claiming a fully isolated memory mechanism.

**Relevance:** past interactions can leave persistent state that influences future behavior even after the immediate environment changes. In IAC, preserve directional/procedural history as provenance and state, rather than storing only the final conclusion.

**Limit:** “memory” here means measurable persistence in growth behavior, not evidence of human-like awareness, symbolic recollection, or conscious reasoning.

### E7. Stigmergy: traces as shared external memory

Salman et al., “Automatic design of stigmergy-based behaviours for robot swarms” (2024; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10956014/).

Stigmergy is indirect coordination mediated by traces in a shared environment. The study reports automatically designed robot-swarm behaviours where local traces supported collective spatial organization, memory, and communication. The meaning of a trace depended on the mission; the same broad mechanism could be configured to elicit different behavior. The paper also identifies open questions about tuning trace intensity/decay and combining indirect with direct communication.

Boldini et al., “Stigmergy: from mathematical modelling to control” (2024; DOI: https://doi.org/10.1098/rsos.240845; full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11371424/), proposes a mathematical framework connecting environmental traces to collective behavior and notes limitations in translating the framework to real-world systems and robustness to disturbances.

**Relevance:** a durable research archive can behave like a designed trace environment: stable IDs, links, source provenance, unresolved contradictions, and return points can influence future retrieval and decisions across sessions. This is a useful systems analogy for cross-chat continuity.

**Limit:** a repository is not a biological colony. Stigmergy does not remove the need for explicit semantics, access control, provenance, validation, or a mechanism to decay/archive stale traces.

## Synthesis: candidate model for Shroomy/IAC

Represent the system as a contextual, evolving graph:

`G_t = (V_t, E_t, W_t, C_t, P_t)`

- `V_t`: concepts, observations, hypotheses, sources, tests, results, and candidate higher-order nodes.
- `E_t`: typed relations (supports, contradicts, derived-from, tests, analogy-to, depends-on, etc.).
- `W_t`: relevance/activation/utility weights, distinct from truth status.
- `C_t`: current context and scope.
- `P_t`: provenance and persistent traces/history.

A state transition is a controlled process, not an unexplained claim of self-improvement:

`G_(t+1) = F(G_t, new_observations, outcomes, context, constraints)`

The update function may propose weight changes and topological changes. Each proposed change should retain its source, rationale, expected benefit, affected dependencies, and rollback/reversal path where feasible. A candidate node must not promote the truth status of its connected claims simply because many edges converge on it.

### Candidate “conceptual knot” conditions

Treat a convergent cluster as a candidate higher-order node only when:
1. It connects at least two previously separate, source-grounded paths or domains.
2. Its edges have explicit types and provenance.
3. The cluster persists across more than one query/context or explains a new held-out case.
4. It adds retrieval/explanation value over simply returning the component nodes.
5. Its contradictions and alternative explanations remain visible.
6. A duplicate/near-duplicate check finds no existing canonical node that already captures the same function.

These are proposed criteria to test and refine, not established universal conditions.

## Hypotheses and discriminating tests

### HYP-MYC-001 — Topology growth can add retrieval value
**Claim:** On some bounded cross-domain retrieval tasks, allowing the system to propose candidate higher-order nodes from converging paths will recover relevant relations missed by a fixed-topology baseline.

**Prediction:** On held-out queries, candidate-node formation improves Recall@k or nDCG without an unacceptable drop in precision, provenance correctness, or contradiction surfacing.

**Minimum test:** Freeze a small source corpus and labeled queries; compare (A) lexical + metadata baseline, (B) same baseline plus existing-graph expansion, and (C) same system plus proposed candidate nodes. Use held-out queries, manually inspect false-positive nodes, and log every edge source. No such benchmark has been run yet.

### HYP-MYC-002 — Weight adaptation and topology adaptation have different effects
**Claim:** Reweighting existing edges and creating/removing edges should be evaluated as distinct interventions.

**Prediction:** A factorial comparison of fixed weights/fixed topology, adaptive weights/fixed topology, fixed weights/adaptive topology, and both adaptive will reveal different trade-offs across retrieval quality, robustness to missing/contradictory inputs, and maintenance cost.

**Minimum test:** Use the same frozen data and query split; change only one mechanism at a time; compare to the combined variant. Do not tune on the held-out set.

### HYP-MYC-003 — Persistent traces improve cross-session continuity
**Claim:** A small, provenance-rich external trace layer (stable IDs, typed links, status, last-used context, unresolved issue, next test) may improve recovery of prior research state compared with raw transcript search alone.

**Prediction:** In a blinded return-to-project task, trace-assisted retrieval reduces missed dependencies and reconstruction time without increasing unsupported claims.

**Minimum test:** Create a fixed set of hand-labeled project-return questions and gold source artifacts; compare transcript-only retrieval, lexical/metadata retrieval, and trace+graph retrieval. Score correctness, source fidelity, contradiction recall, and time/cost.

## Metrics to avoid false progress

Track separately:
- retrieval relevance: Recall@k, Precision@k, nDCG/MRR;
- provenance correctness: whether claims link to the right source and revision;
- contradiction recall: whether relevant conflicts are surfaced;
- structural utility: whether candidate nodes help on held-out tasks;
- robustness: behavior under missing edges, stale sources, and irrelevant high-degree hubs;
- cost: review time, query latency, storage and maintenance;
- calibration: whether uncertain/proposed nodes remain explicitly uncertain.

Do not use graph degree, centrality, number of links, cluster size, or semantic similarity as a proxy for truth. More connectivity may improve alternative routes but also increase noise, cost, and error propagation.

## Negative evidence and guardrails

- Biological analogies do not prove software or cognitive mechanisms.
- A graph junction is not the same as a developmental hyphal knot.
- Increased connectivity is not universally optimal; fungal studies explicitly describe construction-cost/efficiency/robustness trade-offs.
- Persistent directional behavior is not the same as conscious memory.
- A convergent cluster may be a false association or duplicate.
- An AI-generated edge is a proposal, not evidence; keep deterministic provenance and validation paths.
- Do not let a component change the success criteria used to approve its own changes.
- No implementation or benchmark results are claimed by this report.

## Research diary

- **Date:** 2026-12-18
- **Main observation:** Literature provides concrete examples of networks whose topology and flow change over time, plus separate work on adaptive rewiring and environmental traces.
- **Interpretation:** The most productive transfer is a multi-mechanism architecture: weight updates + topology updates + contextual constraints + persistent provenance/traces.
- **Status:** Supported as a design direction by cross-domain analogies; the software benefit remains a hypothesis.
- **Next action:** Run one small retrieval experiment comparing fixed topology, graph expansion, and candidate-node formation; separately test trace-assisted project continuity.
