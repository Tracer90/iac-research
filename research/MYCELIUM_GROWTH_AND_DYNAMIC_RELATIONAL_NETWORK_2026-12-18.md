# Mycelium Growth and Dynamic Relational Networks

**Date:** 2026-12-18  
**Status:** CONCEPTUAL MODEL / HYPOTHESIS — analogy and research framing only; not a validated biological or cognitive mechanism.  
**Purpose:** Preserve the user's mycelium-on-grain/substrate analogy as a structural extension of the Shroomy/IAC dynamic-weight and matrix-first research directions.

## Core intuition

A developing system does not merely adjust weights among a fixed set of elements. It can also grow new paths, form local hubs or clusters, connect previously separate regions, enter new parts of its environment, and reorganize its topology. Existing relations may strengthen, weaken, become dormant, or become useful again as context changes.

The mycelium analogy is intended to keep both processes in view:
1. **Adaptation within a structure:** existing relations change strength.
2. **Structural growth:** the set of nodes and relations itself changes.

The analogy does not claim that cognition or software literally behaves like fungal biology.

## Mapping (provisional)

| Mycelium / substrate image | Candidate system-level interpretation | Limit |
|---|---|---|
| Grain / initial inoculum | Seed concepts, observations, data, and initial capabilities | Not a one-to-one biological equivalence |
| Substrate | Environment, context, available inputs, resources, constraints | Environment is not merely passive input |
| Hyphae and branching | Relational paths and newly explored connections | A connection alone does not establish truth or usefulness |
| Hyphal knot / local concentration | Candidate hub or cluster where multiple paths converge | Structural convergence may be noise; stability and function must be tested |
| Colonization / extension | Expansion into a new domain or linking previously separate regions | More coverage is not automatically better |
| Changing growth direction | Reweighting, rerouting, or changing priorities in response to feedback | Requires an explicit update rule in an implementation |
| Dormant or less-used paths | Weak/inactive relations that may be reactivated under another context | Do not equate low current activity with permanent uselessness |

## Formal sketch

Represent the system at time t as a changing graph:

`G_t = (V_t, E_t, W_t, C_t)`

- `V_t`: current nodes or representations.
- `E_t`: current relations.
- `W_t`: relation weights or strengths.
- `C_t`: contextual conditions and provenance attached to nodes/relations.

A transition may change weights and topology together:

`G_{t+1} = F(G_t, observations_t, context_t, constraints_t)`

This is a notation for a research question, not a specified or tested algorithm. A matrix can encode one chosen slice of the graph (for example, weighted adjacency), but does not by itself capture all semantics, provenance, context, or growth rules.

## Candidate hypothesis HYP-MYC-001

**Hypothesis:** In some bounded knowledge or retrieval tasks, allowing the representation to create candidate relational nodes from converging paths may recover useful cross-domain connections that weight adjustment over a fixed set of nodes misses.

**Status:** PROPOSED / UNTESTED.

**Competing explanations:** The apparent new node may be a naming convenience, a duplicate of an existing concept, a spurious association, a retrieval artifact, or a retrospective pattern imposed after seeing the outcome.

**Falsifiable prediction:** On a held-out set of cross-domain queries, a system with explicit candidate-node formation will retrieve or explain some relevant source relations missed by a fixed-topology, weight-adjustment baseline, without unacceptable increases in irrelevant links, provenance errors, or contradictions missed.

**Minimal test:**
1. Select a small, source-grounded corpus and freeze query/answer labels before comparison.
2. Build a fixed-topology baseline and a variant allowed to propose candidate hubs from converging paths.
3. Require every proposed node and edge to point to source records and retain an uncertainty/status label.
4. Compare relevant-source recall, precision, provenance correctness, contradiction surfacing, and review cost on held-out queries.
5. Manually inspect false-positive hubs. Do not treat analogy or graph centrality as evidence of truth.

## Design constraints

- Keep observation, analogy, hypothesis, implementation, and test result distinct.
- A candidate node is not canonical until duplicates and source provenance are checked.
- Preserve weak links as tentative where future context may matter; do not indiscriminately strengthen every association.
- Prune or deactivate only under documented criteria, retaining history and allowing reactivation where appropriate.
- Separate a relation's strength/relevance from the truth status of the claims it connects.
- Changes to topology and weights must be traceable and, where feasible, reversible.
- The system may propose structural changes, but proposal is not permission to deploy them.
- No claim is made that the repository currently implements adaptive mycelial growth or autonomous structural self-modification.

## Links to existing research directions

- Matrix-first research: matrices encode selected relational structure; compare their expressive and operational trade-offs with graph representations.
- Hybrid retrieval: graph expansion and structural signals may reveal paths across different wording, but need bounded traversal and source-grounded evaluation.
- Evidence/dependency graph: a newly proposed relation must not silently upgrade epistemic status; provenance and invalidation semantics remain essential.
- AI as optional layer: an AI component may propose candidate links or clusters, while deterministic storage, provenance checks, evaluation, and change control remain available without it.

## Research diary entry

- **Date:** 2026-12-18
- **Claim:** Growth can involve changing both relational weights and network topology; converging paths may form useful higher-order nodes.
- **Status:** Hypothesis / conceptual analogy.
- **Provenance:** User's discussion of continuous weight correction and mycelium colonizing grain/substrate with hyphal knots; formalized here as a candidate model.
- **Prediction:** Candidate-node formation can improve held-out cross-domain retrieval in at least one bounded task versus fixed topology, subject to precision/provenance constraints.
- **Next minimal test:** Define a small labeled corpus and compare fixed-topology vs candidate-node variant; no benchmark run yet.
