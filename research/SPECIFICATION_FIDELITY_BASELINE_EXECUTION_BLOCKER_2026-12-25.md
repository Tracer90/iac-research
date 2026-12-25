# Specification Fidelity A/B — Baseline Execution Blocker

**Date:** 2026-12-25  
**Status:** BLOCKED — no paired A/B outputs collected.

## What was inspected

- The reproducibility workflow is `.github/workflows/iac-reproducibility.yml`.
- The Cognitive Filter runtime is packaged in `axis_of_transition/iac_core_v8.zip`; the tests expect it to be extracted to the generated, untracked path `.audit/extracted`.
- `tests/test_cognitive_filter_regression.py` imports `skills` from that extracted package and tests only a small set of runtime contracts.
- `tests/benchmark_cognitive_filter.py` is a repeated-call smoke/latency benchmark, not an external factual-accuracy or Specification Fidelity benchmark.
- The workflow itself applies an isolated patch to the extracted package and rebuilds an archive; it has `contents: write` permission. It is therefore not a neutral, read-only way to run the requested A/B protocol.
- The current assistant tool environment can inspect repository files and metadata but does not expose a safe command-execution action for running the repository's Python tests or dispatching a workflow with controlled inputs.

## Deterministic conclusion

The actual packaged baseline exists in the repository, but its runtime has **not** been executed in this session. The 16-case paired A/B experiment remains **NOT RUN**. Do not substitute the synthetic signal-logistics policies, ordinary assistant responses, or the smoke benchmark for condition A.

## Minimum next executable path

1. Obtain the exact branch commit and verify the archive hash.
2. In an isolated checkout/container, extract `axis_of_transition/iac_core_v8.zip` to `.audit/extracted` without modifying the archive.
3. Run the existing regression tests first; record Python version, command, stdout/stderr, and exit code.
4. Implement a read-only runner for the 16 frozen Specification Fidelity cases that calls the real baseline for A and the same runtime plus the predeclared fidelity checklist for B. Freeze case data, prompts, scoring key, resource limits, and hashes before execution.
5. Save all 32 raw outputs before scoring; score paired outputs against the hidden key; report per-case disagreements and false alarms. If B cannot be applied without changing other variables, record that as a design blocker.

## Evidence boundary

This note records repository inspection and an execution limitation, not a test result. It makes no claim that either condition is better. The default branch remains untouched; PR #27 remains draft and unmerged.
