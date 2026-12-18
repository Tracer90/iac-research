# Research graph schema pilot — 2026-12-18

**Status:** MANUAL DRY-RUN / source-grounded fixture. Not a runtime validation, not a bulk migration, and not a claim that retrieval quality improved.

## Purpose

Check whether the revised proposed schema can represent real repository artifacts without inventing timestamps, merging different evidence statuses, or treating analogies as support. The ten entries below are temporary pilot handles, not canonical IDs; do not propagate them into other files.

## Ten source-grounded records

| Pilot handle | Source artifact (branch + path) | Blob SHA | Record type / status | Context scope | Valid time | Conflict / caution |
|---|---|---|---|---|---|---|
| PILOT-01 | `research/repository-landscape-audit-dec-2026` — `research/PROJECT_MAP.md` | `beb35db8b9f32dfd7de61dc77027baace8500070` | ART / captured | Repository navigation and branch relationships as inspected in the map | Map's stated update date: 2026-12-17; not a validity interval | Navigation index is explicitly not a complete inventory |
| PILOT-02 | `research/repository-landscape-audit-dec-2026` — `research/ARTIFACT_REGISTRY.md` | `f3896a3b0418301e56e6f4f873f1da5db98b964f` | ART / captured | Registered artifacts and bounded inspection claims | Registry snapshot date 2026-12-17; entries can have distinct histories | Registry is not a full repository inventory |
| PILOT-03 | `research/repository-landscape-audit-dec-2026` — `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md` | `ee954f36460cad8e40da118047f0ca424b131d00` | ART / proposed | Proposed archive schema and retrieval design | Created 2026-12-18; applicability is design scope, not an empirical validity interval | Schema has not been populated at scale or runtime-validated |
| PILOT-04 | `research/repository-landscape-audit-dec-2026` — `research/MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md` | `7d65b1b820ea078905d229a4deccd770ffeb4bbf` | ART / proposed | Mycelium analogy for adaptive relational networks | Conceptual note dated 2026-12-18 | Analogy only; not biological/cognitive equivalence or benchmark evidence |
| PILOT-05 | `research/repository-landscape-audit-dec-2026` — `research/ADAPTIVE_RELATIONAL_MATRICES_NEW_DATA_2026-12-18.md` | `46366e99bd46a51627cc568be1fc1509ec580122` | ART / proposed | Matrix/graph adaptation and update-policy hypotheses | Literature update dated 2026-12-18 | No IAC benchmark run is reported |
| PILOT-06 | `research/repository-landscape-audit-dec-2026` — `research/MULTI_BRANCH_COGNITIVE_FILTER_2026-12-18.md` | `4477632b2b56cda8daab321f31aa8bb00c4530f0` | ART / proposed | Three independent research branches: dynamic graphs, provenance RAG, inner speech | Research note dated 2026-12-18 | Cognitive-science branch must not be used as proof of the architecture |
| PILOT-07 | `research/repository-landscape-audit-dec-2026` — `research/DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md` | `000c4cefa6de6cb2c90fa0e2815a61cb019482ff` | ART / captured | Literature synthesis on adaptive networks and mycelium analogy | Note dated 2026-12-18 | Literature synthesis is not a project benchmark result |
| PILOT-08 | `research/repository-landscape-audit-dec-2026` — `research/RECONCILIATION_NOTES_2026-12-17.md` | `4e5b957be09ec5ae2553c815fa29a9410665d29c` | ART / captured | Bounded comparison of parallel branches | Snapshot dated 2026-12-17 | Branch differences do not by themselves establish semantic incompatibility |
| PILOT-09 | `research/repository-landscape-audit-dec-2026` — `research/METRICS_PROVENANCE_RECOVERY.md` | `aefe50e1fe22987aec113a4877323cfe3a027375` | ART / working | Historical metrics provenance recovery | Historical results' valid period is unknown until generator/run provenance is recovered | Metrics comparison remains unverified; preserve competing snapshots |
| PILOT-10 | `research/mathematical-radar-dec-2026` — `research/FORMAL_VERIFICATION_FAILURE_MODES.md` | `663da31800128101a9c1b898748f615f274b74f1` | ART / proposed | Specification fidelity versus internal derivation validity | Note is a dated design artifact; claim validity depends on bounded test conditions | A mathematically valid derivation can still answer the wrong specification |

**Recorded time:** these entries were indexed in this pilot on 2026-12-18. That is the pilot's record-capture time, not proof that every source artifact or claim first existed on that date.

## Relation dry-run

| From | Type | To | Rationale | Evidence meaning |
|---|---|---|---|---|
| PILOT-03 | `formalizes` | PILOT-04 | Schema supplies a record model for the conceptual analogy | Formalization is not validation |
| PILOT-05 | `related_to` | PILOT-04 | Both discuss adaptive relations/topology | Topical relation only |
| PILOT-06 | `cites` | PILOT-07 | Multi-branch review includes the adaptive-network literature branch | Source relation; verify exact citation mapping before canonical graph import |
| PILOT-08 | `qualifies` | PILOT-01 | Reconciliation notes constrain how branch comparisons should be interpreted | Scope qualification, not contradiction |
| PILOT-09 | `contradicts` | PILOT-02 | Competing historical metric snapshots are recorded in the registry/recovery work | Unresolved discrepancy; this relation does not identify which snapshot is correct |
| PILOT-10 | `related_to` | PILOT-03 | Both address specification and traceability risks | Relation only; not a dependency claim |

## Acceptance review

- **Source traceability:** PASS for this fixture — every entry has branch, path, and fetched blob SHA.
- **No invented valid times:** PASS — dates are described as artifact/snapshot dates, not silently promoted to claim-validity intervals.
- **Context separation:** PASS for the pilot's purpose — branch is included in source identity; same path on another branch must be a separate source record until content identity is checked.
- **Analogy versus evidence:** PASS — mycelium relations are explicitly non-evidential unless a separate test supplies evidence.
- **Unresolved conflict preservation:** PASS — historical metric discrepancy remains unresolved rather than selecting a winner.
- **Canonical ID uniqueness:** NOT TESTED — pilot handles are temporary and no global collision scan was run.
- **Allowed-type validation by executable code:** NOT TESTED — this was a manual dry-run only.
- **Retrieval benefit / accuracy:** NOT TESTED — no queries, labels, or model comparisons were run.

## Findings and next action

The revised schema can describe the selected cases without forcing a single confidence score to represent source provenance, relevance, time, and epistemic status. This is only a manual representation check, not evidence that the schema is optimal.

Before any canonical backfill:
1. run a repository-wide ID collision search;
2. define the canonical machine-readable allowed-status and edge-type lists;
3. validate referential integrity and required provenance with a deterministic script;
4. create a small held-out query set only after source records and labels are frozen.

Do not install dependencies yet: this pilot does not demonstrate a missing capability that requires a new package.
