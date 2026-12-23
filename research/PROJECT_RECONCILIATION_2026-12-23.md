# Shroomy/IAC project reconciliation — 2026-12-23

## Status and scope
Status: selected repository artifacts and PR metadata audited; CI results inspected for the radar benchmark; a visible-abstention policy prototype has now been added on the PR #23 branch, but its new tests have **not yet been observed passing in CI**.
Repository: `Tracer90/iac-research`.
Working branch for this note: `research/repository-landscape-audit-dec-2026`.
This note records observed repository metadata and selected artifacts. It does not claim that all branches or archives have been exhaustively inspected.

## Invariants retained
- Synchronization with external feedback is the central research intuition, not an established universal law.
- Keep observations, hypotheses, implementations, tests, and independently verified results separate.
- A passing structural/contract test does not establish semantic factual accuracy.
- Analogies across mathematics, biology, cognition, and AI generate candidate hypotheses; transfer requires an explicit mapping and falsifiable test.
- Distinguish zero/absence, balance, conflict, transition, deliberate no-op, and insufficient evidence; preserve source signals and provenance.
- Do not overwrite archived baselines. Reruns need source revision, command, environment, seed, data/fixture hash, logs, exit status, and result hash.
- Bound correction cycles; no unbounded self-checking.
- **Abstention must be visible.** A system must not silently convert ambiguity into “normal” or remove unresolved cases from evaluation.

## Current high-priority research artifacts observed
- PR #24, `experiment/invariant-retention-ab-dec-2026`: proposed A/B/C test of invariant retention across long contexts. Fixtures, runs, and independent ratings have not been completed; no performance claim.
- PR #23, `experiment/multisensory-radar-benchmark-dec-2026`: deterministic synthetic benchmark for anomaly radar. Explicitly a toy benchmark, not real-world sensor or LLM evidence. The branch now also contains a separate visible-abstention policy prototype and tests; those new tests are pending CI confirmation.
- PR #25, `feature/termux-local-infrastructure-dec-2026`: standard-library phone-first archive scaffold, candidate-vs-evidence edges, JSONL, hash-linked append-only log. Real archive import and user-side Termux execution remain outstanding.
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

