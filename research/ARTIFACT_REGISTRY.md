# IAC Artifact Registry — cleanup index

**Date:** 2026-12-18  
**Purpose:** Make existing work findable and prevent repeated manual reconstruction. This is a registry of inspected anchors, not a complete repository inventory.

## Rules

- One durable entry per meaningful artifact or claim, not per paraphrase.
- Source path + branch + blob SHA are required for inspected artifacts.
- A file's existence is not proof that its claim is true.
- Preserve historical records; supersede by linking, never by silently erasing.
- If two records disagree, retain both until the disagreement is resolved.
- Do not merge code branches as a substitute for documenting the relationship.

## Registry

| ID | Artifact / claim | Current source | Status | Depends on / relates to | Open issue / next action |
|---|---|---|---|---|---|
| MAP-001 | Deterministic project map | `research/PROJECT_MAP.md`, branch `feature/termux-local-infrastructure-dec-2026`, blob `9e15f1f48cda616dc1739c1db60944a74aea20ff` | IMPLEMENTED as navigation document | All entries below | Keep this as the entry point; update only when branch tips/artifacts materially change |
| MATH-001 | Mathematical Radar main research note | `research/MATHEMATICAL_RADAR.md`, branch `research/mathematical-radar-dec-2026`, blob `4c7e42a92919f736df4e7e4ca306e9b3051f4259` | IMPLEMENTED; mixed evidence statuses inside | MATH-002, REUSE-001 | Contains the 2026-12-17 transfer probe section absent from the multisensory copy; preserve it |
| MATH-002 | Additional dependency-completeness interpretation | `research/MATHEMATICAL_RADAR.md`, branch `experiment/multisensory-radar-benchmark-dec-2026`, blob `456226870ce630b9dac95b6dd8f61bdb3e526389` | OBSERVED as unique text in alternate copy | REUSE-001, ANOM-001 | One subsection is absent from MATH-001: dependency metadata completeness is a separate failure mode; incorporate with attribution when consolidating |
| REUSE-001 | Deterministic cache/reuse experiments | `benchmarks/safe_reuse.py` and `benchmarks/cache_policy_comparison.py` on both feature branches | IMPLEMENTED; prior results are scoped synthetic evidence | MATH-001, DEP-001 | The two sampled files have identical blob SHAs across the two branches; no duplicate implementation needs to be maintained between them |
| ANOM-001 | Multisensory anomaly radar proposal | `research/MULTISENSORY_ANOMALY_RADAR.md`, branch `experiment/multisensory-radar-benchmark-dec-2026`, blob `e8dde4398b4a687e6de5accd676394ae5ea9ae3d` | PROPOSED | Hidden dependency probes, attention/sampling, bounded verification | Keep proposal separate from benchmark output; do not describe it as a proven detector |
| MEM-001 | Memory A/B/C evaluation protocol | `benchmarks/memory_abcs_protocol.md`, branch `experiment/memory-retrieval-abcs`, blob `e29774822d0b1e0691ba5aa405d81706947b9a0c` | PROPOSED; protocol explicitly says no model benchmark run | MEM-002, DEP-001 | Preserve protocol and fixture, but do not claim C beats A/B before model runs on held-out cases |
| MEM-002 | Memory A/B/C synthetic case fixture | `benchmarks/memory_abcs_cases.json`, branch `experiment/memory-retrieval-abcs`, blob `745088a7f3f2d2101e77a49241b025d33aa3d4db` | IMPLEMENTED as fixture | MEM-001 | Capture exact SHA and ensure gold labels are frozen/independently reviewed before evaluation |
| DEP-001 | Evidence graph / dependency invalidation | `memory/evidence_graph.py`, main blob `e3c0994ff102ed46734a808b62decd3cc35d209e`; same SHA returned on the two inspected memory refs | IMPLEMENTED structural prototype | MEM-001, REUSE-001 | Final file content is identical in the three fetched refs. The compare endpoint's changed-file list describes changes across branch history relative to the merge base, not necessarily a final content difference. Current working conclusion: no final-file delta between these refs; retain history/CI status as separate evidence |
| STATE-001 | Historical research-state log | `RESEARCH_STATE.md`, main blob `dd26175aa7d613b51abde80f78f8d76e592da5b1` | OBSERVED; richest inspected chronology | STATE-002, STATE-003 | Main has sections 1–24, including A/B/C scorer and post-merge evidence; use as historical baseline, not as proof every entry is still current |
| STATE-002 | Memory A/B/C branch version of research state | `RESEARCH_STATE.md`, branch `experiment/memory-retrieval-abcs`, blob `1607aa0afc55033b85be25b10df261136a514d34` | OBSERVED; older/shorter snapshot with evaluation additions | STATE-001 | Ends at section 23 and lacks main's section 24 scorer history; extract only unique current additions, do not replace main wholesale |
| STATE-003 | Dependency-direction branch version of research state | `RESEARCH_STATE.md`, branch `fix/memory-dependency-direction`, blob `de32b19a6bc07e343e12173cd74554e30ff4b89d` | OBSERVED; older/shorter snapshot | STATE-001, DEP-001 | Contains branch-specific wording in section 22; compare semantics and CI chronology before retaining any delta |
| METRIC-001 | Conflicting metric snapshots and reproduction claims | IAC `metrics_master.json` and NOESIS `research/metrics_master.json` share blob `f8ecceca2e7dde7efc720c4cdf5db9497c914dae`; NOESIS `metrics/metrics_master.json` blob `4c5a0791d44a2c217ad29dc807bfb3763923cd7e` differs at 70 scalar leaf values | UNVERIFIED as comparative/reproducibility evidence | Generator source/path, seed 42, code revision, environment, raw logs, canonical output path | NOESIS README/website point to `metrics/`, while IP disclosure points to `research/`; generator not located at claimed root path during bounded search. See reconciliation note §6. Do not average or select a canonical snapshot until reproduced |
| METRIC-002 | Metrics provenance recovery/control plan | `research/METRICS_PROVENANCE_RECOVERY.md`, branch `research/repository-landscape-audit-dec-2026`, commit `797b22bad3bb37acac4376826c722750700d2738` | IMPLEMENTED as a recovery protocol; historical metrics still UNVERIFIED | METRIC-001, legacy NOESIS snapshots, current IAC evaluation tools | Recover actual generator and raw run evidence or freeze historical JSON files as unverified snapshots; do not invent provenance |
| METRIC-003 | Exact historical JSON snapshot diff | `research/METRICS_SNAPSHOT_DIFF_2026-12-17.md`, branch `research/repository-landscape-audit-dec-2026`, commit `fe9339fb03ce36e51288ecbe8b84bae18aea9e13` | IMPLEMENTED as immutable-blob comparison; no benchmark executed | METRIC-001, METRIC-002 | 70 differing scalar leaves between the original public snapshot and July research snapshot; use as a traceable discrepancy list, not as evidence that either side is correct |
| ARCH-001 | Recovered archived synthetic benchmark assets | `research/ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md`, branch `research/repository-landscape-audit-dec-2026`, commit `233d8f3082c0b9bf71d95c8ee2349562c7975dad` | Archive integrity VERIFIED (44/44 manifest files); stored experiment results not rerun in this pass | METRIC-002, ANOM-001, METRIC-003 | Keep Shroomy/IAC synthetic benchmark series separate from NOESIS legacy metrics; rerun only with authorization and capture a run manifest |
| NOESIS-001 | Broad NOESIS umbrella vs active IAC research | `Tracer90/synchronization-theory` research index and IAC `RESEARCH_STATE.md` | OBSERVED relationship; scope mapping incomplete | All research domains | Distinguish historical/theoretical umbrella claims from active IAC components and their evidence |
| REC-001 | Bounded cross-branch reconciliation note | `research/RECONCILIATION_NOTES_2026-12-17.md`, branch `research/repository-landscape-audit-dec-2026`, commit `5aef6813775024cd6859a16b274e3ecbb739d9dd` | IMPLEMENTED as documentation; no source branch merged | MATH-001, MATH-002, STATE-001, STATE-002, STATE-003, REUSE-001, DEP-001 | Use as integration guidance; source files remain unchanged and A/B/C model evaluation remains NOT RUN |

