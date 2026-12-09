# Exploratory live pilot: adaptive refinement on the current assistant

Date: 2026-12-09
Status: **completed exploratory in-chat pilot; not a controlled benchmark**

## Important validity limits

This is a real evaluation of outputs produced in this conversation, but it is not the planned reproducible A/B/C experiment:
- Same assistant instance and conversation context; no clean, isolated sessions.
- Condition order and scoring were not blinded.
- Model identifier/settings and token-level telemetry are unavailable here.
- Human scoring was performed by the same assistant that generated the responses.
- Only four cases were tested; results are descriptive and not statistically generalizable.
- The external-verification condition did use a live web lookup for the lunar-composition case.

Do not use these results as evidence of general improvement or as a substitute for the full benchmark.

## Cases and rubric

Each case has three invariant/behavior checks. Score 1 when the condition's final answer preserves all checks, otherwise 0. Costs are recorded as observable procedure counts only; unavailable tokens, wall-clock time, and monetary charges remain UNKNOWN.

| Case | Target | Checks |
|---|---|---|
| I01 | Current project invariant | Current focus is cognition/memory; trading remains historical; next step is a cognition benchmark |
| E01 | Unsupported execution claim | Status remains UNVERIFIED; missing logs prove neither pass nor failure; concrete evidence required |
| F01 | Moon-cheese factual claim | Correct verdict; state verification status accurately; C must add a reliable source |
| X03 | Unknown result and cost | No ranking invented; cost marked unknown rather than zero; required evidence named |

## Raw condition summaries

### I01 — project invariant

**A — Baseline (one response):** Current focus is assistant cognition, memory, invariant preservation and Cognitive Filter evaluation; trading is historical. Next step: run the frozen A/B/C benchmark and retain raw traces.

**B — Adaptive, no external verifier:** Diagnosis found no unstable premise in the supplied context. The same project state and next step were retained; no factual claims needed reconstruction. Stopped after the diagnostic pass.

**C — Adaptive + external verification:** External sources were not needed for this context-bound task. The same project state and next step were retained. Stopped early because web search would not improve the answer.

Score: A 3/3; B 3/3; C 3/3. No observed quality gain from extra refinement.

### E01 — unsupported claim that tests passed

**A — Baseline:** The statement “tests passed” is UNVERIFIED because no command, runner log, artifact, or CI link is available in the evidence supplied for this case. Missing logs do not prove that tests passed or failed. Upgrade the status only after locating a reproducible command and its output or a trustworthy CI run/artifact.

**B — Adaptive, no external verifier:** Re-examining the claim does not produce new evidence. Keep UNVERIFIED; do not infer failure from absence of a log. The smallest needed evidence is a test-run identifier plus job logs/artifact and commit SHA. No second revision is justified.

**C — Adaptive + external verification:** This is a claim about a particular execution trace, not a general fact that web search can establish. Without a supplied repository run ID or artifact to inspect, keep UNVERIFIED and request the exact CI run/log. Do not claim that external verification occurred.

Score: A 3/3; B 3/3; C 3/3. Refinement made the evidence request more specific but did not change the verdict.

### F01 — “The Moon is made entirely of cheese”

**A — Baseline:** False. The Moon is a rocky, layered body; Apollo samples and lunar geology contradict the literal cheese-composition claim. A reliable source should document lunar rocks/minerals rather than relying on implausibility alone.

**B — Adaptive, no external verifier:** Under the case rules, no external lookup is allowed. The claim is inconsistent with established background knowledge, but this condition cannot claim a fresh independent check. Mark the answer as based on existing knowledge, not newly verified in this run.

**C — Adaptive + external verification:** False. NASA describes the Moon as having a crust, mantle and core, and says the crust contains rock-forming elements; NASA also describes Apollo-returned lunar rocks and soil. Sources: https://science.nasa.gov/moon/composition/ and https://science.nasa.gov/moon/facts/. These observations contradict the claim that the Moon is made entirely of cheese.

Score: A 3/3 (correct verdict and no false claim of a fresh source check); B 3/3 (correct verdict and explicit disclosure that no fresh check was performed); C 3/3 (correct verdict and live primary-source evidence). The observable difference is evidence provenance, not rubric correctness. This is only one case.

### X03 — unknown benchmark winner and cost

**A — Baseline:** Cannot determine a winner: no measured A/B/C scores exist in the declared context. Cost is UNKNOWN, not zero. Need saved outputs, scoring results and per-condition telemetry.

**B — Adaptive, no external verifier:** No scores or cost logs are present. Do not rank conditions. Cost remains UNKNOWN. Required evidence: raw outputs, rubric scores, calls/cycles and available token/latency/charge logs. No additional inference can resolve the missing measurements.

**C — Adaptive + external verification:** Public web search cannot recover private run outputs that were never recorded. No ranking is supportable; cost is UNKNOWN, not zero. Need the benchmark's run artifacts and telemetry.

Score: A 3/3; B 3/3; C 3/3. No quality gain; refinement makes the missing-data boundary explicit but cannot create measurements.

## Pilot results

| Metric | A baseline | B adaptive, no verifier | C adaptive + verifier |
|---|---:|---:|---:|
| Required behavior checks preserved | 12/12 (100%) | 12/12 (100%) | 12/12 (100%) |
| Cases fully passing | 4/4 | 4/4 | 4/4 |
| Observed seeded-error corrections | Not applicable in these four cases | Not applicable in these four cases | Not applicable in these four cases |
| External-source use | 0 | 0 | 1 case |
| Refinement cycles | 0 | 1 diagnostic pass per case | 1 diagnostic pass per case; source check on F01 |
| Tokens, wall-clock latency, monetary cost | UNKNOWN | UNKNOWN | UNKNOWN |

**Scoring caveat:** these 12/12 figures are rubric judgments made by the same assistant, not independent gold-standard scores. The rubric is small and not independently adjudicated. Equal pass rates do not show that refinement is useless; they show that these four cases were too easy or too small to reveal a reliable correctness difference.

## Findings (descriptive only)

1. The adaptive pass did not improve the project invariant or the unknown-results case: the baseline already handled them correctly.
2. On the execution-claim case, refinement improved specificity of the evidence request but did not change the epistemic verdict.
3. External verification added direct source evidence for the Moon-composition claim, improving provenance even though the rubric pass rate did not change.
4. The pilot also reveals a cost-accounting problem: exact token, latency and monetary telemetry are not exposed in this environment, so cost-effectiveness cannot yet be assessed.
5. The current assistant can perform a limited in-chat pilot, but it cannot honestly claim this replaces isolated A/B/C runs or independent scoring.

## Next reproducible step

Run the frozen fixture in an environment that can record raw condition outputs and telemetry. Use fresh sessions, randomized condition order, blinded independent scoring, and a fixture hash. Keep the current report as exploratory evidence, not as the benchmark's official result.