## CI and benchmark validity findings
- PR #23 initially failed because `skills` was not on the import path in the CI job. A guarded ZIP extraction was added in commit `921bf7955c80c6a60d64e8959da8a64f41a4d15c`; workflow run [#51291600148](https://github.com/Tracer90/iac-research/actions/runs/51291600148) then passed 73 unit tests and the deterministic smoke benchmark.
- A second-pass review found an oracle leak: the first active-probe detector used a generator-controlled boolean that disclosed the hidden family label. This was replaced with a simulated numeric probe observation and a `normal_but_unusual` control that shares the same high probe value as the hidden anomaly.
- Workflow run [#51291890292](https://github.com/Tracer90/iac-research/actions/runs/51291890292) reported 74 unit tests and the smoke benchmark passing for its revision. On 90 synthetic cases, A recall was 0.0714 / false-alarm rate 0.0; B recall 0.8571 / false-alarm rate 0.0; C recall 1.0 / false-alarm rate 0.5. This demonstrates a trade-off in a hand-built toy benchmark, not a general advantage or real-world performance.
- The active-probe responses remain hand-authored; noisy response distributions, calibration, held-out parameters, and independent review remain missing.

## New bounded experiment: visible abstention
Added on PR #23 branch:
- `experiments/abstention_policy.py`
- `tests/test_abstention_policy.py`
- updated `experiments/README.md`

The policy returns one of four visible outcomes: `signal`, `review`, `no_anomaly`, or `undetermined`. A high probe response shared by the anomalous `contextual_hidden` case and the normal `normal_but_unusual` control becomes `review`, not a confirmed signal and not silent normality. A missing probe response becomes `undetermined`. The metrics separate confirmed signals, reviews, false confirmed signals, anomaly visibility, and normal cases sent to review.

This is an implementation proposal encoded as a toy policy, not a validated detection method. It intentionally makes uncertainty visible. **Current status: code and tests committed; no CI run was returned for commit `63d178900b70afdc2a98f612ee3537b414c93c7d` when queried. Do not mark the new tests as passed until a workflow run confirms them.** The policy’s thresholds and response distributions are not calibrated.

## Research implication from self-application
The current experiment illustrates three different outcomes that must not be collapsed:
1. **Signal:** evidence crosses a declared threshold.
2. **Review:** an observation is unusual but cannot distinguish competing explanations.
3. **Undetermined:** a needed measurement is absent or unusable.

A review/undetermined outcome must remain visible in user-facing output and evaluation metrics. Otherwise the system can appear more accurate merely by suppressing ambiguous cases. Evaluate not only recall and false-alarm rate, but also review rate, missed anomalies, false-confirmed signals, and review burden. Abstention must not be allowed to improve scores by dropping difficult examples.

## Limitations and next sequence
- This was a selected-artifact API audit, not a complete branch-by-branch tree comparison or local clone/test session.
- No real LLM benchmark, 16-case Specification Fidelity experiment, archive import, or Termux execution was performed in this pass.
- The current abstention prototype has not yet been verified by CI.
- The new policy shares existing toy case generators and should not be treated as an independent evaluation set.

Next:
1. Inspect CI for the latest PR #23 head; correct any failures and record the exact tested commit.
2. Run the abstention metrics on fixed synthetic seeds and inspect family-level outcomes; do not tune thresholds against those same results.
3. Only then add predeclared noisy probe distributions and held-out parameters.
4. Continue canonical artifact registry work after the current integration state is clear.
5. Keep the 16-case blind Specification Fidelity protocol preregistered; do not mark it executed until outputs and independent ratings exist.

## Decision
The next valuable action is reproducibility and explicit handling of uncertainty, not adding more benchmark families. Preserve the default branch unchanged until review and evidence justify integration.


### Visible-abstention CI verification — 2026-12-23

- Latest PR #23 head tested: `6749ffbf9ffaf03f1e5099a48bd9bab46ed1ceac`.
- Workflow run [#51292748558](https://github.com/Tracer90/iac-research/actions/runs/51292748558) completed with conclusion **success**. The guarded core extraction, unit-test step, and deterministic benchmark smoke step all completed successfully.
- This run verifies the newly added `experiments/abstention_policy.py` and `tests/test_abstention_policy.py` are included in a successful CI test run. The available job summary confirms the unit-test step passed; no independent local execution or external evaluation was performed.
- Interpretation: ambiguous high probe responses are now represented as visible `review`; missing probe values as `undetermined`. This prevents these states from being silently reported as normal in this toy policy. It does not prove that the policy reduces real-world false alarms or that its thresholds are calibrated.
- The PR remains open and targets `research/multisensory-anomaly-radar-dec-2026`, not `main`. No merge was performed.


### Noisy-probe sensitivity extension — 2026-12-23

- Added `experiments/noisy_probe_sensitivity.py` and `tests/test_noisy_probe_sensitivity.py` on PR #23's head branch.
- Noise levels are predeclared as `0.0, 0.25, 0.5, 1.0, 1.5`; perturbations are deterministic per case and sigma. The sweep reports false confirmed signals, reviews, anomaly visibility, and unflagged anomalies separately.
- Updated `experiments/README.md` with run instructions and the limitations of this sensitivity analysis.
- Latest observed PR head: `19d81f7eb3e707fd24906c3365ce3143c7eb7d76`. At the time of this note, no Actions run was listed for that exact SHA and its commit status was pending with zero reported statuses. Therefore the new noisy-sensitivity tests are **not yet verified by CI**. The earlier CI success for abstention remains valid only for the earlier tested SHA.
- Expected interpretation: increasing measurement noise can move cases across the fixed threshold, changing review burden and visibility. This does not tell us what noise levels are realistic; Gaussian noise is only a stress-test placeholder until grounded in a real measurement process.
