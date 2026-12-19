# Mathematical Radar — Shroomy/IAC

**Created:** 2026-12-10  
**Status:** Research plan and hypotheses; no new IAC performance result is claimed.

## Purpose

Track recent mathematical and algorithmic results that may inform Shroomy/IAC. Prioritize matrix multiplication complexity, tensor decompositions, asymmetric algorithms, composition/reuse of computations, optimization, diffusion-style iterative refinement, and methods for preserving correctness under changing inputs.

Use visualizations as a thinking aid. A visual resemblance is a source of hypotheses, not evidence that two systems share the same mechanism.

## Evidence discipline

For every research item, record separately:

1. Exact claim and mathematical object.
2. Primary source, version/date, theorem or algorithm identifier.
3. Proof/artifact status: preprint, peer reviewed, formalized scope, independent reproduction.
4. What was actually verified by IAC, including commands and artifacts.
5. Practical assumptions and limits (asymptotic vs practical performance, arithmetic model, input domain).
6. Potential transfer to IAC, explicitly labeled as a hypothesis.
7. A falsifiable experiment and results, including negative results.

Do not infer that a formalized subclaim validates an entire manuscript or adjacent claims. Do not treat repeated reporting of one source as independent corroboration.

## Topic A — Matrix multiplication and tensor decomposition

Matrix multiplication can be expressed as a bilinear map: C_ij = sum_k A_ik B_kj.

Its structure can be represented by a tensor. Decompositions of that tensor correspond to algorithms built from linear combinations, scalar multiplications, and recombination. This gives a concrete example of changing a problem's representation to reveal a different computational scheme.

The classical square-matrix algorithm has arithmetic complexity O(n^3). Strassen's algorithm uses seven scalar multiplications instead of eight for 2x2 blocks, trading additional additions/subtractions for fewer multiplications; recursive application yields an asymptotic exponent log_2(7), approximately 2.807. More advanced tensor methods improve theoretical upper bounds, but asymptotic bounds do not guarantee practical speedups at ordinary sizes.

### Claim status: reported 9/4 exponent

Recent conversation discussed a 2026 claim concerning a matrix multiplication exponent of 9/4. **Do not record exact equality omega = 9/4 as established without auditing the primary manuscript, its theorem statements, proof/formalization scope, and independent mathematical review.** Keep upper-bound claims separate from claims of an exact value. At the time this note was created, the claim's current independent-verification status has not been freshly established within this repository update.

## Topic B — Asymmetry and composition

Research question: when can an asymmetric decomposition or an uneven allocation of roles reduce the total work? Do not assume all dimensions, branches, agents, or checks should have equal cost.

Possible IAC translation (hypothesis): allocate different compute budgets to exploration, verification, compression, and recovery based on measured uncertainty and expected value. Test against a fixed-budget symmetric baseline.

## Topic C — Safe reuse of computation and memory

Research question: can IAC detect repeated deterministic subproblems and reuse results without losing correctness?

### Minimal experiment

Compare two implementations on the same frozen task set:

- **Baseline:** recompute every subproblem.
- **Reuse:** cache a result only when the full normalized input, relevant context/version, algorithm version, and validity conditions match.

Record:
- output equality against baseline;
- number of executed subproblems and cache hit rate;
- wall-clock time and memory overhead;
- stale-result use after source/context/version changes;
- behavior on malformed inputs and cache-key collisions.

Use deterministic toy problems first, then held-out multi-step reasoning tasks. Include adversarial cases where a superficially similar input must not reuse a cached result. A speedup counts only if outputs remain correct and stale reuse is prevented. No performance gain is claimed before the experiment is run.

## Topic D — Diffusion, iterative refinement, and visual models

Keep these concepts distinct:

- Physical diffusion: stochastic particle motion and redistribution.
- Diffusion generative models: learned reverse processes that transform noisy representations toward samples.
- Iterative reasoning/refinement: a broad algorithmic pattern, not necessarily a diffusion process.

Potential common research question: how does gradual updating preserve or recover useful structure under uncertainty? Similarity between these processes is only an analogy until a precise mathematical correspondence is specified.

