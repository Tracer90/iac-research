# Shroomy/IAC Research Graph and Stable IDs

**Created:** 2026-12-18  
**Status:** PROPOSED — archive schema and indexing protocol, not a validated knowledge graph or implemented software component.  
**Purpose:** Preserve continuity across chats, notes, branches, hypotheses, and research artifacts so that a thought can be found without reconstructing the whole conversation.

## Core rule

Assign a stable ID to each distinct research object, not to every repeated mention. Keep the original source and history. A later formulation may refine or supersede an earlier one, but must not silently erase it. Links express a typed relationship, not truth.

## ID namespaces

| Prefix | Object | Example |
|---|---|---|
| `THO` | Individual thought or observation captured from a chat | `THO-2026-12-18-001` |
| `CON` | Concept / working definition | `CON-001` |
| `HYP` | Falsifiable hypothesis | `HYP-001` |
| `QST` | Open question | `QST-001` |
| `EXP` | Experiment or test protocol | `EXP-001` |
| `RES` | Result, including negative or inconclusive result | `RES-001` |
| `ART` | Durable artifact: document, code, dataset, archive | `ART-001` |
| `DEC` | Explicit research decision | `DEC-001` |
| `SRC` | External source or source conversation | `SRC-001` |
| `ISS` | Contradiction, unresolved discrepancy, or failure mode | `ISS-001` |

IDs are permanent and never reused. Human-readable titles may change. IDs must not encode a truth rating. If multiple candidate items may be duplicates, keep them separate until the match is established, then connect them with `same_as_candidate` or `possible_duplicate_of`.

## Minimum record schema

Every node should contain only fields applicable to its type:

- `id`, `type`, `title`
- `status`: `captured`, `working`, `proposed`, `tested`, `supported_in_scope`, `refuted_in_scope`, `superseded`, `unknown`
- `summary`: concise statement in its own terms
- `source_ref`: chat/date/message, document path, commit/blob SHA, dataset, or external URL when available; if absent, record `source_unknown` explicitly
- `recorded_time`: when the archive captured this record; unknown is allowed
- `valid_time`: interval/date/condition when the claim or event applies; unknown is allowed and must not be inferred from `recorded_time`
- `created_at`, `updated_at`: record-maintenance timestamps, distinct from `recorded_time` and `valid_time`
- `context_scope`: domain, population, version, environment, or other scope needed to interpret the record
- `scope_and_limits`
- `confidence_basis`: why the status is assigned, not a free-floating confidence number
- `version_or_revision` where applicable
- `conflict_status` where relevant: `unresolved`, `context_separated`, `temporally_superseded`, `resolved_by_evidence`, or `suspected_manipulation`; use the last value only with evidence, and leave the field absent when irrelevant
- `revision_reason` and `revises_or_conflicts_with` when changing or challenging a prior record

For hypotheses and experiments, also record prediction, assumptions, baseline/comparator, observable outcome, falsification condition, and next minimal test. For results, record raw-data location/hash, method/version, and whether the result was reproduced. Missing fields remain explicitly unknown; do not infer them to complete the schema.

## Typed edge vocabulary

Use directed edges where direction matters. Suggested types:

- `supports`, `contradicts`, `qualifies`
- `derived_from`, `observed_in`, `cites`
- `tests`, `result_of`, `replicates`, `fails_to_replicate`
- `depends_on`, `invalidates`, `supersedes`, `refines`
- `analogy_to`, `formalizes`, `maps_to_candidate`
- `same_as_candidate`, `possible_duplicate_of`, `related_to`
- `alternative_explanation_for`, `open_question_for`

Every edge should have `from`, `type`, `to`, and ideally `source_ref` plus a short `rationale`. An analogy edge does not imply equivalence; a supports edge does not by itself establish proof.

## Thought-to-research workflow

