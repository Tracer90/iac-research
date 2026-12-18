# IAC Project Map — deterministic entry point

**Updated:** 2026-12-18  
**Purpose:** Stop reconstructing the project manually from disconnected chats and branches. This is a navigation/decision index, not a claim that the listed work is merged or validated.


## Cleanup index

The unmarked-relation discovery protocol is in [`research/UNMARKED_RELATION_DISCOVERY_2026-12-18.md`](UNMARKED_RELATION_DISCOVERY_2026-12-18.md): it separates the reviewed evidence graph from a provisional candidate queue and explicitly treats missing edges as unexamined rather than negative. This is a proposed protocol; no archive-wide scan or retrieval benchmark has run.

The artifact-level reconciliation decisions are tracked in [`research/ARTIFACT_REGISTRY.md`](ARTIFACT_REGISTRY.md). The latest bounded content comparison is in [`research/RECONCILIATION_NOTES_2026-12-17.md`](RECONCILIATION_NOTES_2026-12-17.md). The metrics recovery/control plan is in [`research/METRICS_PROVENANCE_RECOVERY.md`](METRICS_PROVENANCE_RECOVERY.md), the exact 70-scalar-leaf historical JSON diff is in [`research/METRICS_SNAPSHOT_DIFF_2026-12-17.md`](METRICS_SNAPSHOT_DIFF_2026-12-17.md), and recovered Shroomy/IAC benchmark archives are inventoried in [`research/ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md`](ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md). Start there before re-reading whole branches. These notes record exact file identities, evidence statuses, unresolved provenance, and safe next actions.

