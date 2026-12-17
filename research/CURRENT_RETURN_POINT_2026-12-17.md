# Current return point — Shroomy/IAC repository audit

**As of:** 2026-12-17  
**Branch:** `research/repository-landscape-audit-dec-2026`  
**Purpose:** Resume later from the latest evidence state without replaying the entire history or treating old hypotheses as current facts.

## Current working interpretation

IAC is being investigated as a context-preserving correction architecture: preserve claims and provenance, track dependencies and contradictions, run bounded checks, and revise affected conclusions without erasing prior states.

**Status:** working synthesis / hypothesis. This is not proof of a complete, integrated system.

## Start here, in this order

1. [Project map](PROJECT_MAP.md) — branches, workstreams, conflicts and integration order.
2. [Artifact registry](ARTIFACT_REGISTRY.md) — stable IDs, evidence statuses, exact source identities and next decisions.
3. [Reconciliation notes](RECONCILIATION_NOTES_2026-12-17.md) — bounded cross-branch comparisons.
4. [Bidirectional verification invariant](BIDIRECTIONAL_VERIFICATION_INVARIANT_2026-12-17.md) — how to audit a claim forward and backward.
5. [Archive reconciliation](ARCHIVE_RECONCILIATION_2026-12-17.md) and [archived benchmark inventory](ARCHIVED_BENCHMARK_ASSETS_2026-12-17.md) — recovered historical assets and their limits.
6. [Multiseed benchmark audit](MULTISEED_BENCHMARK_BIDIRECTIONAL_AUDIT_2026-12-17.md) — latest specific code/CSV/report static audit.
7. [Metrics provenance recovery](METRICS_PROVENANCE_RECOVERY.md) and [snapshot diff](METRICS_SNAPSHOT_DIFF_2026-12-17.md) — separate NOESIS legacy metrics issue.

## Latest concrete state

- Repository cleanup/reconciliation is documentation-only on this branch. `main` was not changed and no feature branch was merged.
- The multiseed audit document records a static comparison claiming 72 rows, 864,000 synthetic sequences, and agreement for 12 report winners. During this repository-cleanup pass, the underlying ZIP/source/CSV/report could not be re-opened for independent byte-level verification; see the audit's verification-boundary section. Treat those details as provisional until the exact archive is available again.
- The benchmark was **not rerun**. Status remains `static-audit-complete / archived-unrerun / execution-not-performed`.
- The audit records two potential methodological concerns (correlated-noise normalization and same-sample FPR calibration). Recheck them against the exact source before modifying the experiment.
- Historical NOESIS metric snapshots differ at 70 scalar leaf values and their generator provenance remains unverified. Do not average them or choose a canonical snapshot without source/run evidence.
- Archived Shroomy/IAC synthetic benchmarks are distinct from NOESIS metrics and do not establish LLM factuality or real-world effectiveness.
- No archive source, baseline CSV, or historical metric snapshot was modified in this pass.

## Next actions when resuming

1. First inspect whether the branch tip or source artifacts changed. Do not repeat the same audit if nothing material changed.
2. When the user is ready, copy the multiseed script to an isolated work directory, record Python/NumPy versions and hashes, rerun unchanged, and compare output without overwriting the baseline.
3. Only in a separate version, test corrected AR(1) handling and independent held-out FPR estimation.
4. Update the registry and this return point only when evidence/status changes.
5. Do not merge to `main` until overlapping branch files and provenance are resolved.

## Verification rule for future sessions

For every material claim, maintain both traces:

- **Forward:** requirement → method/code → inputs/config → execution → raw output → conclusion.
- **Backward:** conclusion → raw output/log → execution/config → exact source/input → requirement.

Record mismatches as findings. Reverse checks must use evidence independent of the original derivation where feasible. Default to one forward/backward pass; repeat only after new evidence, a changed revision, a specific discrepancy, or elevated risk.

## Status vocabulary

Use precise labels such as `documented`, `archived-unrerun`, `reproduced`, `diverged`, `partial`, `unverified`, `blocked`, and `not-implemented`. Never promote a claim because a file exists or a report sounds convincing.

**Return instruction:** resume from this document and the linked registry; do not reconstruct from chat summaries alone, do not assume old branch state is still current, and do not claim a run happened unless its command, environment, inputs, and outputs are recorded.