1. **Capture:** preserve a short thought in its original wording or a clearly marked paraphrase; record source and date.
2. **Resolve:** search for existing IDs and similar concepts before creating a new canonical concept. Do not merge ambiguous matches automatically.
3. **Classify:** thought/observation, concept, hypothesis, question, test, result, artifact, decision, or issue.
4. **Link:** connect it to relevant prior nodes with typed edges; include contradictions and alternative explanations, not just supporting links.
5. **Promote carefully:** a thought becomes a hypothesis only after its claim and a falsifiable prediction are stated. A hypothesis becomes a result only after a test and its evidence are recorded.
6. **Revise without erasing:** when a source or assumption changes, mark affected descendants as needing review; preserve independent branches and historical results.
7. **Stop:** do not repeat a settled discussion unless a new distinction, source, prediction, counterexample, or evidence-backed correction appears.

## Initial seed nodes (indexing candidates, not newly verified results)

| ID | Working title | Status | Initial links / note |
|---|---|---|---|
| `CON-001` | Observation → hypothesis → verification → result → model update | `working` | Research workflow; see provenance and evidence-graph work |
| `CON-002` | Preserve provenance and invalidate dependent conclusions when upstream assumptions change | `working` | Relates to `memory/evidence_graph.py`; structural implementation does not prove semantic correctness |
| `CON-003` | Matrices as primary formal research workstream, philosophy as hypothesis generator | `proposed` | See `MATRIX_FIRST_PHILOSOPHY_BRIDGE_2026-12-18.md` on mathematical radar branch |
| `HYP-001` | Some novel thought content may arise from reconfiguration of relations/weights/context among familiar representations | `proposed` | Competing explanations include new input, internal/body state, retrieval, stochastic association, retrospective interpretation; not a universal cognition claim |
| `QST-001` | What does each representation (vector, matrix, graph, tensor) preserve or lose for the same bounded system? | `working` | Next minimal comparison for the matrix-first program |
| `DEC-001` | Current stage is archive assembly and preparation for writing, not theory validation | `working` | Use minimal checks to sort and characterize material, not to imply the whole architecture is proven |

These IDs are introduced by this document only. They are not yet propagated into all older files or chats. Before bulk backfilling, test the schema on a small representative set and review collisions.

## Suggested repository layout (proposal)

- `research/graph/README.md` — rules and navigation entry point
- `research/graph/nodes/` — one record per durable concept/hypothesis/question/decision where useful
- `research/graph/edges.csv` or `edges.jsonl` — typed relationships with provenance
- `research/graph/sources.csv` — source registry for chats, files, commits, datasets
- `research/graph/CHANGELOG.md` — additions, merges, splits, corrections

Do not create thousands of tiny files immediately. First validate a compact index/table and a few representative records. Choose Markdown/CSV/JSONL only after checking retrieval and maintenance cost.

## Minimal acceptance checks before scaling

- Every nontrivial node has a stable unique ID and a source or an explicit `source_unknown`.
- Every edge has an allowed type and points to existing IDs.
- Repeated paraphrases are not counted as independent evidence.
- Contradictions and alternative explanations can coexist.
- A changed node can mark dependent claims for review without invalidating unrelated nodes.
- A reader can trace a summary claim back to the original source and determine whether it was proposed, tested, reproduced, or remains unknown.
- The graph can be rebuilt from versioned records; no claim depends only on hidden chat context.

## Current limitation

This is a proposed archival schema. No graph has yet been populated at scale, no retrieval benefit has been measured, and the seed nodes are an initial index proposal rather than evidence of a complete or validated theory.


## Hybrid dynamic retrieval — lexical, graph, matrix, and optional AI signals

**Status:** PROPOSED research direction. This section specifies a candidate retrieval architecture, not a measured improvement.

Search should not depend only on exact words or an AI-generated semantic interpretation. A query can be resolved through several complementary channels, including deterministic algorithms and matrix-based representations:

1. **Lexical retrieval:** normalized tokens, exact phrases, aliases, stemming where appropriate, and BM25 or TF-IDF weighting. Preserve exact-ID and exact-phrase lookup as high-precision paths.
2. **Metadata filtering:** type, status, date, source, branch, version, topic, and evidence status. Filters should be explicit and inspectable.
3. **Matrix-based retrieval:** represent records as sparse term-feature vectors; use an inverted index or sparse matrix operations to score query-record overlap. A term-document matrix, record-feature matrix, or record-record similarity matrix serves different purposes and must not be conflated.
4. **Graph traversal:** after retrieving seed nodes, expand through selected edge types and bounded depth (for example, source, derived-from, contradicts, tests, depends-on). Penalize excessive distance and prevent cycles from flooding the result set.
5. **Structural signals:** use link counts, shared-neighbor overlap, graph neighborhoods, co-occurrence, or transition weights to find related ideas that use different wording. Treat these as relevance clues, not evidence of truth.
6. **Optional semantic retrieval:** embeddings or an AI reranker may help when wording differs substantially, but must be optional, separately labeled, and never the sole route to a result.
7. **Dynamic query composition:** identify candidate query facets (terms, concepts, IDs, dates, source constraints, relation types); combine channel scores with configurable weights; use the user's selection or correction as feedback to adjust the next search.
8. **Explainable result card:** for each hit, show why it appeared (matched terms, matrix score, graph path, metadata filter, semantic match), source/provenance, status, and important contradictions. Keep score and epistemic status separate.

### Candidate scoring model

A bounded first implementation could normalize each available channel score to a comparable range and combine them:

`score(q,n) = w_l L(q,n) + w_m M(q,n) + w_g G(q,n) + w_s S(q,n)`

where `L` is lexical relevance, `M` metadata fit, `G` graph/structural relevance, and `S` optional semantic similarity. Weights must be tuned on a labeled retrieval set, not chosen because the formula looks plausible. If a channel is unavailable, renormalize only under a documented rule; do not silently treat missing evidence as zero relevance. Keep exact-ID lookup as a separate deterministic override.

### Matrix distinction

A sparse term-document matrix answers “which records share query features?” A record-record similarity matrix answers “which records resemble each other under a chosen feature space?” A graph adjacency matrix answers “which explicit relations connect records?” A transition matrix represents weighted movement between states or records under a defined process. These matrices have different semantics; one must not be substituted for another without specifying what the entries mean.

### Minimal retrieval pilot

- Build a small manually labeled set of real queries and relevant source records, including paraphrases, ambiguous wording, contradictory claims, and exact-ID lookups.
- Compare lexical-only baseline against lexical + metadata, then add graph expansion, then matrix similarity, and only then optional semantic retrieval.
- Measure Recall@k, Precision@k, reciprocal rank or nDCG where labels permit; also measure provenance correctness, contradiction surfacing, latency, and maintenance cost.
- Include negative cases where semantically similar records are irrelevant or conflict with the query.
- Keep a held-out query set. Record queries, expected records, scores, versions, and errors.
- Treat a better retrieval score as evidence only for this bounded dataset and task. It does not validate the research claims stored in the graph.

### Failure modes to track

- repeated paraphrases falsely counted as independent evidence;
- popular/high-degree nodes dominating results;
- relation traversal crossing branches or versions without warning;
- a semantic match hiding a direct contradiction;
- sparse lexical features missing genuinely related concepts;
- opaque or unstable weights;
- query feedback reinforcing a narrow result loop;
- relevance ranking being mistaken for truth, authority, or proof.

### Design rule

Use the simplest combination that measurably improves retrieval on a labeled pilot. Deterministic lexical, metadata, sparse-matrix, and graph methods should remain useful without an AI model; AI is an optional channel, not the foundation or arbiter of truth.


## Architecture invariant — AI is an optional layer, not the core

**Status:** PROPOSED architectural invariant; implementation compliance has not yet been audited end-to-end.

The Shroomy/IAC core must not depend on an AI model to exist or to perform its basic deterministic work. AI is an optional adapter/capability layer that can be connected, replaced, or disabled without destroying the core data model, provenance, typed relationships, matrix/graph operations, exact and lexical retrieval, or rule-based checks.