The matrix-first research framework is tracked on `research/mathematical-radar-dec-2026` in [`research/MATRIX_FIRST_PHILOSOPHY_BRIDGE_2026-12-18.md`](https://github.com/Tracer90/iac-research/blob/research/mathematical-radar-dec-2026/research/MATRIX_FIRST_PHILOSOPHY_BRIDGE_2026-12-18.md); the existing [`research/MATHEMATICAL_RADAR.md`](https://github.com/Tracer90/iac-research/blob/research/mathematical-radar-dec-2026/research/MATHEMATICAL_RADAR.md) was extended with the same research direction. This is a linked research branch, not merged into `main` or the audit branch.

The compact session handoff is [`research/CURRENT_RETURN_POINT_2026-12-17.md`](CURRENT_RETURN_POINT_2026-12-17.md). The latest static source/CSV/report audit is [`research/MULTISEED_BENCHMARK_BIDIRECTIONAL_AUDIT_2026-12-17.md`](MULTISEED_BENCHMARK_BIDIRECTIONAL_AUDIT_2026-12-17.md); its status is archived-unrerun, not reproduced.

**Current consolidation decisions:**
- Use the Mathematical Radar branch's note as the content base because it includes the later 2026-12-17 transfer-probe section; preserve the unique dependency-completeness interpretation from the multisensory copy.
- Use `main` `RESEARCH_STATE.md` as the historical chronology baseline (sections 1–24); do not replace it with the shorter branch snapshots.
- The final fetched blob SHA for `memory/evidence_graph.py` matches across main and both memory refs checked; the compare endpoint reflects a path changed during branch history, not a final content delta. Track historical CI/commit evidence separately.

## One rule

**Do not merge branches to make the picture look unified. First register the artifact, its source branch, evidence status, dependencies, and overlap. Then integrate one bounded change at a time.**

## Current working interpretation

IAC is being investigated as a **context-preserving correction architecture**: it retains claims with provenance, tracks dependencies and disagreement, chooses bounded checks, and revises affected conclusions without erasing history.

Status: **working synthesis / hypothesis**, not a proven end-to-end implementation.

## Where the work currently lives

| Workstream | Source branch | Anchor artifacts observed | What the artifact currently supports | Next decision |
|---|---|---|---|---|
| Mathematical transfer and safe reuse | `research/mathematical-radar-dec-2026` | `research/MATHEMATICAL_RADAR.md`; `benchmarks/safe_reuse.py`; `benchmarks/reuse_sweep.py`; `research/FORMAL_VERIFICATION_FAILURE_MODES.md` | Research specification and synthetic/software checks; not general reasoning-performance evidence | Compare shared implementation files with multisensory branch before selecting a canonical copy |
| Multisensory anomaly detection | `experiment/multisensory-radar-benchmark-dec-2026` | `research/MULTISENSORY_ANOMALY_RADAR.md`; `experiments/multisensory_radar_benchmark.py`; `research/HIDDEN_DEPENDENCY_PROBES.md` | Proposal plus deterministic benchmark code; no real-world detector effectiveness established by the proposal alone | Preserve channel-level evidence and bounded stop rules; review benchmark evidence separately from proposal |
| Memory retrieval A/B/C | `experiment/memory-retrieval-abcs` | `benchmarks/memory_abcs_protocol.md`; `benchmarks/memory_abcs_cases.json`; `tests/test_memory_benchmark_fixture.py` | Protocol/fixtures; protocol explicitly says no model benchmark has been run | Keep as evaluation design until actual model runs, raw traces, and held-out scores exist |
| Evidence dependency graph | `fix/memory-dependency-direction` | `memory/evidence_graph.py`; `tests/test_memory_evidence_graph.py` | Graph traversal code and structural tests; not semantic truth verification | Review against memory branch and confirm direction/edge semantics before integration |
| Cross-stream synthesis / repository audit | `research/repository-landscape-audit-dec-2026` | `research/REPOSITORY_LANDSCAPE_AUDIT_2026-12-17.md`; this file | Navigation and integration-risk record | Keep as isolated audit branch; do not merge main automatically |

These are anchor files inspected during this audit, not a complete file inventory.

## Verified branch relationships (GitHub compare results, 2026-12-17)

| Comparison | Result | Integration implication |
|---|---|---|
| `main` → Mathematical Radar | 75 ahead, 0 behind | Large branch is based on current main but is not merged |
| `main` → Multisensory Radar | 74 ahead, 0 behind | Large branch is also based on main; contains overlapping shared files |
| Mathematical Radar ↔ Multisensory Radar | diverged; 19 commits unique to multisensory comparison direction, 20 behind | They are parallel histories, not safe to treat as interchangeable |
| `main` ↔ Memory A/B/C | diverged; 11 ahead, 9 behind | Do not merge as a simple fast-forward |
| `main` ↔ dependency-direction fix | diverged; 5 ahead, 10 behind | Inspect shared `RESEARCH_STATE.md` and graph changes before integrating |
| Memory A/B/C ↔ dependency-direction fix | diverged; 5 ahead, 12 behind | These memory changes must be reconciled, not independently merged without review |

The compare endpoint reports commit/file differences, not semantic compatibility. See [GitHub compare documentation](https://docs.github.com/en/rest/commits/commits).

## Known overlap that requires deliberate resolution

Mathematical Radar and Multisensory Radar both contain changes to:
- `.github/workflows/memory-architecture.yml`
- `benchmarks/cache_policy_comparison.py`
- `benchmarks/dependency_omission_depth.py`
- `benchmarks/provenance_completeness_gate.py`
- `benchmarks/randomized_edge_faults.py`
- `benchmarks/reuse_sweep.py`
- `benchmarks/safe_reuse.py`
- `research/MATHEMATICAL_RADAR.md`
- `tests/test_cache_policy_comparison.py`
- `tests/test_dependency_omission_depth.py`
- `tests/test_provenance_completeness_gate.py`
- `tests/test_randomized_edge_faults.py`
- `tests/test_reuse_sweep.py`
- `tests/test_safe_reuse.py`

This overlap is a merge-review queue, not proof that the files differ semantically or that one branch is newer/better.

Memory A/B/C and dependency-direction fix both modify `RESEARCH_STATE.md`; the latter also modifies `memory/evidence_graph.py` and `tests/test_memory_evidence_graph.py`. Preserve the most complete recovery information while reviewing these changes. Do not overwrite one version merely because its branch name sounds more authoritative.

## Deterministic status vocabulary

Use exactly one primary status per claim/artifact:
- **OBSERVED** — directly present in a source artifact or user-provided record.
- **IMPLEMENTED** — code/artifact exists at a named revision; this does not mean effective.
- **STRUCTURALLY_CHECKED** — a test or validator ran and passed for a stated contract.
- **SYNTHETIC_RESULT** — result measured on generated/hand-authored cases; scope limited to those cases.
- **INDEPENDENTLY_REPRODUCED** — another run/person/environment reproduced the stated result from recorded inputs.
- **SUPPORTED** — evidence supports the bounded claim but does not prove a stronger claim.
- **HYPOTHESIS** — plausible interpretation awaiting a discriminating test.
- **PROPOSED** — design/protocol only.
- **UNVERIFIED** — source, execution, or interpretation is insufficiently established.
- **SUPERSEDED** — replaced by a named newer record; preserve the old record and link to replacement.

Never infer a stronger status from a branch name, test file's existence, green CI badge, or a fluent summary.

## Minimal artifact record

For each important result, record only these fields:

```text
ID:
Claim / artifact:
Source: repository + branch + path + commit SHA
Status:
Depends on: [IDs]
Conflicts with: [IDs or none known]
Evidence: exact run/source/output, or "none"
Scope / blind spots:
Next decision: one concrete action
Supersedes: [ID or none]
```

Use stable IDs such as `MEM-001`, `DEP-001`, `ANOM-001`, `MATH-001`, `METRIC-001`. Do not create a new record for every conversational paraphrase; create one when a claim, evidence item, implementation, or status materially changes.

## Safe integration order

1. **Freeze the map.** Add every candidate branch and anchor artifact before changing code.
2. **Resolve shared files first.** For each overlapping path, compare exact content and tests from both branches; choose a version or combine changes with a written reason.
3. **Integrate the dependency graph before higher-level memory behavior.** Its edge direction and invalidation semantics affect memory evaluation.
4. **Keep the A/B/C protocol and anomaly benchmark separate.** They answer different questions; do not combine their scores into one project metric.
5. **Run checks only after the intended code revision is fixed.** Record commit SHA, exact command, inputs/seeds, environment, raw output, and failures.
6. **Promote status only with evidence.** Synthetic correctness does not imply real-world effectiveness; implementation does not imply benefit.
7. **Never modify `main` as part of this mapping step.** Integrate via a reviewed PR after overlap and provenance are resolved.

## First minimal backlog

1. [ ] Inspect exact diffs for the shared-file list above.
2. [ ] Compare both memory branch versions of `RESEARCH_STATE.md`, `memory/evidence_graph.py`, and their tests.
3. [ ] Create a small artifact registry from these five branch states; mark uninspected files as unknown rather than assuming completeness.
4. [ ] Establish metric lineage for both `metrics_master.json` snapshots before comparing values.
5. [ ] Only then choose a merge sequence and run targeted checks on the selected revisions.

## Anti-loop / stop rule

Do not repeat a repository-wide self-check unless one of these changed: branch tip, source artifact, evidence, dependency, or an identified contradiction. Each pass must produce a concrete delta (new artifact, resolved conflict, corrected status, or explicit blocker). Otherwise stop and report "no new evidence".


## Second pass: exact file identity checks (2026-12-17)

This pass compared the returned Git blob SHA for a small, deliberately selected subset of files. It is not a full diff review.

| File | Main | Mathematical Radar | Multisensory Radar | Finding |
|---|---|---|---|---|
| `benchmarks/cache_policy_comparison.py` | absent | `04eb3fd1b7ced3145e8997a0a53bcb86b5cebddf` | same SHA | Exact same file content in both feature branches; absent from main |
| `benchmarks/safe_reuse.py` | absent | `2ae899fee8343ab969871933e107e4d90068593d` | same SHA | Exact same file content in both feature branches; absent from main |
| `research/MATHEMATICAL_RADAR.md` | absent | `4c7e42a92919f736df4e7e4ca306e9b3051f4259` | `456226870ce630b9dac95b6dd8f61bdb3e526389` | Same path has different content; requires content-level reconciliation |
| `RESEARCH_STATE.md` | `dd26175aa7d613b51abde80f78f8d76e592da5b1` | not checked in these feature refs | `1607aa0afc55033b85be25b10df261136a514d34` on Memory A/B/C; `de32b19a6bc07e343e12173cd74554e30ff4b89d` on dependency fix | Both memory branches differ from main and from each other; preserve/reconcile, do not overwrite |
| `memory/evidence_graph.py` | `e3c0994ff102ed46734a808b62decd3cc35d209e` | not checked in these feature refs | same SHA returned for Memory A/B/C and dependency fix | Fetch reports identical content despite compare metadata listing a change on the dependency-fix comparison; treat this as a source inconsistency to resolve before merge, not as proof either tool is wrong |

**Important correction to merge assumptions:** a shared path does not automatically mean a conflict. The two sampled safe-reuse files are byte-identical across the two large feature branches, so they do not need a semantic merge between those branches. However, the mathematical radar document differs and the branch histories diverge, so a merge still needs deliberate review. File identity was checked only for the rows above.

## Updated immediate decision

Do not start by merging all branches. First reconcile the **smallest integration seam**:
1. choose one canonical copy of the identical safe-reuse/cache files (document why);
2. reconcile the two versions of `research/MATHEMATICAL_RADAR.md` while preserving unique content from each;
3. compare the three `RESEARCH_STATE.md` versions section-by-section;
4. keep the graph's final content identity separate from branch-history/CI differences; revisit only if a new blob SHA or code change appears.

This reduces manual work by separating **identical content**, **content conflicts**, and **tool/report discrepancies** instead of treating every branch as an undifferentiated pile.


## Research graph and stable IDs — 2026-12-18

The proposed cross-chat indexing scheme is documented in [`research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`](SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md). It defines stable IDs for thoughts, concepts, hypotheses, questions, experiments, results, artifacts, decisions, sources, and unresolved issues, plus typed relationships and provenance rules. This is an archive schema only: it has not yet been populated at scale or evaluated. Start with a small pilot before bulk migration. See registry entry `GRAPH-001`.


## Hybrid dynamic retrieval — 2026-12-18

The research graph schema now includes a proposal for combined lexical, metadata, sparse-matrix, graph-traversal, and optional semantic/AI retrieval. See [`research/SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md`](SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md), section “Hybrid dynamic retrieval”. Registry ID: `SEARCH-001`. This is a proposed design; no retrieval benefit has yet been measured.


## Architecture invariant: AI is an optional layer — 2026-12-18

**CORE-001 (PROPOSED):** AI is an optional adapter/capability layer, not the Shroomy/IAC core. The core should retain its data model, provenance, matrix/graph operations, deterministic retrieval, and rule-based checks when AI is disabled or replaced. AI-specific interpretation/generation is allowed to degrade independently. This is a target invariant, not a verified property of the current repository. See the architecture invariant in the [research graph schema](SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md) and registry entry CORE-001. Next minimal test: run a bounded core workflow with AI disabled and record implemented, passing, failing, and missing steps.


## System-level adaptation — 2026-12-18

**CORE-002 (PROPOSED):** Shroomy/IAC is the enclosing system and may orchestrate, configure, adapt, or replace task-specific AI models and algorithms when resources and validated procedures permit. AI remains an interaction/analysis channel or component, not the system's identity. Separate system-level control, core mechanisms, adaptive components, and interaction channels. Any proposed self-change must pass a bounded evaluation against a stable baseline and constraints, retain provenance, and be rejectable or reversible where feasible. No autonomous self-modification or model-training capability is claimed as implemented. See the [research graph schema](SHROOMY_IAC_RESEARCH_GRAPH_SCHEMA_2026-12-18.md) and registry entry CORE-002.


## Dynamic relational growth — mycelium analogy

The new conceptual note [research/MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md](MYCELIUM_GROWTH_AND_DYNAMIC_RELATIONAL_NETWORK_2026-12-18.md) records **MYC-001**: a system may change both relation weights and network topology, with converging paths potentially forming candidate hubs/nodes. Status is **PROPOSED / UNTESTED**. It is linked to the matrix-first, graph, hybrid-retrieval, and optional-AI directions; no implementation or benchmark result is claimed.

## Deep research — mycelium and adaptive networks

The literature synthesis is in [research/DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md](DEEP_RESEARCH_MYCELIUM_ADAPTIVE_NETWORKS_2026-12-18.md) (**MYC-002**). It distinguishes weighted graph representation, dynamic fungal growth/fusion, biological hyphal knots, adaptive rewiring, and stigmergic external traces. It records three falsifiable hypotheses and minimal tests; no project benchmark has been run. Read this before extending the mycelium analogy or claiming it is validated.

## Relation coverage work — 2026-12-18

- [Unmarked relation discovery protocol](UNMARKED_RELATION_DISCOVERY_2026-12-18.md): separates reviewed evidence from unreviewed candidate links.
- [Relation candidate queue](RELATION_CANDIDATE_QUEUE_2026-12-18.md): provisional cross-artifact candidates with explicit review status.
- [Repository inventory and relation audit](REPOSITORY_INVENTORY_RELATION_AUDIT_2026-12-18.md): bounded recursive tree snapshot, source-grounded implementation/schema gap candidates, and branch-scope corrections.

**Current finding:** the inspected repository snapshot has 61 files, 27 Markdown files, and 21 files under `research/`. This is not the complete cross-branch archive. The inspected `memory/evidence_graph.py` has no explicit candidate-edge queue or `not_examined` / `reviewed_no_relation` state; treat this as an implementation-to-proposal gap to review, not proof that no other component implements it. No retrieval benchmark or archive-wide relation scan has run.


## Schema/runtime compatibility audit — 2026-12-18

- [Schema ↔ runtime compatibility audit](SCHEMA_RUNTIME_COMPATIBILITY_AUDIT_2026-12-18.md): field-by-field comparison of proposed schema against `memory/evidence_graph.py` and `memory/store.py`; includes legacy relation concepts from `axis_of_transition/sections/06_природа_связей.html` as candidates, not facts.
- The key structural gap is the lack of an explicit candidate-relation/review-state model in the inspected runtime graph. Keep candidate links separate from accepted evidence edges; no dependency was installed and no runtime test was claimed in this audit.


## Self-application reconciliation — 2026-12-18

The current bounded audit is in [`research/SELF_APPLICATION_RECONCILIATION_AUDIT_2026-12-18.md`](SELF_APPLICATION_RECONCILIATION_AUDIT_2026-12-18.md). Confirmed defects: literal Markdown escape sequences in the map, stale current blob pointers in the registry, and a missing dedicated registry row for the schema/runtime audit. The ten-record schema pilot is manual, not a runtime validator. Next: refresh the recursive tree at the current branch tip, reconcile every artifact against the registry, then run deterministic schema/ID checks before any migration.


## Phone-first implementation — 2026-12-18

- [Termux guide](../mobile/README_TERMUX.md): local-first Android workflow with standard-library Python.
- [Infrastructure architecture and staged bridges](PHONE_FIRST_INFRASTRUCTURE_PLAN_2026-12-18.md): capture → provenance-aware records → candidate/evidence relation layers → integrity log → validation → evaluation.
- Runtime scaffold: `iac_core/`; tests: `tests/test_core.py`; synthetic fixtures: `examples/`; CI workflow: `.github/workflows/python-tests.yml`.
- **Status:** files added to `feature/termux-local-infrastructure-dec-2026`; phone execution and GitHub Actions results are not yet verified. No archive import or retrieval benchmark has run.