| RETURN-001 | Compact current-state return point | `research/CURRENT_RETURN_POINT_2026-12-17.md`, branch `research/repository-landscape-audit-dec-2026`, blob `365812b762e870ede750ef02bcd053f3ac1f3eb9` | IMPLEMENTED as navigation/handoff document; contains no new experimental result | MAP-001, REC-001, ARCH-001, METRIC-001 | Update only when a material status, source revision, or next action changes |
| ANOM-002 | Bidirectional static audit of archived multiseed benchmark | `research/MULTISEED_BENCHMARK_BIDIRECTIONAL_AUDIT_2026-12-17.md`, branch `research/repository-landscape-audit-dec-2026`, blob `065126e519aa71a1c05a414848c21e0dc6acc451` | Static-audit report recorded; underlying archive artifacts not re-opened during latest cleanup pass; archived-unrerun | ARCH-001, ANOM-001 | Report/CSV agree on 72 rows, design arithmetic and 12 displayed winners; investigate AR(1) normalization and same-sample FPR calibration in isolated rerun |

## Latest reconciliation

See [`research/RECONCILIATION_NOTES_2026-12-17.md`](RECONCILIATION_NOTES_2026-12-17.md) for the bounded comparison of the two Mathematical Radar versions and three `RESEARCH_STATE.md` snapshots. See [`research/METRICS_PROVENANCE_RECOVERY.md`](METRICS_PROVENANCE_RECOVERY.md) for the current historical-metrics recovery and control plan, and [`research/ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md`](ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md) for integrity-checked independent Shroomy/IAC benchmark assets. These notes record decisions without merging source branches or claiming reproduction.

