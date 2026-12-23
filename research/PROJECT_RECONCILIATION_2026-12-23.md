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


## CI follow-up inspected after initial draft
Workflow-run metadata and the failing job log were subsequently inspected:
- PR #23 head `a7658165ceeee399f6421708e1e9c3ac0c0f5ec2`: workflow `Research benchmark tests` failed. The unit-test step ran 65 tests and errored while importing `tests/test_cognitive_filter_regression.py`: `ModuleNotFoundError: No module named 'skills'`. The deterministic benchmark smoke test was skipped because the preceding step failed. This is a concrete packaging/import-path issue to diagnose; it is not evidence that the benchmark's scientific hypothesis failed.
- PR #24 head `fa31661ecfbc2b8b2651b6ac5f297830e29b81fc`: no pull-request workflow run was returned for this SHA by the inspected endpoint. Treat CI as unknown, not passing.
- PR #25 head `7b42a19c92e565431300ba05208b7b4f41c5a57a`: observed runs `IAC reproducibility audit` and `Python tests` both completed successfully. This validates those CI jobs for that revision only; the PR description still says the real archive has not been imported and Termux execution remains outstanding.
- PR #18 head `e44382e9f5bfe3ac9028ffa400f4b3627137db1c`: observed `Memory architecture prototype` workflow completed successfully. This is a CI result for the prototype workflow, not evidence that the mathematical transfer hypotheses or the broader assistant-behaviour claims are validated.

Updated immediate priority: fix and rerun PR #23's missing `skills` import in its CI environment, then inspect the full CI history for PR #24. Do not start a new benchmark family before these integration/reproducibility gaps are resolved.

## Follow-up: CI import failure diagnosis and bounded repair

- **Observed failure:** PR #23 workflow ran 65 tests; 64 completed normally and one test module failed during import with `ModuleNotFoundError: No module named 'skills'`. The benchmark smoke step was skipped after the unit-test step failed.
- **Root cause found in workflow configuration:** `.github/workflows/research-benchmarks.yml` ran `python -m unittest discover -s tests -v` without creating the `.audit/extracted` directory that `tests/test_cognitive_filter_regression.py` explicitly adds to `sys.path`. The repository does contain `axis_of_transition/iac_core_v8.zip`, and the separate reproducibility workflow has a guarded extraction procedure.
- **Repair committed to the PR #23 branch only:** commit `921bf7955c80c6a60d64e8959da8a64f41a4d15c` adds a ZIP integrity check, rejects absolute/traversal/symlink entries, extracts into `.audit/extracted`, and asserts that `skills/__init__.py` exists before running tests. Main branch remains unchanged.
- **Validation state:** the commit is verified in the repository; no workflow run was returned for this new commit at the time of this note. Therefore the repair is **implemented, CI rerun pending/unverified**. Do not describe the failure as resolved until a new run passes the import step and deterministic smoke test.
- **Filter-derived classification:** this is a harness/setup failure, not a negative result for the anomaly-radar hypothesis. The other 64 test cases are useful structural evidence but do not validate real-world generalization. Keep these verdicts separate.

## Research implication from self-application

This incident gives a concrete test case for the project's proposed distinction between:
1. **specification fidelity** — does the workflow establish the preconditions that the test expects?
2. **execution validity** — did the test actually load and execute?
3. **behavioral validity** — did the implementation behave correctly on the defined cases?
4. **external validity** — does the result transfer beyond the synthetic fixture?

A result at one layer must not be promoted to a claim at a higher layer. This mapping is a useful operationalization of the project's specification-fidelity idea; one incident illustrates it but does not validate the general theory.

### CI rerun result — 2026-12-23

