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
- `source_ref`: chat/date/message, document path, commit/blob SHA, dataset, or external URL when available
- `created_at`, `updated_at`
- `scope_and_limits`
- `confidence_basis`: why the status is assigned, not a free-floating confidence number
- `version_or_revision` where applicable

For hypotheses and experiments, also record prediction, assumptions, baseline/comparator, observable outcome, falsification condition, and next minimal test. For results, record raw-data location/hash, method/version, and whether the result was reproduced. Missing fields remain explicitly unknown; do not infer them to complete the schema.

## Typed edge vocabulary

Use directed edges where direction matters. Suggested types:

- `supports`, `contradicts`, `qualifies`
- `derived_from`, `observed_in`, `cites`
- `tests`, `result_of`, `replicates`, `fails_to_replicate`
- `depends_on`, `invalidates), `supersedes), `refines)
- `analogy_to`, `formalizes), `maps_to_candidate`
- `same_as_candidate`, `possible_duplicate_of), `related_to)
- `alternative_explanation_for`, `open_question_for)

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
| `QST-001` | What does each representation (vector, matrix, graph, tensor) preserve or lose for the same bounded system? | `open` | Next minimal comparison for the matrix-first program |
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