## File-level reconciliation decisions

### Mathematical Radar

The two versions share the same overall headings except:
- Mathematical Radar branch includes **“Mathematical transfer probe — 2026-12-17”** and its 12/12 hand-authored-case result.
- Multisensory branch includes a unique **“Interpretation update”** explaining that dependency completeness—not just invalidation—is a bottleneck and that semantic reuse requires independent correctness checks.

**Decision:** treat the mathematical branch as the current base because it contains the later dated section; port the unique dependency-completeness interpretation from the multisensory copy after a targeted review. Do not copy the whole file over either branch.

### RESEARCH_STATE.md

Observed sizes/headings:
- `main`: 44,679 characters, 51 headings, sections 1–24.
- Memory A/B/C branch: 40,096 characters, 45 headings, ends at section 23.
- Dependency-direction branch: 38,129 characters, 41 headings, ends at section 22.

**Decision:** use `main` as the historical chronology baseline because it contains later merged scorer work and post-merge CI records. Treat the two branch versions as change proposals/snapshots. Extract genuinely unique protocol/branch notes into a new dated addendum or update the baseline only after comparing their exact section diffs. Never replace the richer main file with either shorter snapshot.

### Evidence graph mismatch

The compare endpoint lists `memory/evidence_graph.py` as changed in the dependency-direction branch's history, but the fetched final blob SHA is identical to main and the memory A/B/C branch. The likely explanation is that the path changed in intermediate commits but the final content returned to the same blob. Thus the current file content shows no final delta across these refs; the branch may still carry a distinct historical sequence and CI claims must be tracked separately. Do not describe the current graph implementation as different unless a new content SHA is observed.

## Compact dependency map

```text
source/event provenance
        ↓
claim + status + time/context
        ↓
typed dependency graph ──→ affected-claim review queue
        ↓                         ↑
bounded verification ← contradiction / stale source / anomaly
        ↓
decision + external outcome
        ↓
append-only evidence update
        ↓
retrieval / consolidation (preserve provenance and unresolved conflict)
```

This is a candidate architecture map synthesized from the artifacts, not proof that this end-to-end loop is integrated.

## Next cleanup sequence

1. Reconcile Mathematical Radar's one unique interpretation subsection with the newer transfer-probe version.
2. Resolve the graph SHA/compare discrepancy using commit-specific diffs.
3. Extract any unique memory protocol information without overwriting the longer `main` research state.
4. Add exact blob SHAs and status to remaining high-value anchors, then expand registry by topic—not by every file.
5. Only after the map is stable, prepare narrowly scoped integration PRs. No branch merges are performed by this document.


## MATH-002 — Matrix-first philosophy bridge

