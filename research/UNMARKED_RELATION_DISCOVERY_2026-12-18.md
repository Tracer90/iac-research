# Discovering unmarked relations — 2026-12-18

**Status:** DESIGN HYPOTHESIS / research protocol. No archive-wide relation-discovery run has been executed.

## 1. The gap this addresses

The current graph and registry are incomplete by design. Some records are not yet marked, some relations are only implicit in wording or shared context, and some similar-looking records may be unrelated. Therefore, the current graph is a partial observation of the project, not the project's complete relational structure.

A key consequence: **absence of a recorded edge is not evidence that no relation exists.** It may mean unreviewed, undiscovered, out of scope, or genuinely unrelated. Those states must not be collapsed.

This note addresses discovery of candidate relations, not automatic promotion of candidates into facts.

## 2. Self-application of the Cognitive Filter

### Validate
- Current inputs: inspected project map, graph schema, registry, mycelium/matrix notes, and multi-branch filter note.
- Limitation: these are selected anchors, not a complete repository/chat/archive inventory.
- Missing evidence: no archive-wide similarity scan, no canonical ID collision scan, no measured candidate recall, and no user-judged relation labels.
- Therefore, claims about how many links are missing or how well a detector would recover them remain unknown.

### Verify
The existing schema already proposes lexical retrieval, metadata filters, matrix-based retrieval, graph traversal, structural signals, and optional semantic retrieval. The gap is not merely another similarity score: the workflow needs to represent the *unreviewed candidate pool*, its discovery provenance, and its blind spots without pretending that current explicit edges are complete.

### Decide
Do not backfill all relations manually or let one semantic model auto-create canonical edges. Add a separate candidate-discovery layer and test it on a bounded, source-grounded sample first.

## 3. Two graphs, not one

Maintain two related but distinct structures:

1. **Evidence graph:** reviewed claims and relations with source, scope, epistemic status, and rationale.
2. **Candidate graph / queue:** possible links proposed by retrieval signals but not yet accepted. Candidate links are suggestions, not evidence.

A candidate relation should minimally record:
- stable candidate ID;
- source record ID and target record ID, or unresolved source handles if IDs are not assigned yet;
- candidate relation family (same-topic, possible-duplicate, temporal continuation, shared dependency, contradiction candidate, analogy, derivation, common source, or unknown);
- discovery channels that surfaced it (lexical, metadata, sparse matrix, graph neighborhood, temporal, semantic, human);
- matched features/path and a concise explanation;
- source branch/path/blob or conversation locator for both endpoints where available;
- context overlap and context mismatch indicators;
- review state: `unreviewed`, `accepted`, `rejected`, `deferred`, or `needs_source`;
- reviewer/decision provenance and reason when reviewed;
- detector/version and capture time.

Candidate score is a *queue priority*, not truth probability. If calibrated probabilities are not available, label scores as uncalibrated ranking scores.

## 4. Candidate generation: multiple imperfect views

Generate candidate pairs through complementary channels; do not require a prior edge or complete node labels.

| Channel | Finds | Main blind spot / false-positive risk |
|---|---|---|
| Lexical / aliases / exact phrase | Shared terms, renamed concepts, copied passages | Misses paraphrases; common words create noise |
| Sparse term-feature matrix | Distributed overlap across terms/features | Depends on feature design; overlap is not meaning |
| Metadata/context | Same project, topic, branch, period, artifact family | Shared metadata can create broad irrelevant clusters |
| Existing graph neighborhood | Indirect relations and dependency paths | Existing omissions propagate into discovery |
| Time/version comparison | Revisions, continuation, stale claims, evolving values | Similar dates do not imply causal or semantic relation |
| Optional embeddings / semantic reranker | Paraphrases and different wording | Model bias, opaque matches, semantic similarity without relevance |
| Human correction / free-form cue | Relations absent from current vocabulary | Limited coverage and annotator inconsistency |

Keep each channel's reason visible. Use channel union for candidate recall, then deduplicate candidate pairs without erasing which channels found them. Include some randomly sampled unlinked pairs as a control, otherwise the evaluation only tests the detector's own preferences.

## 5. Relation discovery must be open-world

For any pair of records, distinguish at least:
- `explicit_relation`: recorded and source-grounded;
- `candidate_relation`: surfaced, not yet reviewed;
- `reviewed_no_relation`: checked under a defined scope and judged irrelevant;
- `not_examined`: no review has happened;
- `unknown_due_to_missing_source`: cannot decide with current provenance.

