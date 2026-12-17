# Repository Landscape Audit — Shroomy/IAC ↔ NOESIS

**Date:** 2026-12-17  
**Branch:** `research/repository-landscape-audit-dec-2026`  
**Scope:** Repository structure, research continuity, cross-repository consistency, provenance of claims/metrics, and integration gaps. This is a read-only evidence review; no tests were added or run as part of this audit.

## Executive finding

The main issue is not a missing test. The project is distributed across at least two repositories, many long-lived research branches, a packaged legacy core, portal/paper materials, and separate metrics files. The conceptual links are richer than the current single-state summary makes visible. There is no verified canonical map in the inspected materials that ties every research claim to its current implementation, evidence artifact, metric-generation source, and current status.

## 1. Repository split and identity

- `Tracer90/iac-research` is the active recovery/reproducibility workspace. Its `RESEARCH_STATE.md` explicitly describes the current direction as a research architecture / living-systems assistant and says the packaged legacy core and historical trading-related material must not be mistaken for the current research objective.
- `Tracer90/synchronization-theory` presents the wider system as **NOESIS**, with a research index spanning 11 domains and 53 claimed discoveries (31 marked implemented, 12 theoretical, 10 proposed).
- These are related but not identical scopes. The relationship needs to be explicit: which concepts are historical source material, which are active IAC hypotheses, which are implemented in the packaged core, and which are not part of the current research objective.
- The IAC root `README.md` fetch returned 404; the existing recovery log also records that no root README was found during its earlier inventory. This makes onboarding and source-of-truth discovery harder.

## 2. Concrete cross-repository metric inconsistency

Both repositories contain a `metrics_master.json` with the same 13 top-level categories, but their values differ. A structural numeric comparison found **71 differing leaf values** (including scenario ordering). This is not necessarily a bug: they may represent different runs or code versions. The problem is that the inspected files do not establish which run, code version, seed, machine, or generator produced each snapshot.

Examples:
- Synchronization throughput: IAC `26,713` vs NOESIS `70,558`.
- Synchronization mean latency: IAC `0.0374 ms` vs NOESIS `0.0142 ms`.
- Brain throughput: IAC `389.3 ops/s` vs NOESIS `511.6 ops/s`.
- Perceptual autonomy: `0.32` vs `0.33`; maturity index: `0.125` vs `0.06`.
- Observer grounded rate: `0.65` vs `0.685`; mean divergence: `0.479` vs `0.574`.
- Feedback totals and profit factor also differ, which is especially important because the current IAC research direction is not trading performance.

