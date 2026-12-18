# Provisional Relation Candidate Queue — 2026-12-18

Status: **pilot seeds only; not a completed repository-wide scan**  
Branch: `research/repository-landscape-audit-dec-2026`  
Purpose: expose potentially useful cross-links that may remain unmarked because the archive is only partially annotated.

## Method and limitations

This queue is seeded from the project artifact names, recorded research summaries, and open PR descriptions currently available in the working context. The GitHub file-content endpoint returned 404 for attempts to re-read branch files during this pass, so the queue does **not** claim fresh full-text inspection of every listed artifact. Treat each proposed relation as `candidate_relation / unreviewed`, not as an accepted edge or evidence of correctness.

Candidate discovery asks: “What should be compared next?” It does not answer: “Is this relation true?”

## Candidate records

| ID | Source A | Source B | Candidate relation | Why surfaced | Evidence status | Next minimal review |
|---|---|---|---|---|---|---|
| REL-CAND-001 | `UNMARKED_RELATION_DISCOVERY_2026-12-18.md` | `SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | schema-implements-protocol | Both concern candidate links, missing edges, and open-world relation states. | unreviewed; likely direct design dependency | Compare required fields and states against schema; record omissions and contradictions. |
| REL-CAND-002 | `UNMARKED_RELATION_DISCOVERY_2026-12-18.md` | `ARTIFACT_REGISTRY.md` | registry-coverage | Protocol expects discoverable artifacts and provenance; registry may not yet list all related records. | unreviewed; completeness unknown | Enumerate branch tree and compare every research artifact against registry entries. |
| REL-CAND-003 | `SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | `ADAPTIVE_RELATIONAL_MATRICES_NEW_DATA_2026-12-18.md` | schema-to-matrix-model | Graph schema and matrix research need consistent meanings for features, similarity, adjacency, and candidate relations. | unreviewed; semantic alignment unknown | Extract matrix definitions from both files; flag overloaded symbols and untyped edges. |
| REL-CAND-004 | `MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md` | `DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md` | analogy-to-literature-check | One artifact develops the mycelium/network analogy; the other is a deeper research synthesis on adaptive networks. | unreviewed; overlap is not independent confirmation | Separate biological claims, external sources, and IAC analogies; check each factual claim against its source. |
| REL-CAND-005 | `MULTI_BRANCH_COGNITIVE_FILTER_2026-12-18.md` | `FORMAL_VERIFICATION_FAILURE_MODES.md` | task-specification-fidelity | Filter branches and formal verification both need to distinguish valid internal derivation from fidelity to the original task/specification. | candidate; supported by project summaries, not freshly re-read here | Compare failure taxonomies; check whether spec mismatch invalidates dependent downstream claims. |
| REL-CAND-006 | `MULTI_BRANCH_COGNITIVE_FILTER_2026-12-18.md` | PR #24, invariant-retention experiment | research-to-evaluation | Filter requirements can potentially map to preregistered stressors and outcome measures. | candidate; PR description available, test status not independently run | Map each proposed invariant to a fixture, observable metric, and decision rule; mark unmapped requirements. |
| REL-CAND-007 | `UNMARKED_RELATION_DISCOVERY_2026-12-18.md` | PR #20 / PR #21, dependency-probe experiments | blind-spot-method-transfer | Both address finite probes missing hidden dependencies; candidate discovery also risks missing links outside the retrieved pool. | candidate; conceptual transfer, not proof of equivalence | Compare failure modes: zero-baseline masking, correlated probes, query/retrieval blind spots; do not combine metrics without common labels. |
| REL-CAND-008 | `PROJECT_MAP.md` | `ARTIFACT_REGISTRY.md` | navigation-consistency | Map and registry should provide complementary navigation; divergence can hide artifacts or imply false completeness. | unreviewed | Compare paths, IDs, branch/ref, status, and missing entries after obtaining a full tree. |
| REL-CAND-009 | Cross-session research notes | repeated statements in later chats | continuity-with-provenance | Recurrence may indicate a stable invariant, copied text, or dependence on a shared prior source. | unknown until source lineage checked | Track original source handle and copy lineage; never count repeated copies as independent corroboration. |
| REL-CAND-010 | Mycelium analogy | dynamic graph / temporal memory literature | analogy-to-mechanism bridge | Branching, local growth, pruning, and temporal reweighting may suggest candidate update rules. | hypothesis only | For each proposed transfer, state a mechanism, boundary conditions, and falsifiable prediction; reject purely verbal similarity. |

## Required fields for every future candidate

- `candidate_id`
- `source_a`, `source_b` (stable path/URL plus branch or commit when known)
- `candidate_relation_type`
- `discovery_channel` (lexical, alias, sparse-feature, metadata/context, graph-neighbourhood, temporal/version, semantic, human)
- `reason surfaced`
- `source spans / locators` (required before acceptance)
- `status`: `unreviewed | accepted | rejected | deferred | needs_source`
- `reviewer rationale`
- `reviewed_at`
- `independent_source?` and `copy lineage` where relevant

## Initial self-audit

1. **Coverage gap:** this queue is seeded, not exhaustive. Missing candidates remain `not_examined`, not `reviewed_no_relation`.
2. **Provenance gap:** several rows are based on artifact titles and recorded summaries; they require direct source-span review before acceptance.
3. **Evaluation gap:** no candidate recall, precision, duplicate-source rate, or review-time measurement has been collected.
4. **Control gap:** future pilot must include random unlinked pairs and known positive/negative controls, not only plausible-looking links.
5. **Status gap:** similarity score is only a queue-priority signal. It must not upgrade epistemic status.

## Minimal next audit

1. Obtain a complete recursive file tree for the target branch.
2. Build an inventory with stable path, blob SHA, artifact ID, date, and status.
3. Compare inventory against `ARTIFACT_REGISTRY.md` and `PROJECT_MAP.md`.
4. Extract source-grounded snippets for the ten candidates above and add negative/control pairs.
5. Only then label accepted/rejected relations and compute retrieval metrics.

## Decision

**Proceed with inventory and provenance reconciliation before installing dependencies or expanding the conceptual model.** Current evidence supports a process gap (incomplete visibility/annotation), not a claim that any specific candidate relation is already true.


## Tree-audit addendum — 2026-12-18

The recursive branch tree was subsequently inspected at commit `814dfaff10542258b1e50315b823e5f8485a995f` (73 tree entries, 61 blobs, 21 files under `research/`). The first candidate list above is therefore superseded by this addendum where branch scope differs.

**Correction to REL-CAND-005:** `research/FORMAL_VERIFICATION_FAILURE_MODES.md` is an anchor on `research/mathematical-radar-dec-2026`, not a file in this branch's research directory. Treat this as a cross-branch candidate with branch + blob SHA as identity, not as a same-branch file pair.

New candidates REL-CAND-011 through REL-CAND-020 and the complete bounded research-file inventory are documented in `research/REPOSITORY_INVENTORY_RELATION_AUDIT_2026-12-18.md`.

Highest-value implementation gap found in selected source reads: the proposed graph schema distinguishes candidate/unreviewed relations and open-world absence states, while the inspected `memory/evidence_graph.py` stores only reviewed typed edges and has no explicit candidate queue. This is a **source-grounded structural difference** in the inspected implementation, not a claim that no other branch or component implements it.

Next step: map schema fields and relation types to `memory/evidence_graph.py` and `memory/store.py`, then review the legacy `axis_of_transition/sections/06_природа_связей.html` for relation concepts that may be missing from the newer formalization.