Torus, spiral, fractal, and flow-field visualizations may help the researcher perceive cycles, connectivity, feedback, and state transitions. They do not establish that cognition, energy, or intelligence has that geometry.

## Mapping to the current IAC design

Candidate workflow:
1. Represent the task and its dependencies explicitly.
2. Decompose it into reusable subproblems.
3. Attach provenance, version, freshness, and validity conditions to each result.
4. Reuse only results whose dependencies remain valid.
5. Verify the composed output against the baseline or an independent oracle.
6. Append observations and failures to the research log; do not silently overwrite prior evidence.

Keep the ternary state {-1, 0, +1} as a representation under test, not a universal law. A numeric zero must retain a typed interpretation (e.g. absent, compensated, conflicting, transition, or no-op) and provenance.

## Next actions

1. Locate and read primary sources for the current matrix-multiplication exponent claims; record exact version and theorem scope.
2. Add citations and a claim-by-claim verification table after source inspection.
3. Implement a small deterministic subproblem-reuse benchmark separate from the packaged IAC core.
4. Add adversarial tests for invalidation, stale context, and cache-key collisions.
5. Report raw results and failures; do not promote a design hypothesis into a durable invariant until independently reviewed.

## Research diary entry — 2026-12-10

- **Observation:** Visual models of a torus, diffusion, and a spiral help the researcher reason about structure, dynamics, and accumulated change.
- **Interpretation:** These can be three distinct lenses—connectivity/structure, state evolution, and change across cycles.
- **Epistemic status:** Useful visualization and hypothesis-generation technique; not a scientific claim about the literal geometry of cognition.
- **Next check:** Convert one idea at a time into a formal model and a falsifiable experiment.

## Source audit update — 2026-12-10

### Matrix multiplication exponent claim

Primary source: [OpenAI Math preprint README, 2026-11-24](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/README.md) and its [introduction](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex).

