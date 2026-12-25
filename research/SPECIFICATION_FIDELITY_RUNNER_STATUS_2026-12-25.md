# Specification Fidelity Runner — Status and Next Gate

**Date:** 2026-12-25  
**Status:** runner scaffold added; experiment remains BLOCKED / NOT RUN.

## What changed
- Added `tests/specification_fidelity_runner.py`, a standard-library paired runner.
- It passes the same case payload to each configured adapter, captures raw JSON outputs and elapsed time, hashes cases and outputs, and does not load or score labels.
- It uses opaque condition IDs in the result directory and writes the condition key to a separate path supplied by the operator.
- The runner now uses a recorded, reproducible seed to randomize case order and condition order within each case pair, interleaving A/B calls to reduce simple order/time confounds. This is schedule randomization, not proof of adapter equivalence.
- It refuses to overwrite an existing result directory or condition-key file.

## What this does not prove
- No adapter was executed and no output was collected in this commit.
- The script does not implement the Cognitive Filter, the fidelity checklist, or condition B. It does not prove adapters are behaviorally comparable.
- The existing protocol file contains 16 case descriptions and scoring guidance, but a description table is not the same as a complete frozen case fixture with exact source inputs, expected labels, and scoring rationale.
- The original protocol is an A/B pilot. The A/B/C integration design in `EXTERNAL_ARCHITECTURE_TRANSFER_MATRIX_2026-12-25.md` is a later proposal and must not silently replace the A/B pilot.

## Required before any run
1. Create a frozen case JSONL with exact inputs and stable case IDs, and a separate held-out labels JSONL. Hash both before execution; do not put labels in adapter input. Freeze the runner seed and preserve the recorded schedule.
2. Build and inspect two explicit adapters: A calls the unmodified packaged Cognitive Filter; B applies only the predeclared fidelity checklist while keeping the runtime, source material, tools, context, and resource limits fixed. If that cannot be isolated, stop.
3. Verify the archive hash and Python version, extract the package read-only, run existing regression tests, and record commands/stdout/stderr/exit codes.
4. Run paired cases in randomized order if the adapters support a shared seed/order manifest; preserve raw outputs before scoring.
5. Keep the condition key private until blind scoring is complete. Record any adapter errors as failures, not missing data silently dropped.
6. Have the human reviewer score outputs against the frozen rubric, then reveal condition labels and report paired case-level outcomes.

## Next decision
Do not add external architectures to runtime yet. First make the A/B pilot executable with the real package. If the real baseline has no stable callable interface or B changes other variables, document the blocker rather than creating a simulated positive result.