Do not infer `reviewed_no_relation` from the absence of an edge. A rejected candidate means only that this proposed relation, between these records, under this scope, was not accepted; it does not prove that no indirect or alternative relation exists.

## 6. Preventing the similarity trap

A relation is not a single scalar. Separate:
- **retrieval relevance:** should the pair be inspected?
- **relation type:** what kind of link might exist?
- **evidence support:** what source supports the relation?
- **epistemic status:** how established is the claim at either endpoint?
- **context compatibility:** do the records refer to the same system, population, version, or time?
- **review status:** has a human or trusted process assessed the candidate?

High similarity can prioritize review but must not upgrade evidence status. A contradiction candidate should be surfaced even if similarity is low; opposite claims can use different words. Likewise, a shared source may explain similarity without providing independent corroboration.

## 7. Matrix formulation

Let records be rows and features be columns in a sparse matrix (X). A record-similarity matrix (S) may be computed from an explicitly chosen feature space. A separate adjacency matrix (A) represents *reviewed, typed relations*. A candidate matrix (C) represents proposed links and should retain channel provenance.

Do not conflate (S), (A), and (C):
- (S_{ij}) means similarity under a selected representation;
- (A_{ij}) means an explicit relation of a specified type is recorded;
- (C_{ij}) means a candidate link was proposed for review.

An unmarked pair may have high (S_{ij}) and no (A_{ij}); this is a discovery opportunity, not a missing fact by definition. A low (S_{ij}) pair may still be connected by contradiction, dependency, temporal evolution, or causal relation.

## 8. Bounded pilot

Do not run an expensive archive-wide process yet.

1. Select 30–60 source-grounded records across at least four kinds: concept, hypothesis, test/result, and decision; include multiple chats/branches when locators are available.
2. Freeze 12–20 queries or target relations before tuning. Include paraphrases, indirect dependencies, contradictions with different wording, temporal revisions, analogy-only pairs, duplicate-source traps, and negative controls.
3. Generate candidates with lexical-only, lexical+metadata, lexical+matrix, then graph-neighborhood and optional semantic channels.
4. Ask a reviewer to label relevance and relation type without seeing the detector's score where practical. Permit `uncertain` and `needs_source`.
5. Measure candidate Recall@k, Precision@k, source traceability, contradiction surfacing, duplicates caused by the same source, and review time. Report coverage and unresolved labels, not just average score.
6. Keep a held-out subset. Never tune and evaluate on the same pair labels.
7. Only promote an accepted relation into the evidence graph after its type, provenance, scope, and rationale are recorded.

### Stop conditions

Stop or revise the candidate generator if it:
- treats unreviewed pairs as negatives;
- converts similarity score into truth/confidence;
- counts repeated copies as independent evidence;
- drops context/time conflicts;
- cannot explain why a pair appeared;
- produces a candidate volume that exceeds review capacity without a prioritization policy.

## 9. Cross-session continuity invariant

The project should be able to connect a thought across chats even when exact wording changes. Use stable concept/decision IDs when known; otherwise retain unresolved source handles and candidate links rather than fabricating identity. A continuity link should state what is being carried forward (same hypothesis, revision, example, open question, or decision) and what changed. The new chat is not automatically independent corroboration of the old one.

This makes “stitched with white threads” an implementable archive requirement: preserve traceable bridges across sessions, while keeping uncertain bridges visibly provisional.

## 10. Hypotheses and falsifiable predictions

- **HYP-URD-A (candidate coverage):** unioning complementary channels will recover more reviewer-labelled relevant links in the top-k queue than lexical-only retrieval on the bounded pilot. Falsifier: no measurable gain or gains only from noisy, unreviewable candidates.
- **HYP-URD-B (provenance quality):** showing both endpoints' source/context and the discovery reason will reduce false acceptance of duplicate-source or cross-context candidates. Falsifier: no reduction in errors or review time.
- **HYP-URD-C (open-world labels):** separating `not_examined` from `reviewed_no_relation` will reduce false claims that the graph has no relevant link. Falsifier: no improvement in reviewer agreement or auditability.

These remain hypotheses. No candidate benchmark has run and no recall/precision result is claimed.

## 11. Immediate next action

Before coding:
1. inventory the actual available records/locators and check ID collisions;
2. choose a small sample without using similarity output to select all examples;
3. freeze query/target labels;
4. implement a deterministic candidate generator first (lexical + metadata + sparse matrix), with a CSV/JSONL review queue;
5. add semantic retrieval only if the baseline demonstrably misses paraphrase links.

No new dependency is required to define or document this protocol. The need for a package should be decided after the deterministic baseline is specified.
