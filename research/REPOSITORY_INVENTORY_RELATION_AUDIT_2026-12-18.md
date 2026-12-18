# Repository Inventory and Relation-Coverage Audit — 2026-12-18

**Branch:** `research/repository-landscape-audit-dec-2026`  
**Tree commit inspected:** `814dfaff10542258b1e50315b823e5f8485a995f`  
**Status:** observed repository snapshot; relation labels remain provisional.

## Snapshot counts

- Recursive tree entries: 73
- Files (blobs): 61
- Markdown files across repository: 27
- Files under `research/`: 21
- This is a bounded repository snapshot, not the full cross-branch archive or the user's complete chat/OneDrive archive.

## Research directory inventory

| Path | Blob SHA | Bytes |
|---|---|---:|
| `research/ADAPTIVE_RELATIONAL_MATRICES_NEW_DATA_2026-12-18.md` | `46366e99bd46a51627cc568be1fc1509ec580122` | 7557 |
| `research/ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md` | `fe23745ed1f10afa0ecfd9cd7997b3ab850be3ab` | 6007 |
| `research/ARCHIVE_RECONCILIATION_2026-12-17.md` | `9e8453467d4fa8cbd501d419a8e05bbeec7fa148` | 5809 |
| `research/ARTIFACT_REGISTRY.md` | `3600ece36267b0d200fe06fb62573fa8995148cc` | 22883 |
| `research/BIDIRECTIONAL_VERIFICATION_INVARIANT_2026-12-17.md` | `4fa05373a376d5d533fcd2954d225443f5fd29e7` | 4856 |
| `research/CURRENT_RETURN_POINT_2026-12-17.md` | `f37ca93c62b89d1f216a5e727a3eb6b63e16bb87` | 4630 |
| `research/DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md` | `000c4cefa6de6cb2c90fa0e2815a61cb019482ff` | 17716 |
| `research/GRAPH_SCHEMA_PILOT_2026-12-18.md` | `165c103515891c13cbf64bf8e7095bbdae77f85c` | 7201 |
| `research/METRICS_PROVENANCE_RECOVERY.md` | `aefe50e1fe22987aec113a4877323cfe3a027375` | 12830 |
| `research/METRICS_SNAPSHOT_DIFF_2026-12-17.md` | `5ebf1c636d9ffbb382c5e7e15a1ec9c18335c14d` | 5160 |
| `research/MULTISEED_BENCHMARK_BIDIRECTIONAL_AUDIT_2026-12-17.md` | `065126e519aa71a1c05a414848c21e0dc6acc451` | 7395 |
| `research/MULTI_BRANCH_COGNITIVE_FILTER_2026-12-18.md` | `4477632b2b56cda8daab321f31aa8bb00c4530f0` | 10119 |
| `research/MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md` | `7d65b1b820ea078905d229a4deccd770ffeb4bbf` | 6533 |
| `research/PROJECT_MAP.md` | `7ac11dbee8055be71af5c92454f56ceefa84ba13` | 17761 |
| `research/RECONCILIATION_NOTES_2026-12-17.md` | `4e5b957be09ec5ae2553c815fa29a9410665d29c` | 8294 |
| `research/RELATION_CANDIDATE_QUEUE_2026-12-18.md` | `08eae3306b6f7ed54c3a7fb502192a488f98dd14` | 6870 |
| `research/REPOSITORY_LANDSCAPE_AUDIT_2026-12-17.md` | `6231c63ec27050af616fb39f999af588b7b52b9d` | 21264 |
| `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | `4b6e346ec1fc7f345ecf2e009768c56b1bc6b9b3` | 24028 |
| `research/UNMARKED_RELATION_DISCOVERY_2026-12-18.md` | `309a44156286db56783498e538cc34abd7f04258` | 10648 |
| `research/cross_conversation_cognitive_filter_audit_2026-12-10.md` | `5d0dded1465ddb99adb145d1a8fda2e5e3824f00` | 12110 |
| `research/error_driven_filter_correction.md` | `ab185e29e80f685848f13f2b01a81376dabc7f07` | 5312 |

## Additional implementation / evaluation anchors

| Path | Blob SHA | Bytes | Candidate connection to research |
|---|---|---:|---|
| `RESEARCH_STATE.md` | `dd26175aa7d613b51abde80f78f8d76e592da5b1` | 44881 | historical chronology; compare timestamp and current branch state |
| `benchmarks/__init__.py` | `8308378b1d437f5786d94dcee9c86e30c6bfb63b` | 62 | implementation/evaluation evidence; file presence does not prove a successful run |
| `benchmarks/memory_abcs_cases.json` | `00b104593ab3cfebd4ca3e13303e598c18ceb8ae` | 11040 | implementation/evaluation evidence; file presence does not prove a successful run |
| `benchmarks/memory_abcs_protocol.md` | `232584b8efb054754c28980819fa1135d918ea19` | 5697 | implementation/evaluation evidence; file presence does not prove a successful run |
| `benchmarks/score_memory_abcs.py` | `494fb9163db5ee41b4da5a61da619ee962765925` | 6106 | implementation/evaluation evidence; file presence does not prove a successful run |
| `memory/evidence_graph.py` | `e3c0994ff102ed46734a808b62decd3cc35d209e` | 6765 | provenance graph or append-only persistence |
| `memory/store.py` | `b1d4ee88819e360fa9a9a25133679cc42bce0b8b` | 4576 | provenance graph or append-only persistence |
| `metrics_master.json` | `f8ecceca2e7dde7efc720c4cdf5db9497c914dae` | 2983 | metrics require provenance and reproducibility audit |
| `tests/benchmark_cognitive_filter.py` | `73c314e19edc034daf54206058cf519d2e69f1dc` | 3883 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/fixtures/poincare_memory_graph.json` | `4d20977cb545c9b7c3042a25dcd562018ea1318c` | 1693 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/test_cognitive_filter_regression.py` | `ed30d3c1011924a39d1645ec3d75cf3c32becd7f` | 3215 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/test_memory_abcs_scorer.py` | `e840f50ff7d137b62065e87964930d82f2f7825c` | 3275 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/test_memory_benchmark_fixture.py` | `bdb6cbf0a66d0857442958962ab01629053cf0f7` | 2524 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/test_memory_evidence_graph.py` | `62cb30fec0d7e31b3caad30baea6af48abc855af` | 5242 | implementation/evaluation evidence; file presence does not prove a successful run |
| `tests/test_memory_store.py` | `7f03d46160adb30d97383ca00c77cdc2fa63f50f` | 4415 | implementation/evaluation evidence; file presence does not prove a successful run |

