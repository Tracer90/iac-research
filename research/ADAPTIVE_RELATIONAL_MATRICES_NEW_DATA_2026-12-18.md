# Adaptive relational matrices: new literature update and next test
Date: 2026-12-18
Status: literature update / conceptual synthesis. No IAC benchmark has been run.

## Why this update matters

The previous mycelium note treated adaptive weights and adaptive topology as separate dimensions. Recent work on dynamic graph learning adds a third dimension: **the representation and update policy can themselves adapt over time**. This aligns with the user's observation that they not only strengthen or weaken connections, but also change how they decide which connections to strengthen, preserve, restore, or create.

This is a research direction, not evidence that IAC already implements such a mechanism or that cognition literally behaves like a graph neural network.

## New source anchors

1. Zheng, Yi & Wei, *A survey of dynamic graph neural networks* (published online 2024; journal volume 2025). Reviews approaches for incorporating temporal dependencies into evolving graph topology and attributes, and highlights scalability, heterogeneous information, memory-enhanced models, and theoretical analysis as open challenges.
   - https://link.springer.com/article/10.1007/s11704-024-3853-2

2. Jin et al., *Memory-based Walk-enhanced Dynamic Graph Neural Network for Temporal Graph Representation Learning* (2025). Combines evolving node memory, time-constrained walks, neighborhood structure and temporal decay; reports comparisons on six datasets. Relevant as an example of separating long-term stored state from short-term event influence.
   - https://doi.org/10.1016/j.neucom.2025.129759

3. Peng et al., *TriAdapt-DGNN: Triple adaptive dynamic graph neural network for temporal link prediction* (2026). Describes co-evolution of structure and features, edge-level gating, complementary graph clusters, continuous-time evolution, and compute-aware memory allocation; reports evaluation across six benchmarks and multiple negative-sampling protocols. This is a recent method-specific result, not a general guarantee.
   - https://doi.org/10.1016/j.neucom.2026.133720

4. Lee et al., *AdaTKG: Adaptive Memory for Temporal Knowledge Graph Reasoning* (arXiv, 2026). Models entities as evolving processes and updates per-entity memory on observed facts using a learnable exponential moving average; reports gains over temporal-knowledge-graph baselines.
   - https://arxiv.org/abs/2605.07121

5. Isufi et al., *Topological signal processing and learning: Recent advances and future challenges* (2025). Explains a limitation of ordinary graphs: edges encode pairwise relations, while simplicial/cell complexes can represent higher-order structure. This is directly relevant to the question of whether an IAC “conceptual knot” should be a node, a cluster, or a higher-order relation.
   - https://doi.org/10.1016/j.sigpro.2025.109930

6. Sun et al., *Adaptive graph diffusion networks: compact and expressive GNNs with large receptive fields* (2025). Uses node- and channel-dependent weights over different neighborhood-hop distances and addresses oversmoothing. Useful warning: aggregating too much neighboring information can blur distinctions rather than improve understanding.
   - https://link.springer.com/article/10.1007/s10462-025-11114-z

## Matrix model refinement

Represent the research state at time t as a tuple rather than a single matrix:

- X_t: node/state features (what each item currently records)
- A_t: adjacency or relation-existence matrix (which links exist)
- W_t: weighted relation matrix (strength, priority, or utility of existing links)
- C_t: context/scope compatibility
- P_t: provenance and temporal history
- U_t: update policy (rules/thresholds that decide when to add, remove, strengthen, weaken, or decay links)

A candidate update is:

A_(t+1) = F_A(A_t, W_t, X_t, C_t, P_t; U_t)
W_(t+1) = F_W(A_(t+1), W_t, X_t, C_t, P_t; U_t)
U_(t+1) = F_U(U_t, observed_error_t, task_feedback_t, cost_t)

These are **abstract placeholders**, not a trained or validated IAC algorithm. They make three levels explicit:
1. state adaptation (X/W change);
2. topology adaptation (A changes);
3. policy adaptation (U changes).

Truth/evidence status must not be encoded as mere edge weight. A strong relation can still be false; a weak relation can be well-supported but currently irrelevant. Keep at least separate fields for epistemic status, relevance, confidence, and provenance.

## Candidate invariant

**Adaptive growth must be evidence-bounded and reversible where possible.** A new connection may be proposed by analogy or association, but it does not become evidence merely because it fits the graph. Every important edge/node should retain its origin, context, status, and a way to challenge or retract it. Prefer adding links when they improve a measurable task enough to justify added complexity.

## Updated hypotheses (not tested)

- HYP-MYC-004 — Policy adaptation: adapting the rule for changing weights/topology can improve performance when task conditions shift, compared with adapting weights/topology under a fixed update policy.
- HYP-MYC-005 — Context gating: context-sensitive edge activation reduces false cross-context retrieval compared with a global weight-only ranking.
- HYP-MYC-006 — Higher-order relations: representing some conceptual knots as typed clusters/hyperedges/simplicial structures improves retrieval for genuinely multi-way dependencies, but may cost more and can overfit small archives.

## Minimal discriminating test

Build a small, manually auditable research graph from 30–60 archived items. For each item, record stable ID, type, timestamp, source/provenance, context, epistemic status, and explicit relations. Create held-out questions whose answer requires joining at least two contexts, including some misleading analogies and some outdated claims.

Compare four variants first, keeping the same corpus and questions:
1. fixed topology + fixed update policy;
2. adaptive weights + fixed topology/policy;
3. adaptive topology + fixed policy;
4. adaptive weights/topology + adaptive policy.

Then add context gating and higher-order structures as separate ablations, not all at once.

Measure:
- held-out answer/retrieval accuracy;
- unsupported-link rate;
- contradiction/context-mismatch rate;
- provenance completeness;
- correction success after a deliberately planted error;
- cost per query and graph growth.

Split by source/session before tuning to prevent leakage. Report failures and confidence intervals where sample size permits. If the graph is too small for meaningful statistics, label results as a pilot rather than proof.

## Decision rule

Do not choose the most complex model by default. Keep a mechanism only if it improves held-out performance or correction quality enough to justify its storage, compute, and error-propagation costs. A negative result is useful: it may show that a simpler weighted graph or explicit provenance is sufficient.

## Research diary entry

- Date: 2026-12-18
- Topic: dynamic matrices and adaptive update rules
- Status: literature-backed design proposal; project hypotheses untested
- Observation: contemporary dynamic-graph work explicitly models temporal memory and structural/feature co-evolution.
- Inference: IAC's proposed model should distinguish adaptation of values, links, context filters, and update policy.
- Unknown: whether these extra mechanisms improve retrieval on the user's own archive.
- Next test: build the 30–60-item pilot graph and run the four-way ablation before expanding the architecture.