- Run: [Research benchmark tests #51291600148](https://github.com/Tracer90/iac-research/actions/runs/51291600148), triggered by repair commit `921bf7955c80c6a60d64e8959da8a64f41a4d15c`.
- **Observed:** safe extraction passed; all **73 unit tests passed**; deterministic smoke benchmark completed; job conclusion **success**.
- Smoke benchmark emitted 80 synthetic cases per condition and reported recall: A (aggregate) **0.0429**, B (multichannel) **0.8571**, C (bounded active probe) **1.0**. Its own output labels the result `synthetic_only` and says detectors/cases are hand-designed, not real-world prevalence.
- **Interpretation boundary:** this confirms the CI harness now runs and the expected toy benchmark behaves as coded. It does not show real-world anomaly detection gains, validate thresholds, or establish that the approach improves LLM reasoning. The high recall of C is partly a property of the constructed case generator and detector oracle; independent review and held-out cases remain necessary.
- **State transition:** import/setup failure = corrected on PR #23 branch; workflow = passed on this revision; external validity = unknown. Main branch remains unchanged.

### Second-pass Cognitive Filter: synthetic benchmark has oracle-assisted probe

Inspection of `experiments/multisensory_radar_benchmark.py` found a further limitation not captured by CI success:

- `make_case()` sets `probe_reveals = True` for the `contextual_hidden` family.
- `detect_c()` then returns `True` whenever `case.probe_reveals` is true, without simulating a probe measurement or evaluating an observed response.
- Because this flag is assigned by the generator from the hidden case family, condition C is effectively given an oracle bit for the specific hidden anomaly class. The reported recall of 1.0 for C is therefore **not evidence that active probing can discover a hidden anomaly in a realistic setting**. It confirms the hand-coded branch works as authored.
- This is not a CI failure: all tests can pass while a benchmark leaks its answer. It is a benchmark-validity/design issue, separate from the import/setup issue.

**Next minimal repair/test:** replace the boolean oracle with a simulated probe observation available only after spending the one-probe budget. Define response distributions for anomalous and normal-but-unusual controls, set the detection threshold before running, and report false-alarm rate and per-family metrics. Add a test proving the detector receives only the probe response—not the hidden family label or truth field. Keep the existing benchmark result archived as the baseline; label any repaired benchmark as a new version. Do not compare the new score as a clean improvement until the two versions' assumptions and case distributions are aligned.

**Theory update:** the project’s own layered validation distinction now has a concrete pair of examples: a setup failure can prevent code execution, while a test suite can pass on a benchmark whose detector has privileged access to a generator flag. Both require provenance and dependency checks, but they are different failure classes. This supports the usefulness of the distinction as an engineering checklist; it does not yet validate the broader cognitive theory.

### Probe-oracle repair and CI result — 2026-12-23

- Replaced the privileged boolean `probe_reveals` with a simulated numeric probe response. Condition C now applies a fixed threshold to that response after spending one probe.
- Added a `normal_but_unusual` control: its initial channels appear normal and its probe response is as high as the hidden anomaly's, but its ground-truth label is normal. This exposes the current threshold's false-alarm cost rather than silently giving the detector the answer.
- Added regression test `test_probe_response_is_not_anomaly_label` and updated documentation for nine case families.
- CI run [#51291890292](https://github.com/Tracer90/iac-research/actions/runs/51291890292), commit `1cb8dadb07a4ffa15a760c7563f5d0a2836cac53`: **74 unit tests passed**, deterministic smoke test passed, job conclusion **success**.
- Smoke metrics on 90 generated cases (10 seeds × 9 families): A recall **0.0714**, false-alarm rate **0.0**; B recall **0.8571**, false-alarm rate **0.0**; C recall **1.0**, false-alarm rate **0.5**. Status remains `synthetic_only`.
- **Interpretation:** C's recall rose at a substantial false-alarm cost in this constructed control. This is a more informative trade-off than the previous oracle-assisted 1.0 recall, but still not external evidence. The probe response distributions are hand-authored; the benchmark does not yet test noisy probe measurements, calibration, or generalization to real sensors/LLMs.

**Decision:** retain the old result as a superseded baseline, use this version for future development, and do not claim a general advantage from these scores. The next minimal improvement is to add predeclared noisy probe distributions and held-out parameter ranges, reviewed independently before score comparison.