## Findings from the bounded tree and selected source reads

1. **The archive is more than the recent research notes.** There are code, tests, benchmark fixtures, a long historical `RESEARCH_STATE.md`, the static `axis_of_transition/` site, and other theory documents. Similarity discovery limited to filenames in `research/` would miss these cross-layer links.
2. **Registry scope is explicitly partial.** `research/ARTIFACT_REGISTRY.md` describes itself as a registry of inspected anchors, not a complete repository inventory. That statement must remain visible; this inventory does not retroactively make the registry exhaustive.
3. **Map and registry are branch-aware but not a single unified corpus.** The project map points to work on other branches, including `research/mathematical-radar-dec-2026`. Same topic/path across branches must be keyed by branch + blob SHA, not path alone.
4. **Cross-branch relation candidate:** `research/FORMAL_VERIFICATION_FAILURE_MODES.md` is listed in the map as a Mathematical Radar branch artifact; it is not in this branch's 21-file `research/` inventory. It must not be treated as a local file here.
5. **The evidence graph implementation is narrower than the proposed research schema.** The inspected `memory/evidence_graph.py` has record types/statuses and typed relations, but no explicit candidate-edge queue or `not_examined` / `reviewed_no_relation` state. This is a concrete implementation-to-spec candidate gap, not proof the whole project lacks the capability elsewhere.
6. **The graph's existing edge vocabulary is smaller than the proposed schema.** Implementation relations include `supports`, `contradicts`, `derived_from`, `checks`, `supersedes`, and `mentions`; the research schema proposes a broader typed vocabulary. This suggests an explicit mapping/compatibility audit before schema expansion.
7. **The memory persistence layer is not the relation-discovery layer.** `memory/store.py` uses append-only JSONL and a hash chain, while `memory/evidence_graph.py` stores typed records/edges. Integrity of stored events and completeness/correctness of relations are different properties.
8. **Historical state has a stale header.** `RESEARCH_STATE.md` says last updated 2026-12-08 while many research artifacts are dated 2026-12-17/18. This is a candidate for a current handoff/addendum, not a reason to rewrite historical entries.
9. **No candidate retrieval metrics were measured.** The tree audit did not execute a graph-wide detector, label all pairs, run tests, or measure precision/recall. The rows below are discovery seeds only.