- **Core:** canonical records and IDs, provenance, typed relations, matrix/data structures, deterministic algorithms, explicit rules, dependency tracking, validation interfaces, and reproducible evaluation.
- **Optional adapters:** language models, embeddings, AI rerankers, external services, plugins, and other specialized tools.
- **Interface rule:** adapters consume and return explicit, inspectable inputs/outputs. Their outputs retain source, method/model/version when available, and epistemic status; generated interpretations must not silently become facts.
- **Degradation rule:** when AI is unavailable, the system should continue its supported deterministic workflows. Functions genuinely requiring language generation or interpretation may be unavailable, but core records and operations remain usable.
- **Replaceability rule:** no core identity, truth status, or stored relation may depend solely on one provider's private representation or undocumented behavior.
- **Evaluation rule:** test core behavior with AI disabled, then evaluate any AI adapter as a separate optional channel against the same bounded tasks and baselines.

This invariant does not claim the current repository already satisfies it. Next minimal test: define a small core workflow (load records, exact/lexical/matrix/graph retrieval, provenance display, dependency/rule checks), run it with AI disabled, and record which steps pass, fail, or are not implemented.


## System-level invariant — AI can be generated, adapted, and replaced by the system

**Status:** PROPOSED conceptual invariant; no implementation or autonomous self-modification capability is implied.

The system is the enclosing architecture; AI is a possible interaction, analysis, and transformation channel within it, not the definition of the system itself. The system may select, compose, configure, train, or replace task-specific models and algorithms when suitable tools, data, and resources exist. It may also use deterministic procedures without AI.

Keep these levels distinct:

1. **System-level control:** goals, constraints, state, memory, provenance, resource limits, change policy, evaluation, and rollback.
2. **Core mechanisms:** data structures, matrices, graphs, algorithms, explicit rules, retrieval, dependency tracking, and verification.
3. **Adaptive/task-specific components:** parameters or weights, models, heuristics, and algorithms tuned or selected for a bounded task.
4. **Interaction/analysis channels:** language models and other interfaces that interpret, generate, summarize, or propose changes.
5. **Change loop:** observe outcome → detect discrepancy → propose bounded change → test against baseline and constraints → accept, reject, or roll back → record provenance.

A component may propose changes to itself or another component, but proposal is not permission to deploy. Changes must be scoped, versioned, testable, attributable, and reversible where feasible. Preserve a stable control path that can evaluate or reject changes; do not allow an unverified component to rewrite the criteria by which its own success is judged. If the required training data, compute, permissions, or validation are absent, record the capability as unavailable rather than implying the system can create or train a model unaided.

This broadens CORE-001: AI is optional and replaceable, while the system can orchestrate AI as one of its possible components. It remains a design hypothesis until a bounded implementation demonstrates the change loop.


## New research nodes — mycelium and adaptive relational growth (2026-12-18)

These are indexing candidates linked to the deep-research report; they do not upgrade the underlying claims beyond their stated status.

| ID | Working title | Status | Links / next action |
|---|---|---|---|
| `MYC-001` | Mycelium growth and dynamic relational networks | `proposed` | `MYC-002`, `GRAPH-001`, `SEARCH-001`; distinguish weight adaptation from topology growth; run a bounded retrieval comparison |
| `MYC-002` | Deep literature synthesis: mycelium and adaptive networks | `captured` | `MYC-001`, `CON-003`; literature review recorded in `research/DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md`; the synthesis is not a benchmark result |
| `HYP-MYC-001` | Candidate higher-order nodes can improve cross-domain retrieval | `proposed` | Compare fixed topology against candidate-node formation on held-out, source-grounded queries |
| `HYP-MYC-002` | Weight adaptation and topology adaptation have distinct effects | `proposed` | Factorial comparison of fixed/adaptive weights and fixed/adaptive topology |
| `HYP-MYC-003` | Persistent provenance-rich traces improve cross-session continuity | `proposed` | Compare transcript-only, lexical/metadata, and trace+graph retrieval on labeled return-to-project tasks |

**Terminology guardrail:** a graph branch/fusion junction, a biological hyphal knot involved in fruiting-body development, and a proposed conceptual cluster in IAC are three different objects. Use `analogy_to`, not equivalence, unless a precise mapping is independently justified.

## Multi-branch filter addendum — temporal provenance and unresolved conflicts (2026-12-18)

This is a proposed schema refinement from the cross-domain filter pass. It does not replace existing fields and does not authorize a bulk migration.

