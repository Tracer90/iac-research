# IAC Project Map — deterministic entry point

**Updated:** 2026-12-17  
**Purpose:** Stop reconstructing the project manually from disconnected chats and branches. This is a navigation/decision index, not a claim that the listed work is merged or validated.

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