## Candidate relations newly surfaced by tree + source inspection

| ID | Source A | Source B | Relation candidate | Why it matters | Status |
|---|---|---|---|---|---|
| REL-CAND-011 | `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | `memory/evidence_graph.py` | proposed-schema-to-implementation-gap | Proposed status vocabulary and edge types differ from implementation vocabulary; candidate queue/open-world states are not explicit in the inspected code. | unreviewed; source-grounded structural difference |
| REL-CAND-012 | `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | `memory/store.py` | provenance-model-to-persistence | Schema asks for source/version/time/context fields; store persists record dataclasses through a hash-chained log. Need map each field to persistence and identify absent fields. | unreviewed |
| REL-CAND-013 | `research/UNMARKED_RELATION_DISCOVERY_2026-12-18.md` | `research/ARTIFACT_REGISTRY.md` + recursive tree | discovery-protocol-to-inventory | Protocol's open-world logic needs a real inventory; tree shows code/tests/site artifacts beyond the research-note cluster. | unreviewed; inventory counts observed |
| REL-CAND-014 | `research/PROJECT_MAP.md` | `research/FORMAL_VERIFICATION_FAILURE_MODES.md` on `research/mathematical-radar-dec-2026` | cross-branch-navigation | The map links the artifact as an external-branch anchor; it is absent from the current branch tree. | candidate; branch scope is explicit |
| REL-CAND-015 | `RESEARCH_STATE.md` | 2026-12-17/18 research notes and registry | chronology-staleness | Header date is older than current research artifacts; chronology may be incomplete unless the historical log is intentionally frozen. | candidate; do not alter historical content without review |
| REL-CAND-016 | `memory/evidence_graph.py` | `memory/store.py` | graph-vs-log-integrity | In-memory relation validity and append-only log integrity are separate guarantees; hash-chain validity cannot establish semantic truth or link completeness. | candidate; implementation docstrings support distinction |
| REL-CAND-017 | `research/GRAPH_SCHEMA_PILOT_2026-12-18.md` | `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | schema-pilot-feedback | Pilot exercises source traceability and relation dry-run; compare its fixture assumptions with current schema and candidate states. | unreviewed |
| REL-CAND-018 | `research/ARCHIVE_RECONCILIATION_2026-12-17.md` | `research/RECONCILIATION_NOTES_2026-12-17.md` | reconciliation-lineage | Multiple reconciliation artifacts may cover overlapping but non-identical scopes; check whether conclusions are duplicated or contradictory. | unreviewed |
| REL-CAND-019 | `research/METRICS_PROVENANCE_RECOVERY.md` | `metrics_master.json` + `research/METRICS_SNAPSHOT_DIFF_2026-12-17.md` | claim-to-raw-metric-provenance | Metrics need source path, generator, seed, environment, and run logs; file presence alone is not reproducibility evidence. | unreviewed; registry already flags unresolved provenance |
| REL-CAND-020 | `axis_of_transition/sections/06_природа_связей.html` | research graph schema + matrix note | legacy-theory-to-current-formalization | Older theory content may contain relation categories or principles not represented in recent schema; compare before treating the new schema as complete. | not examined; high-priority candidate |

## What this inventory does not establish

- It does not cover every branch, commit, prior chat, OneDrive export, or external source.
- It does not establish that the candidate links are true, useful, or complete.
- It does not certify tests or benchmarks as passing.
- It does not imply any branch was merged into `main`.

## Next bounded step

Inspect source spans for REL-CAND-011, 012, 016 and 019 first. These have the clearest observable artifacts and can test whether the graph schema can be mapped to actual implementation and provenance without broad new tooling. Then compare a small sample of older `axis_of_transition/sections/` theory files to current concepts, keeping analogy/semantic overlap separate from evidence support.
