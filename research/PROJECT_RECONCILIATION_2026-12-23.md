# Shroomy/IAC project reconciliation — 2026-12-23

## Status and scope
Status: repository/API audit completed for the selected artifacts and open pull requests; no code or benchmark was executed in this pass.
Repository: `Tracer90/iac-research`.
Working branch for this note: `research/repository-landscape-audit-dec-2026`.
This note records observed repository metadata and existing research artifacts. It does not claim that all branches or archives have been exhaustively inspected.

## Invariants retained
- Synchronization with external feedback is the central research intuition, not an established universal law.
- Keep observations, hypotheses, implementations, tests, and independently verified results separate.
- A passing structural/contract test does not establish semantic factual accuracy.
- Analogies across mathematics, biology, cognition, and AI generate candidate hypotheses; transfer requires an explicit mapping and falsifiable test.
- Distinguish zero/absence, balance, conflict, transition, and deliberate no-op; preserve source signals and provenance.
- Do not overwrite archived baselines. Reruns need source revision, command, environment, seed, data/fixture hash, logs, exit status, and result hash.
- Bound correction cycles; no unbounded self-checking.

## Current high-priority research artifacts observed
- PR #24, `experiment/invariant-retention-ab-dec-2026`: proposed A/B/C test of invariant retention across long contexts. PR description says fixtures, runs, and independent ratings have not yet been completed; no performance claim.
- PR #23, `experiment/multisensory-radar-benchmark-dec-2026`: deterministic synthetic benchmark for anomaly radar. Explicitly a toy benchmark, not real-world sensor or LLM evidence.
- PR #25, `feature/termux-local-infrastructure-dec-2026`: standard-library phone-first archive scaffold, candidate-vs-evidence edges, JSONL, hash-linked append-only log. PR description says real archive not imported, CI not yet observed passing, and Termux execution remains for the user.
- PR #21, `research/masking-nonzero-baselines-dec-2026`: synthetic diagnostic for zero-baseline and correlated-perturbation masking. PR description reports 4 local tests passed; CI must be checked separately.
- PR #18, `research/mathematical-radar-dec-2026`: mathematical radar and safe computation reuse proposal; documentation/hypothesis only, no implementation or performance improvement claimed.
- PR #17: adaptive refinement benchmark protocol and pilot fixture; remains an open proposal.
- PRs #13–#16: research landscape, cross-disciplinary evidence map, provisional OneDrive chat triage, and attention/multiscale diary. The OneDrive triage explicitly states the underlying archive contents were not fetched in that session.

These PRs have different base branches. They are not a single integrated release. Their open state does not establish that checks pass.

## Formal verification and specification fidelity
The file `research/FORMAL_VERIFICATION_FAILURE_MODES.md` on `research/mathematical-radar-dec-2026` separates:
1. internal validity of a derivation relative to encoded premises; and
2. fidelity of the encoded specification to the original task.
It proposes dependency-graph invalidation, layered verification, and falsifiable tests for specification drift, dependency cascades, long chains, and validator independence. These are research proposals, not validated results.

## Archive reconciliation findings retained
The existing `research/ARCHIVE_RECONCILIATION_2026-12-17.md` states that:
- archived synthetic anomaly results, synthetic routing results, and a 36-case manually constructed Relation Filter benchmark are different evidence classes and must not be pooled;
- a historical local Cognitive Filter audit reported 11/14 checks passing, with recorded failures around caller-controlled verification flags, unsupported factual claims, and loss of custom diagnostic fields;
- later hardening notes do not prove the current revision is fixed; the exact revision must be tested;
- persistent self-application was labelled a specification, not an implementation;
- no tests or benchmarks were executed during that archive-reconciliation pass.

## Current audit limitations
- This pass inspected selected files, branch names, PR metadata, and commit metadata via GitHub tools. It did not clone the repository or run local commands.
- The combined-status endpoint returned no status entries for the three sampled PR head commits (#23, #24, #25). Empty status entries are not proof of success or failure; CI run details need a separate workflow-run inspection.
- No complete branch-by-branch tree comparison was performed.
- No real LLM benchmark, 16-case Specification Fidelity experiment, or Termux execution was performed in this pass.

## Recommended next sequence
1. Inspect CI workflow runs for PRs #23, #24, #25 and the current reproducibility workflow; record actual conclusions, not just status badges.
2. Review PR #18 and its mathematical radar note, then compare it against the current formal-verification failure modes and dependency-probe work to identify duplicate concepts and missing links.
3. Make one canonical artifact registry with fields: artifact ID, path/URL, branch/commit, type, status, provenance, dependencies, tests, latest run, limitations, next decision.
4. Prioritize one bounded reproducibility run before opening more synthetic benchmark families. The strongest candidate is the specification-fidelity/dependency-invalidation path because it addresses a known architecture failure mode.
5. Keep the 16-case blind Specification Fidelity protocol preregistered; do not mark it executed until outputs and independent ratings exist.

## Decision
The next valuable action is reconciliation and reproducibility, not expanding the architecture. Preserve the current default branch unchanged until review and evidence justify integration.