- **Artifact:** `research/MATRIX_FIRST_PHILOSOPHY_BRIDGE_2026-12-18.md`
- **Source:** `Tracer90/iac-research`, branch `research/mathematical-radar-dec-2026`, commit `87f7217a7aea5c22a84cad7bbd17dd9aac595297`
- **Status:** **PROPOSED** — research framework only; no new experiment or performance result.
- **Related anchor:** `research/MATHEMATICAL_RADAR.md`, updated at commit `cc70597e92c804269e94bea2c01155d78ab2d10d`.
- **Claim / scope:** prioritize matrices and related structures as the formal research workstream, while using broad philosophical abstractions to generate formal questions and falsifiable hypotheses.
- **Important limit:** does not establish a universal law of cognition or prove that philosophical concepts map uniquely to matrices. Explicitly separates element-state changes, relation changes, operator/configuration changes, and context/observation changes.
- **Depends on:** existing Mathematical Radar and project evidence discipline.
- **Conflicts with:** none identified in this bounded pass.
- **Evidence:** files were committed and re-fetched from GitHub; no tests, benchmarks, or external mathematical claims were newly verified in this update.
- **Next decision:** build the minimal vector/matrix/graph comparison and record what each representation preserves or loses before making cognitive/IAC transfer claims.


## GRAPH-001 — Shroomy/IAC research graph and stable ID schema

- **Artifact:** `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`
- **Source:** `Tracer90/iac-research`, branch `research/repository-landscape-audit-dec-2026`, commit `2f7b8d575082fdc07db4d940f92c94013f772173`
- **Status:** **PROPOSED** — archival schema; no large-scale graph population or retrieval evaluation.
- **Purpose:** connect thoughts and research objects across chats, documents, code, experiments, and decisions using permanent IDs and typed edges with provenance.
- **Scope:** initial namespaces for thoughts, concepts, hypotheses, questions, experiments, results, artifacts, decisions, sources, and issues; minimal record schema; edge vocabulary; promotion and revision workflow; acceptance checks.
- **Related:** `MAP-001`, `MATH-001`, `MATH-002`, `DEP-001`, `STATE-001`.
- **Evidence:** file was committed to GitHub. This verifies artifact existence only, not the effectiveness of the proposed graph.
- **Next decision:** pilot the schema on a small, representative sample of existing research notes and chat-derived ideas; check duplicate IDs, provenance completeness, contradiction handling, and retrieval usefulness before scaling.


## SEARCH-001 — Hybrid dynamic retrieval for the research graph

- **Artifact:** `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`, section “Hybrid dynamic retrieval — lexical, graph, matrix, and optional AI signals”.
- **Source:** `Tracer90/iac-research`, branch `research/repository-landscape-audit-dec-2026`; section added in commit `480a0b94fa6310c9863d2563d1ae434506f70c09`.
- **Status:** **PROPOSED** — no retrieval benchmark has been run.
- **Claim / scope:** combine exact/lexical retrieval, metadata filters, sparse matrix scoring, typed graph traversal and optional semantic/AI retrieval; show provenance and explain why each result matched.
- **Key caution:** similarity and ranking are relevance signals, not truth. Term-document, record-similarity, adjacency, and transition matrices have different meanings.
- **Related:** `GRAPH-001`, `MATH-001`, `MATH-002`, `DEP-001`.
- **Next decision:** run a small labeled retrieval pilot against a lexical-only baseline and measure retrieval quality, provenance correctness, contradiction surfacing, latency, and maintenance cost.


| CORE-001 | AI as optional adapter, not core dependency | research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md, section “Architecture invariant — AI is an optional layer, not the core” | PROPOSED — architectural invariant; end-to-end compliance not audited | GRAPH-001, SEARCH-001, MATH-001, DEP-001 | Define and test one deterministic core workflow with AI disabled; do not claim compliance before the test |


| CORE-002 | System may orchestrate and adapt task-specific AI/algorithms | research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md, section “System-level invariant — AI can be generated, adapted, and replaced by the system” | PROPOSED — conceptual architecture; no autonomous self-modification demonstrated | CORE-001, GRAPH-001, SEARCH-001, MATH-001, DEP-001 | Specify one bounded component-change loop with baseline, constraints, evaluation, provenance, and rollback before implementation |