### Gap found in this schema audit

The current schema describes provenance and typed relations, but the inspected version does not explicitly define separate fields named valid time and recorded time, nor a standard unresolved-conflict state. This is a bounded documentation audit, not a claim that every implementation or other project file lacks equivalent fields.

### Proposed minimum additions

- **valid_time** — the interval, date, or condition during which a claim/event applies; unknown is allowed.
- **recorded_time** — when this archive recorded or learned the item.
- **context_scope** — domain, population, version, environment, or other scope needed to interpret the item.
- **support_status** — whether a relation is evidential support, a derived dependency, an analogy, a contradiction, or only a candidate connection.
- **conflict_status** — resolved by evidence / context-separated / temporally superseded / unresolved / suspected manipulation (use only when evidence warrants it).
- **revision_reason** — why a record or relation changed, with a pointer to the new evidence or decision.
- **revises_or_conflicts_with** — stable IDs of earlier records affected by this update.

Do not merge these into one scalar confidence or edge weight. Preserve existing status and provenance fields if they already cover the same function; avoid duplicate representations.

### Compatibility rule

1. Keep old records valid without requiring invented timestamps.
2. Missing valid time is "unknown", not an inferred date.
3. Record time does not imply validity time: a claim may be added today but refer to an older period.
4. A new record does not automatically delete an old one; preserve history and mark the relation between versions.
5. Similarity, graph reachability, and analogy are retrieval signals, not evidence support by themselves.

### Validation before migration

Test the additions on 10–20 records with at least one dated value change, one same-entity/different-context pair, one unsupported analogy, and one unresolved contradiction. Check that a reviewer can distinguish when a claim applies, when it was recorded, why two items are connected, and whether the connection supports the answer. Only then consider a migration plan.


## Schema consistency pass — 2026-12-18

**Status:** DOCUMENTATION CORRECTION; no records migrated and no runtime graph validator executed.

Corrections made:
- repaired malformed edge-type spellings in the suggested vocabulary;
- aligned the seed question's status with the declared status vocabulary;
- made `recorded_time`, `valid_time`, and record-maintenance timestamps explicitly distinct;
- added `context_scope`, bounded conflict-state vocabulary, and revision trace fields to the minimum schema;
- clarified explicit `source_unknown` handling when provenance is unavailable.

Compatibility constraints:
- these fields are optional when inapplicable or genuinely unknown; do not fabricate historical dates;
- `resolved_by_evidence` requires a source or recorded decision explaining the resolution;
- `temporally_superseded` does not mean the earlier record was false during its own valid interval;
- `suspected_manipulation` is a high-risk interpretation, not a default explanation for disagreement;
- edge type records the relation semantics; it must not replace the node's epistemic status.

**Next validation:** run a small schema pilot against 10–20 source-grounded records, including cross-session project continuity, a time-sensitive claim, an analogy-only link, and an unresolved contradiction. Validate allowed statuses/edge types and source traceability before any bulk backfill.


## Unmarked relation discovery addendum — 2026-12-18

**Status:** PROPOSED. See [`UNMARKED_RELATION_DISCOVERY_2026-12-18.md`](UNMARKED_RELATION_DISCOVERY_2026-12-18.md) for the protocol and falsifiable pilot hypotheses.

The evidence graph is incomplete until reviewed; absence of an edge is not a negative label. Keep candidate relations separate from accepted evidence relations. Minimum candidate states: `unreviewed`, `accepted`, `rejected`, `deferred`, `needs_source`; for pair-coverage accounting separately track `not_examined` and `reviewed_no_relation`. Do not infer either from missing edges.

Keep distinct matrices for feature representation `X`, similarity `S`, reviewed typed adjacency `A`, and candidate links `C`. Candidate ranking is not truth probability. Every proposed edge must retain discovery channel(s), source endpoints, context/time compatibility, detector version, rationale, and review provenance. A semantic/embedding dependency is optional and should be introduced only after a deterministic lexical + metadata + sparse-matrix baseline shows a measurable blind spot.

No archive-wide scan or retrieval benchmark has run. The next step is a small held-out pilot, not automatic bulk backfill.