Sources:
- [IAC metrics](https://github.com/Tracer90/iac-research/blob/main/metrics_master.json)
- [NOESIS metrics](https://github.com/Tracer90/synchronization-theory/blob/main/metrics/metrics_master.json)
- [IAC recovery log, cross-repository section](https://github.com/Tracer90/iac-research/blob/main/RESEARCH_STATE.md)

**Required interpretation:** both metric snapshots remain UNVERIFIED as comparative evidence until tied to versioned generator scripts, inputs, seeds, environment, commands, and raw run logs. Do not silently select one as canonical or average them.

## 3. Claim-strength mismatch

The NOESIS README advertises claims including “zero hallucination by construction,” provable Lyapunov stability, and structural correspondence to physics. The IAC recovery log correctly cautions that these are project claims and are not established merely by repository structure or the presence of formal artifacts.

This is a documentation/provenance inconsistency: public-facing summaries use stronger language than the cautious research-state ledger. Each claim should be split into:
1. exact formal proposition or operational definition;
2. implementation location and version;
3. evidence type (unit/contract test, synthetic simulation, formal proof, independent reproduction, real-world evaluation);
4. what remains outside the verified scope.

A checked state-machine invariant must not be presented as proof of zero hallucinations in open-ended language generation. A structural analogy to physics must not be presented as an established physical correspondence without a precise mapping and independent evidence.

Sources:
- [NOESIS README](https://github.com/Tracer90/synchronization-theory/blob/main/README.md)
- [NOESIS research index](https://github.com/Tracer90/synchronization-theory/blob/main/research/INDEX.md)
- [IAC recovery log](https://github.com/Tracer90/iac-research/blob/main/RESEARCH_STATE.md)

## 4. Research streams that should be connected, not flattened into one score

The current branch inventory includes separate streams for:
- provenance-aware memory and append-only event history;
- dependency direction and impact traversal;
- hidden-dependency probes and nonzero-baseline masking;
- invariant retention;
- multisensory anomaly radar;
- attention / multiscale diary;
- cross-disciplinary links;
- mathematical radar and safe computation reuse;
- adaptive refinement;
- OneDrive chat triage.

These are not unrelated modules. A plausible dependency map is:

**Observation channels → anomaly vector → candidate explanation → claims with provenance → typed dependency graph → bounded verification / next observation → decision → external feedback → versioned memory update.**

Cross-cutting invariants already visible across the notes:
- failure to detect is not evidence of absence;
- provenance and context must survive compression;
- dependent conclusions should be reviewed when source facts change;
- uncertainty, contradiction, missing evidence, stale evidence, and falsification are different states;
- correlated copies of one source do not constitute independent corroboration;
- anomaly detection and verification need explicit budgets and stop rules;
- a numeric zero must retain a typed meaning and underlying provenance;
- analogies generate hypotheses but do not validate them.

This dependency map is a synthesis of existing research notes, not a claim that the full end-to-end system has been implemented.

## 5. Status gaps visible in the inspected artifacts

- The Memory A/B/C protocol explicitly says no model benchmark has been run. Its scorer validates structured traces and cannot score free-text semantic correctness by itself.
- The Multisensory Anomaly Radar document is a research proposal, not an implemented detector or evidence of improved LLM reasoning.
- The dependency-probe coverage report describes a deterministic synthetic sweep with a generated oracle. It informs probe coverage under the generated functions, not general real-world or LLM performance.
- The mathematical transfer probe reports 12/12 matches on hand-authored cases whose labels were authored alongside the prototype. Its own report correctly calls this a sanity check, not an independent benchmark.
- `RESEARCH_STATE.md` is a useful recovery log but is not yet a complete index of the many current research branches and their integration state.

## 6. Main omissions to resolve

1. **Canonical project map:** one index linking every active concept to its source document, branch, code/artifact, evidence status, dependencies, and next decision.
2. **Claim registry:** unique IDs, exact claims, provenance, scope, status, last-reviewed date, and supersession links.
3. **Metric lineage:** a manifest beside every metric snapshot with commit SHA, generator path/version, seed, environment, command, input data, and raw output location.
4. **Cross-repository ownership:** decide which repository is canonical for architecture, research claims, code, metrics, and publication language; add explicit version links between them.
5. **Status vocabulary:** harmonize terms such as proposed, implemented, contract-tested, synthetic-evaluated, formally checked, independently reproduced, and externally validated.
6. **Integration map:** show which research threads feed into the current anomaly/provenance/dependency/feedback architecture and which remain historical or speculative.
7. **Scope guard:** separate active Shroomy/IAC research from historical NOESIS/trading material without deleting potentially useful provenance.

## 7. Recommended order of work

1. Build the canonical claim-and-artifact index first; do not write new tests until the repository's evidence map is clear.
2. Reconcile the two metrics files by recovering their generators and provenance; if the origins cannot be recovered, label both snapshots as historical/unverified rather than inventing lineage.
3. Review the NOESIS index claims against the actual cited files and classify each as implemented, implemented-but-unverified, formally checked within a stated scope, synthetic-only, theoretical, or proposed.
4. Link current IAC research streams through the dependency map above, preserving uncertainty and source boundaries.
5. Only after the map is stable, choose the smallest integration gap with the highest consequence for the current research objective.

## Audit limits

This was a targeted repository-level review of the recovery log, selected branch documents, the NOESIS index/README, both metrics snapshots, branch names, and search results. It was not a complete file-by-file audit of every branch or every artifact in the packaged ZIP. No tests were run for this audit, and no scientific claim was independently validated by this review.