| MYC-001 | Mycelium growth and dynamic relational networks | `research/MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, commit `f11739c4889fd3e9ea14c489f66a14590fb3dfdd` | PROPOSED / UNTESTED conceptual model | CORE-001, CORE-002, GRAPH-001, SEARCH-001, MATH-001 | Distinguish weight adaptation from topology growth; test candidate-node formation on a small labeled, held-out retrieval set before claiming benefit |

## New conceptual anchor — MYC-001

The mycelium analogy adds a structural-growth dimension to the dynamic-network idea: adaptation may change both relation weights and the node/edge topology. The note records a falsifiable retrieval hypothesis and a minimal test. It is not evidence that the mechanism is implemented or effective.

| MYC-002 | Deep literature synthesis: mycelium and adaptive networks | `research/DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, commit `e87b355ccbbf46cbecb885565b61d6725e3b0659` | IMPLEMENTED as literature review; synthesis and project hypotheses remain untested | MYC-001, GRAPH-001, SEARCH-001, CORE-002, MATH-001 | Evidence supports separate mechanisms for weight adaptation, topology growth, persistent traces, and task-specific trade-offs; next: small held-out retrieval comparison, no benchmark run yet |

| ADAPT-001 | Adaptive relational matrices: new literature update | `research/ADAPTIVE_RELATIONAL_MATRICES_NEW_DATA_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, commit `980aa371544a8ea3a06cd03f702792d9a1b7ddb6`, blob `46366e99bd46a51627cc568be1fc1509ec580122` | IMPLEMENTED as literature-backed design proposal; project hypotheses untested | MYC-001, MYC-002, GRAPH-001, SEARCH-001, MATH-001 | Distinguishes state/weight adaptation, topology adaptation, context gating and update-policy adaptation; next: four-way ablation on a 30–60-item held-out retrieval pilot. No benchmark run. |

## New conceptual anchor — ADAPT-001

Recent dynamic-graph literature supports treating evolving node memory, topology/feature co-evolution, temporal decay, and higher-order structures as distinct design options. The new note proposes three hypotheses and a small discriminating pilot. These sources motivate the experiment; they do not prove the IAC architecture or cognitive analogy.


| MULTI-001 | Multi-branch Cognitive Filter synthesis: dynamic networks, evidence conflicts, inner speech | research/MULTI_BRANCH_COGNITIVE_FILTER_2026-12-18.md, branch research/repository-landscape-audit-dec-2026, commit 3078f60424522371e530d20e48c73a8deaf869a9 | IMPLEMENTED as cross-domain literature synthesis; hypotheses untested | ADAPT-001, MYC-001, MYC-002, GRAPH-001, SEARCH-001, MATH-001 | Shared design principle: keep relation, evidence support, context, time, and update policy separate. Next: schema audit and frozen 12–20-question pilot; no software installation justified yet. |

## New conceptual anchor — MULTI-001

Three branches were reviewed independently: (A) dynamic matrices/networks, (B) provenance-aware retrieval and conflict attribution, and (C) inner speech/cognitive theory. The common technical convergence is temporal/context-aware typed relations with explicit provenance and an unresolved-conflict state. The cognition branch remains a separate hypothesis track and is not treated as evidence for the technical architecture.


| RELDISC-001 | Open-world discovery protocol for unmarked/implicit relations | `research/UNMARKED_RELATION_DISCOVERY_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, commit `698766d3db59c36088d389cad2fc96e7736d646c` | PROPOSED protocol; no archive-wide scan or retrieval benchmark run | SCHEMA-003, GRAPH-PILOT-001, MAP-001 | Keep candidate graph separate from evidence graph; next inventory source records and run a held-out pilot with human-reviewed relation labels |
| GRAPH-PILOT-001 | Ten-record source-grounded manual schema dry-run | `research/GRAPH_SCHEMA_PILOT_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, commit `694f079aa3a696f392680cb8369e0798d6af98c8` | DOCUMENTATION / MANUAL DRY-RUN; no runtime validator, migration, or retrieval benchmark run | SCHEMA-003, MAP-001, METRIC-001 | Source traceability and time/context distinctions were manually checked; next run collision scan and deterministic schema validator before canonical backfill |
| SCHEMA-003 | Schema consistency pass: status/edge vocabulary and temporal provenance fields | `research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, blob `4b6e346ec1fc7f345ecf2e009768c56b1bc6b9b3` | DOCUMENTATION CORRECTION; no records migrated and no runtime validator executed | SCHEMA-002, MAP-001 | Next: validate schema against 10–20 source-grounded records before bulk indexing; do not infer missing timestamps or epistemic status |
| SCHEMA-RUNTIME-001 | Proposed schema ↔ runtime graph compatibility audit | `research/SCHEMA_RUNTIME_COMPATIBILITY_AUDIT_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, blob `304a8d589a91470c972779663d717ccdd022b0bb` | OBSERVED structural comparison; no code changes or runtime tests | SCHEMA-003, GRAPH-PILOT-001, DEP-001 | Explicit status/type mapping and candidate-edge model remain design gaps; validate only after a concrete runtime requirement is selected |
| AUDIT-001 | Self-application reconciliation: current pointers and documentation defects | `research/SELF_APPLICATION_RECONCILIATION_AUDIT_2026-12-18.md`, branch `research/repository-landscape-audit-dec-2026`, blob `8dbbb5505e37628e46282c7a6f7a296e99df2ff0` | OBSERVED bounded audit; 31 registry rows scanned with no duplicate IDs; findings scoped to fetched files | MAP-001, SCHEMA-003, GRAPH-PILOT-001, SCHEMA-RUNTIME-001 | Map formatting fixed and current pointers refreshed; next regenerate recursive tree and perform registry coverage/ID validator checks |
| PHONE-001 | Phone-first Termux infrastructure scaffold | `mobile/README_TERMUX.md`, `iac_core/`, `scripts/bootstrap_termux.sh`, `tests/test_core.py`, `examples/`, `.github/workflows/python-tests.yml`; branch `feature/termux-local-infrastructure-dec-2026` | IMPLEMENTATION ADDED; tests and phone execution pending | SCHEMA-003, SCHEMA-RUNTIME-001, AUDIT-001 | Run unit tests/CI, then validate schema on source-grounded records; no real archive imported and no performance claims |
| SCHEMA-002 | Temporal provenance and unresolved-conflict schema addendum | research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md, branch research/repository-landscape-audit-dec-2026, commit 669729dd5cf79c0b76a67201412332bef7ab2d71, blob a99a5148a61c872eb85601eec69e00f3513cf57e | IMPLEMENTED as documentation proposal; no migration or runtime test | GRAPH-001, SEARCH-001, MULTI-001, ADAPT-001 | Adds valid_time, recorded_time, context_scope, support_status, conflict_status, revision_reason and revision links as candidate fields; audit found these not explicitly specified in the inspected schema version. Validate on 10–20 records before migration. |


## Relation-discovery audit addendum — 2026-12-18

- `RELDISC-001`: `research/UNMARKED_RELATION_DISCOVERY_2026-12-18.md`, blob `309a44156286db56783498e538cc34abd7f04258` — proposed protocol; no recall/precision benchmark.
- `RELCAND-001`: `research/RELATION_CANDIDATE_QUEUE_2026-12-18.md`, current revision is branch-scoped and provisional; candidate links are not accepted evidence.
- `RELINV-001`: `research/REPOSITORY_INVENTORY_RELATION_AUDIT_2026-12-18.md`, added from recursive tree at commit `814dfaff10542258b1e50315b823e5f8485a995f`; observed snapshot contains 61 files, including 21 under `research/`. This is not a full cross-branch or chat archive inventory.
- Candidate gap for review: proposed schema vs `memory/evidence_graph.py` candidate-edge/open-world states. See REL-CAND-011 in the inventory audit. Status: **unreviewed structural difference**, not a feature-completeness claim.
- Cross-branch rule: `research/FORMAL_VERIFICATION_FAILURE_MODES.md` belongs to `research/mathematical-radar-dec-2026`; do not represent it as present in this branch.


## Schema/runtime compatibility audit — 2026-12-18

- `SCHEMA-RUNTIME-001`: `research/SCHEMA_RUNTIME_COMPATIBILITY_AUDIT_2026-12-18.md` — source-grounded proposed-schema/runtime comparison. Status: audit note; no code migration or runtime tests performed.
- `RELINV-001`: `research/REPOSITORY_INVENTORY_RELATION_AUDIT_2026-12-18.md` — bounded snapshot at tree commit `814dfaff10542258b1e50315b823e5f8485a995f`: 61 blobs, 27 Markdown files, 21 under `research/`. Not a complete cross-branch/chat inventory.
- `RELCAND-001`: `research/RELATION_CANDIDATE_QUEUE_2026-12-18.md` — provisional queue; candidate links remain unreviewed unless explicitly promoted with source spans and rationale.
