# External Architecture Transfer Matrix — Shroomy/IAC
**Date:** 2026-12-25  
**Status:** implementation proposal / test plan; not an implementation result  
**Target context:** PR #27, `research/signal-logistics-diffusion-2026-12-25`  
**Scope:** transfer only testable mechanisms from Graphiti, WikiTrace, GLOVE, Memento 3, Plan-on-Graph, and DSPy. Do not claim equivalence or superiority.

## Decision
Do not add these projects as runtime dependencies yet. First test the mechanisms against the existing evidence/provenance record and the reconstructed Specification Fidelity protocol. Keep PR #27 draft and unmerged until a neutral paired runner and reproducible outputs exist.

## Transfer matrix

| Source | Transferable mechanism | IAC representation | Minimal acceptance test | Main risk |
|---|---|---|---|---|
| Graphiti — https://github.com/getzep/graphiti | Temporal facts/relations; retain history when facts change | Append-only, time-scoped evidence edges with valid-from/valid-to and source IDs | Supersede one fact; historical query returns old state, current query returns new state; no silent overwrite | False temporal inference; graph complexity |
| WikiTrace — https://github.com/yukyeongleee/wikitrace | Every reusable lesson links back to source trajectory/evidence | Each hypothesis/lesson points to source observation(s), reasoning note, outcome, and original artifact digest | Remove or corrupt a source; dependent lesson becomes unverifiable, not silently trusted | Provenance exists syntactically but doesn't support the claim |
| GLOVE — https://arxiv.org/abs/2601.19249 | Probe mismatch between stored memory and fresh observations | Fresh observation is a separate event; mismatch creates a discrepancy record and bounded revalidation request | Change environment after a cached conclusion; system flags stale conclusion and requests minimal discriminating observation | Mistaking one noisy observation for environmental drift |
| Memento 3 — https://arxiv.org/abs/2610.11794 | Explicit revisable world rules; prediction-error-driven update; replay verification | Store prediction before outcome; record observed result, error, proposed rule revision, replay/test result | On held-out transition, old rule fails; candidate update accepted only if it reproduces observation and passes prior invariant tests | Overfitting to one example; self-confirming abstraction |
| Plan-on-Graph — https://arxiv.org/abs/2410.23875 | Adaptive path search and correction of invalid reasoning paths | Typed dependency graph; path-local status and bounded retry count | Inject one broken dependency; invalidate affected path without discarding unrelated valid paths | Unbounded search or cascading invalidation |
| DSPy — https://github.com/stanfordnlp/dspy | Optimize modular pipeline against fixed evaluation data | Treat each filter stage as a versioned candidate; optimize only on development set, report held-out set separately | Candidate cannot change test fixtures/labels; held-out evaluation runs unchanged | Leakage from tuning on evaluation cases |

## Proposed minimum data contract

Every stored item must have:
- `id`, `kind` (observation, source, hypothesis, prediction, outcome, correction, decision);
- `status` (hypothesis, observed, supported, contradicted, tested, unknown);
- `source_ids` and content digest where applicable;
- `created_at`, optional `valid_from`/`valid_to`;
- `depends_on` and `supersedes` links, without deleting historical records;
- `prediction` and `outcome` kept separate;
- `confidence` only if its meaning and calibration procedure are defined;
- `test_id`, `protocol_version`, and `environment` for experiment-derived claims.

Do not collapse missing, unknown, contradicted, and numeric zero into one state. Do not promote an inferred edge to evidence merely because it was retrieved repeatedly.

## One bounded integration experiment

**Question:** Does evidence-linked, temporal dependency tracking improve detection and correction of stale or specification-mismatched conclusions over the current baseline, without increasing false alarms or breaking unrelated invariants?

### Conditions
- A: current baseline / current Cognitive Filter path, frozen.
- B: A plus source-linked evidence and temporal versioning.
- C: B plus explicit prediction-vs-observation comparison and one bounded correction/replay pass.

Use the already reconstructed protocol at `research/SPECIFICATION_FIDELITY_BLIND_AB_PROTOCOL_V1_2026-12-25.md` only after confirming its existence and freezing a neutral runner. The reconstructed protocol is not the recovered original protocol and has not been executed. Do not substitute the repository smoke benchmark for this paired A/B/C evaluation.

### Cases
Use a blinded, held-out set with balanced examples of:
1. source substitution / provenance mismatch;
2. stale fact after environment change;
3. false dependency vs true dependency;
4. valid old fact that remains historically true but is no longer current;
5. one corrupted inference with downstream dependent claims;
6. unrelated invariant that must remain unchanged;
7. missing evidence where the correct answer is UNKNOWN;
8. no-change controls to estimate false alarms.

Freeze case labels and expected outcomes before running any condition. Use the same input cases and budget across conditions. Keep synthetic cases labelled synthetic; do not infer real-world prevalence from them.

### Primary outcome
Per-case correct final decision under the frozen specification, scored by a reviewer blind to condition.

### Secondary outcomes
- detection recall and false-positive rate;
- fraction of dependent conclusions correctly invalidated/recomputed;
- fraction of unrelated valid conclusions preserved;
- provenance completeness and source-verification success;
- number of correction passes, tool/model calls, and elapsed time;
- regressions on prior invariant-retention cases.

### Stop / acceptance rule
- Maximum one correction pass unless new external evidence appears or a predeclared high-risk exception applies.
- Never mark an unknown source as verified.
- A candidate cannot be accepted on aggregate accuracy alone if it increases false positives or damages invariant retention beyond the predeclared tolerance.
- Report all case-level outcomes and failures; no post-hoc threshold tuning.
- If the runner cannot isolate conditions or preserve identical inputs, mark the experiment BLOCKED rather than interpreting results.

## Current blockers and next action
1. Inspect PR #27 and confirm the exact package entrypoint and current tests.
2. Build a read-only paired runner around the actual packaged Cognitive Filter; do not patch/rebuild the package during a condition.
3. Freeze and hash input cases, labels, protocol, and candidate versions.
4. Execute A/B/C on held-out cases; save raw outputs before scoring.
5. Have the human reviewer adjudicate ambiguous cases without seeing condition labels.
6. Publish results and limitations. Keep all PRs separate until reviewed.

## Evidence ledger
- The external project descriptions above are based on their public repositories/papers and are design references, not independent validation of IAC.
- PR #27's own description says its 16-case Specification Fidelity protocol is reconstructed, not the recovered original, and has not been executed.
- No new IAC benchmark was executed while creating this document.
- No claim is made that any external architecture has been integrated into the runtime.