- **Claim in manuscript:** square matrix multiplication exponent is exactly 9/4 over every field.
- **Scope matters:** the manuscript defines formal arithmetic circuits; inputs are independent variables, constants lie in the field, gates add/subtract/multiply/divide by nonzero rational functions, and outputs must satisfy formal polynomial/rational identities. This is not a claim that every practical matrix multiplication implementation runs at exponent 2.25 for ordinary matrix sizes.
- **Upper-bound cross-check:** [ECCC Report 281 by Amir Shpilka](https://eccc.weizmann.ac.il/report/2026/281/download/) gives an independent exposition of the upper bound omega <= 9/4 and explicit algorithms below 9/4 + epsilon. This independently supports the upper-bound side, not the new lower-bound side.
- **Formalization status:** OpenAI's [Lean scope document](https://github.com/openai/math/blob/main/lean/docs/107.md) states that Lean proves the square exponent 9/4 for division-free circuits computing formal polynomial identities over every field. This is machine-checked evidence for the stated formalized scope; it is not the same as an independent human-authored proof review.
- **Audit conclusion:** the exact-equality claim has a primary manuscript and a stated Lean formalization. In this audit, the upper bound has an independent exposition; an independent external verification of the lower-bound argument was not established. Keep “formalized within stated scope” separate from “independently reviewed by domain experts.” The result remains a theoretical complexity claim, not an observed practical speedup.

### Safe-reuse microbenchmark — first toy run

The benchmark and tests were added to this branch:
- `benchmarks/safe_reuse.py`
- `tests/test_safe_reuse.py`

A local execution of the benchmark logic and adversarial tests returned:

- 6 tests passed; 0 failures; 0 errors.
- 1,200 task calls in both variants.
- Baseline recomputations: 1,200.
- Reuse computations: 2; cache hits: 1,198; cache entries: 2.
- Output equality: true.
- Count reduction: 99.83%.
- One local timing sample: baseline 0.002824 s; reuse 0.000737 s (second run after the context-value cache-key guard was added).

**Important limitation:** this is a tiny deterministic toy function with only two distinct inputs repeated many times. It demonstrates the cache contract and invalidation tests, not an improvement to IAC reasoning or an expected production speedup. Timing is a single noisy sample and must not be generalized. The test logic was executed locally in the analysis environment; the repository files were committed to the branch, but this update does not claim that GitHub Actions or a checkout-based test run has executed them.

The cache key includes the exact immutable input, the actual context value, context version, and algorithm version. Tests cover context-value changes even when a caller mistakenly fails to bump the context version, algorithm-version changes, near-matching inputs, and input-order changes.

### Next falsifiable step

Scale the workload to many distinct tasks with controlled repetition rates (0%, 25%, 50%, 90%), measure repeated runs and medians, include memory overhead and invalidation cases, and verify exact output equivalence. Then test a small dependency-DAG workload. Only after that should the method be tested on held-out IAC tasks with an independent oracle.

## Controlled safe-reuse sweep — 2026-12-10

Added `benchmarks/reuse_sweep.py` and `tests/test_reuse_sweep.py` to test controlled repeat rates and a small dependency-DAG invalidation case.

### Local results (synthetic deterministic workload)

Run configuration: 2,000 calls per repeat-rate condition; 7 timing repetitions; report median wall time. Outputs were exactly equal to baseline in all four conditions.

| Requested repeated-call share | Baseline executions | Reuse executions | Cache hits | Execution reduction | Baseline median | Reuse median |
|---:|---:|---:|---:|---:|---:|---:|
| 0% | 2,000 | 2,000 | 0 | 0% | 3.977 ms | 5.578 ms |
| 25% | 2,000 | 1,500 | 500 | 25% | 3.801 ms | 3.760 ms |
| 50% | 2,000 | 1,000 | 1,000 | 50% | 3.505 ms | 2.512 ms |
| 90% | 2,000 | 200 | 1,800 | 90% | 3.516 ms | 1.112 ms |

These timing values are one local run and are environment-sensitive. At 0% repetition, reuse was slower in this sample, consistent with cache lookup/management overhead when there is no repeated work. The shallow cache-size estimate is emitted by the benchmark but excludes recursively referenced object storage and allocator overhead, so it is not a full memory measurement.

### Dependency invalidation check

A toy dependency graph computes `source -> doubled value -> derived value`. Changing source 10 to 11 changed output from (20, 23) to (22, 25); the downstream result was not reused. This validates only the explicitly coded key/dependency scheme, not arbitrary graph mutation or distributed cache invalidation.

### Test status and limitations

- 4 tests passed locally, 0 failures/errors.
- Tests cover controlled hit counts, changed-source invalidation, near-match rejection, and context/algorithm version separation.
- These files were executed locally in the working environment. No GitHub Actions run or checkout-based CI result is claimed.
- The generator's requested repeat share describes the construction of this synthetic workload, not real-world IAC task statistics.
- This remains a deterministic toy microbenchmark. It does not show that caching natural-language reasoning steps is safe, that semantic equivalence can be recognized reliably, or that IAC reasoning quality improves.

### Next experiment

Before applying this to reasoning, test dependency invalidation with multi-level DAGs, mutation of intermediate nodes, missing/unknown provenance, and explicit cache-key collision attempts. Then use held-out tasks with a separate oracle and report correctness regressions as well as compute/time savings.

## Follow-up: multi-level DAG and provenance fail-closed — 2026-12-10

Added a three-node deterministic dependency chain and two more tests in `benchmarks/reuse_sweep.py` / `tests/test_reuse_sweep.py`.

### Latest local sweep

I reran the benchmark source in a local working directory and ran the six tests against a local reconstruction of the current branch source. All 6 tests passed. This is not a GitHub Actions run or a checkout of the remote repository.

| Repeated-call share | Baseline executions | Reuse executions | Hits | Reduction | Baseline median | Reuse median | Approx. shallow cache size |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0% | 2,000 | 2,000 | 0 | 0% | 3.617 ms | 4.457 ms | 273,808 bytes |
| 25% | 2,000 | 1,500 | 500 | 25% | 3.347 ms | 3.381 ms | 223,808 bytes |
| 50% | 2,000 | 1,000 | 1,000 | 50% | 3.429 ms | 2.537 ms | 136,952 bytes |
| 90% | 2,000 | 200 | 1,800 | 90% | 3.419 ms | 0.908 ms | 29,304 bytes |

The numbers differ from the prior sample, as expected for timing measurements. The latest values replace the earlier sample as the most recent local run; do not treat either sample as a stable performance guarantee. Shallow cache size is only a rough lower-bound-style estimate and excludes recursively referenced tuple elements and allocator overhead.

### Multi-level invalidation

The chain is A = source × 2, B = A + 3, C = B × 5.

- Source 10 → (20, 23, 115).
- Source changed to 11 with a new source version → (22, 25, 125).
- Intermediate B explicitly changed to 999 → (22, 999, 4995); C is recomputed from the changed B.
- When source provenance is unknown, the toy implementation bypasses cache reads and writes for the chain and recomputes all three nodes.

All assertions passed. This only tests the specific deterministic implementation. It does not prove correctness for arbitrary dependency graphs, concurrency, external side effects, or semantic/natural-language results.

### Updated interpretation

Evidence supports a narrow invariant for pure deterministic computations: **reuse is safe only when the cache key captures every input that can affect the result, and downstream results are tied to the actual dependency values or fingerprints.** Unknown provenance should fail closed (recompute rather than reuse). This is a candidate engineering rule, not yet a universal invariant for IAC; the difficult open problem is correctly identifying the complete dependency set in real reasoning.

### Next test

Add randomized DAGs with independent branches, mutate one source at a time, compare cached evaluation with a full topological recomputation, and inject missing dependency metadata. Use a fixed random seed and thousands of cases. If any mismatch appears, preserve it as a regression test before changing the implementation.

## Seeded randomized DAG stress test — 2026-12-10

Added `randomized_dag_stress(seed=20261210, cases=1000)` and a test. It generates acyclic graphs with 8–24 total nodes, three source inputs, and add/subtract/multiply operations. For each graph it compares full recomputation with cached evaluation on the original inputs, after mutating one source input, and with provenance marked unknown (which disables cache use).

### Result

- 1,000 generated DAG cases.
- 12,465 cache hits across the run.
- 51,505 node computations counted across baseline, cache-miss, and unknown-provenance paths.
- No output mismatches in the local execution.
- Fixed seed: 20261210, so this test is repeatable.

The randomized stress function was executed locally from a reconstructed copy of the branch source. It is not a remote CI result. The graph generator is intentionally small and pure: no concurrency, side effects, external data, or semantic/natural-language operations are modeled.

### Interpretation

This supports the narrow claim that, for this tested pure-DAG model, a cache keyed by node identity, operation/version, and actual parent values can match full recomputation across generated graphs and source mutations. Unknown provenance is handled conservatively by bypassing cache access. It does **not** solve how to discover all dependencies in an LLM's reasoning trace, whether two language subproblems are truly equivalent, or whether cached intermediate reasoning remains valid under a changed prompt or world state.

The next meaningful step is a deliberately adversarial test of dependency metadata omissions and collisions, followed by held-out IAC tasks with an independent answer oracle. Do not deploy this toy cache in the reasoning path based on these results alone.

## Adversarial cache-metadata checks — 2026-12-10

Added a deliberately faulty-cache experiment to `benchmarks/reuse_sweep.py` and a regression test in `tests/test_reuse_sweep.py`.

- **Omitted dependency:** the true function is `f(x, y) = 10x + y`, but a faulty cache key includes only `x`. Reusing the result for `(x=2, y=1)` at `(x=2, y=9)` returns 21 instead of 29; the check flags stale reuse.
- **Lossy-key collision:** the faulty key is `x + y`, so `(1, 2)` and `(2, 1)` collide even though the function is order-sensitive. The check detects the wrong reused result.
- **Control:** exact tuple keys distinguish `(1, 2)` and `(2, 1)` and return the correct result.

This is a designed counterexample, not a realistic estimate of collision frequency. Its value is that it demonstrates a necessary condition: correct cache machinery cannot compensate for omitted dependencies or a non-injective key representation. The experiment is committed to the research branch; execution status must be reported separately from commit status.

### Adversarial experiment execution status

The adversarial counterexample logic was executed directly in the local Python analysis environment:

- Omitted dependency: stale value 21 versus expected value 29 — detected.
- Lossy key collision: reused value 12 versus expected value 21 — detected.
- Exact-tuple-key control: correct value — confirmed.

This validates the small counterexample arithmetic, not the complete repository test suite. An attempt to retrieve the branch files into a shell for a checkout-style local test was blocked by unavailable DNS/network access; that attempt ran **zero tests** and is not a passing test result. GitHub Actions reported a successful `Memory architecture prototype` workflow on the current head, but its visible steps are memory-contract compilation/contracts and evidence-fixture validation; it does not establish that `tests/test_reuse_sweep.py` ran. Do not claim that the adversarial repository test passed until a workflow or local run explicitly executes it.

## Expanded adversarial metadata sweep — 2026-12-10

Added `adversarial_metadata_sweep(cases=1000)` and `test_adversarial_metadata_sweep_1000_cases` to the research branch.

The sweep was independently reconstructed and executed as a small Python snippet in the local container (not as a full checkout or full unittest run):

- Cases: 1,000.
- Cache key intentionally omits `y`: stale result detected in 1,000/1,000 constructed cases.
- Lossy commutative sum key applied to order-sensitive inputs: 968 collisions, 968 incorrect reuse cases.
- Exact tuple-key control: 0 mismatches in the constructed sweep.

These rates are properties of the deliberately adversarial test generator, not estimates of real-world cache failure probability. The control demonstrates the tested input representation is adequate for these toy inputs only; it does not prove general cache correctness.

### Evidence status

- Code and regression tests are committed to the research branch.
- The 1,000-case arithmetic sweep passed in the local container using a reconstructed snippet.
- The repository's full `tests/test_reuse_sweep.py` suite has not yet been executed against a direct checkout, and no CI run has been confirmed to execute this test file. Keep this limitation explicit.
- PR #18 remains open and unmerged; `main` remains unchanged by these branch commits.

### Next experiment

Add dependency-metadata fault injection to small DAGs: randomly hide one real parent edge, then compare cached evaluation with full recomputation after mutating that parent. Track false reuse, detection rate, and fail-closed behavior. This moves from scalar counterexamples toward the graph dependency model, while still remaining separate from claims about semantic reasoning.

## DAG edge-omission sweep — 2026-12-10

Added `dependency_edge_omission_sweep(cases=1000)` and a regression test. The toy DAG is A=2x, B=A+y, C=3B. The deliberately faulty B cache key contains A but omits y; the comparison recomputes C from the current inputs.

Local reconstructed Python execution produced:

- 1,000 generated cases.
- 958 stale outputs from the faulty cache.
- 958/958 of those mismatches detected by comparison with full recomputation.
- 1,000/1,000 correct outputs when recomputing under the fail-closed policy.

An initial test assumption that every generated case must be stale failed: some distinct cases happened to produce a cached value equal to the current expected value. This was a useful correction signal. The pass condition now requires a nonzero set of stale cases, detection of every observed mismatch, and correct fail-closed outputs for all cases; it does not incorrectly demand that every case fail. The branch regression test was updated accordingly.

**Execution caveat:** these counts were reproduced with a local Python snippet using the same simple arithmetic, not by running the complete repository test module. The full suite remains unverified in a direct checkout/CI. Do not treat this synthetic test as evidence of real-world semantic-reasoning accuracy.

## Depth sweep for dependency-omission faults — 2026-12-10

Added `benchmarks/dependency_omission_depth.py` and `tests/test_dependency_omission_depth.py`.

### Design
- A pure arithmetic chain starts with (x+y); each subsequent level adds (x).
- The deliberately faulty cache key includes (x) and depth but omits (y).
- Prime the cache with ((x,y)), then change (y) while holding (x) fixed.
- Compare faulty reuse with an independent full recomputation.
- Use recomputation as the fail-closed control when dependency completeness is unknown.
- Sweep depths 1, 2, 4, 8, and 16, with 200 deterministic cases at each depth.

### Local execution
The exact source files were written to a temporary local directory and executed there with Python's standard-library unittest runner:
- 3 tests passed.
- 1,000/1,000 constructed stale-reuse cases were detected across all five depths.
- 1,000/1,000 fail-closed outputs matched the reference recomputation.
- Detection was 100% in this deliberately constructed setup.

### Interpretation and limits
This result is expected by construction: (y) is guaranteed to affect the output and is deliberately omitted from the cache key. The sweep checks that the regression harness remains sensitive across multiple graph depths; it does **not** estimate real-world failure probability, validate automatic dependency discovery, or demonstrate improved LLM/IAC reasoning. The repository test module has been committed but has not yet been executed by GitHub Actions or a direct checkout in this run. Keep local temporary-directory test results distinct from CI status.

Next: test less-controlled DAGs where dependency edges are hidden at randomly selected internal nodes, include inputs that occasionally mask errors, and separately measure stale reuse, detectable mismatches, false negatives, and fail-closed correctness. Only after that should the experiment move to held-out IAC tasks with independent answer oracles.

## Seeded randomized hidden-edge sweep — 2026-12-10

Added `benchmarks/randomized_edge_faults.py` and `tests/test_randomized_edge_faults.py`. This expands the depth sweep to varied DAG shapes and deliberately includes cases where a changed dependency is mathematically masked.

- Seed: `20261210`; cases: 1,000; graph sizes: 5–20 nodes.
- In each case, a selected internal node has a cache key that deliberately omits one real parent input.
- The changed input is held out of the faulty key; downstream nodes use exact parent values.
- The node operation is addition or multiplication. For a subset of multiplication cases, the other parent is zero, so the omitted input does not affect that node's output.
- The full recomputation is used as the independent oracle; unknown dependency completeness uses fail-closed recomputation.

### Local execution
Executed the exact source files in a temporary local directory with Python's standard-library unittest runner:
- 4 tests passed across the two newly added experiments.
- 1,000/1,000 target cache hits occurred by construction.
- 869 cases produced wrong reused output; full recomputation detected all 869/869.
- 131/1,000 cache hits were mathematically masked and did not change the output.
- 1,000/1,000 fail-closed outputs matched full recomputation.

### What changed in the interpretation
This demonstrates why a cache hit is not itself an error: some incomplete keys produce no output change for a particular input. Conversely, observing no output mismatch on one case does not prove that the dependency metadata is complete. Detection is 100% only among wrong outputs in this deliberately constructed generator; it is not evidence that an oracle can detect all errors in natural-language reasoning.

### Execution boundary
The local unittest command ran the two newly authored experiment test modules in a temporary directory, not the complete GitHub repository checkout. The new files and research note are committed to the branch; no GitHub Actions run or CI status has been confirmed for the latest head. Keep that distinction explicit.

Next research step: compare multiple cache policies under the same randomized cases (exact dependency key, intentionally incomplete key, and fail-closed recomputation), then design a small held-out set of IAC tasks with independent expected answers and explicit scoring for stale reuse, unnecessary recomputation, and answer correctness.

## Direct policy comparison on identical seeded DAGs — 2026-12-10

Added `benchmarks/cache_policy_comparison.py` and `tests/test_cache_policy_comparison.py`. All three policies see the same 1,000 generated graphs, each evaluated first at original inputs and then after a source mutation. The reference answer is full recomputation of the changed inputs.

### Local execution
Executed the exact authored benchmark and test source in the local Python analysis environment:
- 2 new unit tests passed.
- Total work under full recomputation for both passes: 19,398 node executions.
- **Exact dependency-value key:** 13,415 executions + 5,983 cache hits = 19,398 accounted operations; 0 wrong final outputs.
- **Faulty key deliberately omitting one parent:** 11,396 executions + 8,002 cache hits = 19,398 accounted operations; 962/1,000 target-node reuses changed the target result incorrectly, 38 were masked at the target, and 418 cases produced a wrong final output.
- **Fail-closed recomputation:** 19,398 executions, 0 cache hits, 0 wrong final outputs.

The numbers are properties of the seeded synthetic generator. The faulty policy's 418 final-output errors are fewer than its 962 wrong target-node reuses because downstream arithmetic sometimes masks the changed intermediate. That is precisely why intermediate validity and final-answer correctness must be measured separately.

### Interpretation
On this pure deterministic graph, exact dependency-value keys save 5,983 executions (about 30.8%) versus full recomputation without changing outputs. The deliberately faulty policy saves more work but corrupts outputs in 418 cases. Fail-closed is the correctness control with no reuse. This is a useful implementation-level comparison, not a claim about natural-language subproblem equivalence, real-world failure rates, or LLM reasoning gains.

### Evidence boundary
The two new tests passed when the exact authored source was executed locally. This was not a direct checkout of the complete repository and does not verify the full suite. No GitHub Actions run has yet been confirmed for the current PR head.

## Test execution wiring — 2026-12-10

Updated `.github/workflows/memory-architecture.yml` to add a dedicated `cache-reuse-experiments` job. It explicitly runs the five focused suites: safe reuse, reuse sweep, dependency omission depth, randomized hidden edges, and cache policy comparison. Added those test paths to both pull-request and push path filters so test-only edits can trigger validation.

This corrects an evidence gap: previously, the existing workflow's benchmark path filter could trigger a workflow that only ran memory-contract tests, leaving the cache-reuse regression tests unexecuted. The workflow file has been committed to the research branch, but the latest head still has no observed GitHub Actions run in this session. Treat the wiring as committed, not yet CI-verified.

## CI confirmation and provenance-completeness gate — 2026-12-10

### CI evidence correction

GitHub Actions run [48557389436](https://github.com/Tracer90/iac-research/actions/runs/48557389436) completed successfully on head `db4e77926ff92cd0184f81c1d543f390b5cbbf60`. The `cache-reuse-experiments` job explicitly completed all five cache-reuse test steps successfully, including the policy comparison. This supersedes earlier entries above saying that no current-head CI run had been observed. The workflow run confirms the tests then present; it does not cover the new provenance-completeness gate added below.

### New experiment: provenance completeness is a separate trust boundary

Added `benchmarks/provenance_completeness_gate.py` and `tests/test_provenance_completeness_gate.py`.

The test uses the deterministic function `f(x,y)=10x+y`. It distinguishes four provenance statuses: `VERIFIED_COMPLETE`, `UNKNOWN`, `INCOMPLETE`, and `UNVERIFIED_CLAIM`. For unknown/incomplete states, the conservative policy recomputes rather than reusing a result based on a partial key. For verified-complete state, an identical input may safely reuse its result. An explicit adversarial control falsely labels an x-only dependency declaration as complete; the gate then reuses a stale result. This is intentional: a gate cannot compensate for a false completeness certificate.

**Hypothesis under test:** fail-closed reuse gating protects against unknown or explicitly incomplete provenance, provided the completeness certificate itself is trustworthy.

**Not established:** automatic dependency discovery, reliability of a real completeness verifier, semantic equivalence of language tasks, or IAC reasoning improvement. The test is a boundary-condition demonstration over arithmetic only.

### Current test status

The existing CI run above is confirmed green for the five cache-reuse suites. The provenance-gate test was added after that run and is not yet covered by that result; the workflow was updated to include it and must run on the next branch event before claiming CI validation for this experiment.

### Provenance-gate CI follow-up — 2026-12-10

The first CI attempt on the new gate failed with an `UnboundLocalError`: the sweep referenced `status` before entering its loop. This was fixed in commit `89961ca293a2920242fe1ae18865eacb692dd135`. The follow-up GitHub Actions run [48562422111](https://github.com/Tracer90/iac-research/actions/runs/48562422111) completed successfully; both `cache-reuse-experiments` and `memory-contracts` jobs passed, including the provenance-gate tests. This is CI evidence for the code at that commit. The false-attestation case intentionally remains a failing correctness example for the unsafe assumption, while the test suite itself passes by asserting that limitation.

## Mathematical transfer probe — 2026-12-17

Added a small deterministic rule-based probe to connect three mechanisms to IAC:
- preserve the exact scope of a mathematical theorem;
- distinguish evidence-supported correction from unsupported updates;
- treat verified counterexamples differently from unverified anomalies;
- mark cross-domain transfer as conditional rather than established.

Artifacts:
- [Probe script](tests/iac_math_transfer_probe.py)
- [Probe report](IAC_MATHEMATICAL_TRANSFER_PROBE_REPORT.md)

### First local result

- 12 hand-authored cases.
- Rule prototype matched the authored labels: 12/12.
- Deliberately weak keyword baseline accepted unsupported or overbroad claims in 5 cases.

**Interpretation limit:** the cases and labels were authored together and the rule encodes assumptions similar to the labels. This is a sanity check of the toy implementation, not an LLM benchmark, independent evaluation, or evidence that the full Cognitive Filter improves reasoning. The next step is independent review and a frozen, blinded held-out set; do not expand the rules based on this result alone.


## Research direction update — 2026-12-18: matrices as the formal core, philosophy as the hypothesis horizon

**Status:** research direction / proposed framework. No new empirical result is claimed.

The current conversation clarified the intended relationship between mathematical and philosophical work: matrices and related structures are a primary formal workstream; broad philosophical abstractions are not a substitute for mathematics, but a source of questions, candidate invariants, and cross-domain hypotheses.

### Working principle

A system change should be analyzed by separating:
1. what remains invariant;
2. what changes in the elements or their internal state;
3. what changes in relations among elements;
4. what changes in the system's context and observer/measurement frame.

Do not reduce every change to relations alone. The state of an element can change while its external relations remain approximately fixed. Conversely, relations can change while component properties remain fixed. Some cases involve both.

### Matrix research ladder

1. **Representation:** vectors, matrices, adjacency/dependency matrices, transition matrices, and typed zero values. Ask what information is preserved or discarded by each representation.
2. **Linear structure:** rank, null space, basis changes, eigenvalues/eigenvectors, invariant subspaces, and low-rank approximation. Ask which patterns persist under transformations and which are artifacts of representation.
3. **Composition and order:** matrix products, non-commutativity, operator composition, and state transitions. Test when order changes outcomes and when a cycle returns to the same state versus a changed state.
4. **Beyond linear matrices:** tensors, multilinear maps, graph operators, nonlinear state updates, and time-varying operators. Use these when a simple matrix cannot faithfully encode higher-order or context-dependent relations.
5. **Algorithmic transfer:** connect formal properties to IAC only through explicit mappings, bounded experiments, and counterexamples. A mathematical analogy is not implementation evidence.

### Philosophy-to-mathematics protocol

For each broad idea (e.g. change and persistence, whole/part, opposition, zero/transition, observer/context, cycle/spiral):
- state the idea in plain language;
- identify a candidate mathematical object or transformation;
- specify what the representation cannot express;
- derive a discriminating prediction or counterexample;
- test it on a simple known system before proposing a cognitive/IAC application;
- preserve negative results and distinguish formal truth from empirical transfer.

### Candidate hypothesis: thought as relational reconfiguration

A possible research lens is that new thought content can sometimes arise when the relations, weights, or contextual roles among existing representations change, even if the represented elements themselves are familiar. This is a hypothesis, not a universal account of cognition. It must be compared against alternatives such as genuinely new input, changed internal state, retrieval, noise, and post-hoc interpretation.

### First bounded study

Compare three representations of one small system:
- a vector of element states;
- a matrix of pairwise relations or transitions;
- a graph/tensor representation when pairwise relations are insufficient.

For each, record what can be reconstructed, what is lost, how the representation changes under a basis/label change, and whether predicted transitions match a simple reference process. Do not start with subjective cognition data; establish the formal distinctions first.

### Stop rule

Do not restart general debates already covered in prior cycles. Continue only when the new pass yields a formal distinction, a testable prediction, a counterexample, or an evidence-backed correction. Keep the spiral metaphor as a navigation aid, not as proof that all systems share one law.
