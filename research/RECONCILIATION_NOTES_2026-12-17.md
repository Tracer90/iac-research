# Reconciliation Note — Mathematical Radar and Memory State

**Date:** 2026-12-17  
**Branch:** `research/repository-landscape-audit-dec-2026`  
**Purpose:** Record a bounded content reconciliation without merging source branches or overwriting historical files.

## 1. Mathematical Radar: combine conclusions, not whole branch snapshots

### Source artifacts

- Mathematical Radar branch: [`research/MATHEMATICAL_RADAR.md`](https://github.com/Tracer90/iac-research/blob/research/mathematical-radar-dec-2026/research/MATHEMATICAL_RADAR.md), blob `4c7e42a92919f736df4e7e4ca306e9b3051f4259`.
- Multisensory branch: [`research/MATHEMATICAL_RADAR.md`](https://github.com/Tracer90/iac-research/blob/experiment/multisensory-radar-benchmark-dec-2026/research/MATHEMATICAL_RADAR.md), blob `456226870ce630b9dac95b6dd8f61bdb3e526389`.

The files are not identical. Use the mathematical-branch note as the current content base because it includes the later dated **Mathematical transfer probe — 2026-12-17**. Preserve this unique interpretation from the multisensory copy:

> The next bottleneck is not merely invalidation logic; it is dependency completeness. A cache can be consistent with the metadata it receives and still be wrong when that metadata omits a real influence. Reuse should remain disabled when dependency/provenance completeness cannot be justified, and semantic reuse needs an independent correctness check rather than similarity alone.

This is a reconciliation decision, **not yet a source-file merge**. Keep the two original branch versions intact until a reviewed integration change is prepared.

### Evidence status of the 2026-12-17 transfer probe

The probe reports 12/12 matches to hand-authored labels for a rule prototype and five unsupported/overbroad acceptances by a weak keyword baseline. Because the cases and labels were authored together, classify this as a **synthetic/software sanity check**, not independent validation, an LLM benchmark, or evidence of general reasoning improvement.

Next meaningful step: independent review of the labels and a frozen, blinded held-out set. Do not tune the rules on that held-out set.

## 2. `RESEARCH_STATE.md`: retain chronology; extract deltas

### Inspected source identities

- `main`: blob `dd26175aa7d613b51abde80f78f8d76e592da5b1`, 44,679 characters, sections 1–24.
- `experiment/memory-retrieval-abcs`: blob `1607aa0afc55033b85be25b10df261136a514d34`, 40,096 characters, ends at section 23.
- `fix/memory-dependency-direction`: blob `de32b19a6bc07e343e12173cd74554e30ff4b89d`, 38,129 characters, ends at section 22.

### Reconciliation decisions

1. Keep `main` as the historical chronology baseline. It includes the later structured A/B/C scorer record (section 24), post-merge CI records, and corrected verification status.
2. Do **not** copy the older branch's “PENDING CI” statement for the persistence test over the later `main` record. The `main` history records successful runs for the persistence test and fixture.
3. Preserve the A/B/C protocol and 12-case fixture as evaluation infrastructure. The actual A/B/C model comparison remains **NOT RUN**; implementation of a scorer is not a measured memory-quality improvement.
4. The dependency-direction branch has a useful design clarification: finding dependents should enqueue/recommend review without silently changing their epistemic status. However, the current fetched `memory/evidence_graph.py` blob is identical across the three inspected refs. Do not claim a final code-content delta from that file identity alone; retain branch-history and CI claims separately.
5. The branch snapshots are not disposable: they preserve the state and wording that existed when their notes were written. Do not rewrite history to make it look as if later verification was known earlier.

## 3. Shared dependency principle

The cache/reuse and memory tracks converge on one testable invariant:

**A result may be reused only when the dependencies and provenance that determine it are sufficiently complete and compatible with the current context. If completeness is unknown, fail closed or recompute; if a source changes, identify dependent claims for review without automatically declaring them false.**

This is a candidate invariant synthesized from the artifacts, not proof that all project components implement it end to end.

## 4. Current maturity boundary

| Item | Status | What is not established |
|---|---|---|
| Safe-reuse/cache experiments | Implemented; prior synthetic runs documented | Natural-language semantic equivalence or real-world error rates |
| Provenance-completeness gate | Implemented structural rule and boundary tests documented | Reliability of an automatic completeness verifier |
| Math transfer probe | Synthetic/software sanity check | Independent generalization or LLM improvement |
| Memory A/B/C protocol and scorer | Evaluation infrastructure implemented; CI evidence recorded in source history | A/B/C model comparison result |
| End-to-end IAC/NOESIS synthesis | Working hypothesis | Fully integrated and independently validated architecture |

## 5. Next bounded cleanup actions

1. When preparing a source integration, add the dependency-completeness interpretation to the selected Mathematical Radar copy with attribution to the multisensory source.
2. Keep `RESEARCH_STATE.md` on `main` as the timeline; create dated addenda for genuinely new reconciliations rather than replacing it with shorter snapshots.
3. Before any branch integration, inspect exact diffs for the shared implementation files and record the selected blob SHA.
4. Do not run broad tests during this repository-structure pass. Run targeted validation only after a concrete integration revision is selected and the user asks for testing or authorizes that step.

## Stop rule

This pass is complete when the unique content, source identities, evidence limits, and next integration decision are recorded. Do not repeat the same audit unless a branch tip, source artifact, evidence item, dependency, or contradiction changes.
