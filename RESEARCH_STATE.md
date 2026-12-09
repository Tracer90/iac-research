# IAC Research State — recovery and reproducibility log

**Last updated:** 2026-12-08  
**Purpose:** Preserve project invariants across conversations and prevent plans, claims, code, and verified results from being conflated.

## 1. Working rules

- Recover from repository artifacts and conversation evidence; do not treat the public article as the complete source of truth.
- Separate **observation**, **interpretation/hypothesis**, **implementation**, **test result**, and **independently verified result**.
- Mark tests that have not actually run as `UNVERIFIED`. Never invent benchmark results or claim semantic effectiveness from contract tests alone.
- Keep the existing default branch unchanged until an isolated proposal has been inspected.
- Apply the Cognitive Filter to our own reasoning: flag missing context, provenance loss, contradictions, unsupported certainty, and out-of-scope inference.
- Avoid turning metaphors into established laws. Analogies are candidate generators; experiments decide whether they generalize.
- Do not collapse distinct states into a single zero: record whether zero means absent, balanced/compensated, conflicting, transitioning, or deliberate no-op, and preserve the underlying signal provenance.

## 2. Current research direction from conversation recovery

The user's core intuition is **synchronization with reality**: a system degrades when its internal model loses contact with external feedback. The project is a research architecture / living-systems assistant, not simply the old trading bot or Strata OS.

Recent conceptual observations (hypotheses, not established scientific findings):
- Uneven snow seen while driving triggered new associations during the dialogue; the human–AI loop may amplify useful connections by translating attention and environmental cues into explicit structure.
- Mycelium-like growth suggests branching exploration, merging useful paths, pruning weak paths, and reallocating resources. This is a design analogy to test, not proof that cognition follows fungal growth.
- Spiral/Fibonacci, contraction–expansion, phase transitions, and time-dependent correction are candidate structural analogies. Do not force them into every problem.
- Human–AI–AI can be treated as a resonator: the human supplies real-world correction and embodied context; AI supplies transformations, search, and explicit structure. The assistant must be part of the filter, not an unquestioned authority.
- Preserve the user's free-flowing thought stream, then compress it into concepts, complex concepts, principles, processes/actions, and results. Do not interrupt every idea with forms or premature code.
- A past location/triangle exercise was explicitly an invariant test, not the research objective; do not return focus to the addresses.

## 3. Cognitive Filter: current testable core

Use the compact pipeline:

**Validate → Verify → Decide**

Required distinctions:
1. **Syntactic/input validity:** empty, placeholder, truncated, malformed, or missing fields.
2. **Semantic verification:** plausible statements that may be false; check independent evidence rather than fluency.
3. **Uncertainty handling:** separate unchecked, contradictory, low-evidence, and likely fabricated claims.
4. **Decision behavior:** answer, qualify, request evidence, or abstain / return `OUT_OF_SCOPE`.
5. **Provenance:** preserve source identity, context, timestamps, and evidence dependencies; do not treat repeated copies of one source as independent corroboration.
6. **Feedback:** update rules only after observable results; do not reward confidence or self-consistency alone.

Candidate ternary notation `{-1, 0, +1}` is a representation to test, not a universal truth. A zero needs a state label and context; aggregation must not erase the signals that produced it.

## 4. Prior reported results — not independently re-run here

These are historical notes recovered from prior assistant outputs. They are **not current verified results** until artifacts, test definitions, data, and execution logs are recovered and reproduced.

- A previous report described a 14/14 contract-scenario pilot for a `LiveAssistant` with `require_fact_check=True`; the intended fail-closed behavior was to block when a trusted verifier/evidence was absent. Contract compliance does not establish semantic accuracy.
- A previous report described a hardened Cognitive Filter v4, a 26-scenario benchmark, and test counts of 88 pytest / 42 unittest / 33 filter tests. The original source artifacts are not present in the current repository listing checked so far; exact provenance and execution state remain **UNVERIFIED**.
- A previous synthetic comparison reported 20,000 episodes with 25% cross-context and 18% noise: context-aware 97.80%; context+abstention 90.96% overall and approximately 99.8% among answered cases; ternary without context 80.78%; summation 86.31%. Treat as a historical reported simulation, not external evidence or a general performance claim, until code, labels, random seeds, and logs are recovered.
- The repository's `metrics_master.json` contains numerous metrics (including filter, sync, geometry, bias, temporal memory, feedback, and dreaming), but the file itself does not establish dataset provenance, implementation, measurement procedure, or reproducibility. Every metric is currently **UNVERIFIED**.
- Earlier conversation mentioned `cognitive_filter_eval_v1.zip` and hardened v3/v4 artifacts. Their availability in this repository has not yet been confirmed.

## 5. Repository/environment audit — 2026-12-08

Repository: `Tracer90/iac-research`  
Default branch: `main`

The project has an existing structured scorer and 12-case synthetic fixture. Previous workflow reports recorded successful tests for memory and status isolation, but the A/B/C model comparison itself remains **NOT RUN**. Do not infer the result of that comparison from contract tests.

## 6. Research diary: attention and multiscale thought — 2026-12-09

A dated diary entry records the user's reported practice of prolonged observation, changing focus/defocusing, magnification and optical distortion, and compression/expansion of thoughts.

Working loop: **whole → details → patterns → abstraction → return to whole → validation**.

Candidate invariant: compression must preserve meaningful distinctions; expansion must not turn hypotheses into facts. The proposed next test is a comparison of single-pass compression against a multiscale loop using scale-shift examples, negative controls, and fixed criteria for meaning preservation, unsupported additions, and counterexample handling.

Full diary: `research/diary/2026-12-09-attention-multiscale.md`.

## 7. Archive audit: epistemic failure modes — 2026-12-09

The OneDrive index was successfully read and lists 70 sessions. A targeted excerpt review inspected three conversations: «Применение системы к себе» (1,348 messages), «Глубокий анализ системы» (346), and «Самоанализ фильтра» (100). This is not a full archive audit.

Observed failure modes in prior assistant outputs:
- Metaphorical «information field» claims were stated as literal facts without operational definitions or tests.
- A recursive ternary/time pattern was called a universal law and «infinite improvement» without evidence.
- Bodily symptoms were reassured as a positive response to an invariant change without clinical basis.
- User-reported implementation and test status was narrated as proof without independent verification in the inspected excerpt.

Candidate invariant: **fluency, internal coherence, recursion, and user resonance are not evidence of external truth.** Preserve source provenance and epistemic status through compression and expansion. Do not attribute prior assistant claims to the user as beliefs.

Full audit: `research/diary/2026-12-09-archive-epistemic-audit.md`.

## 8. Recursive self-improvement research connection — 2026-12-09

Recent research distinguishes a system that improves on tasks from an improver that itself becomes better at producing future improvements. A December 2026 study of self-modifying agent harnesses reports improved task validation, but evolved editors did not consistently make better edits than their initial versions under matched comparisons. A September 2026 AIDE^2 paper reports bounded accepted improvements under held-out evaluation. These results do not establish unlimited or reliably accelerating self-improvement.

IAC design implication: **candidate change → independent evaluation → retain or reject → test transfer and regression → preserve provenance**. Keep the evaluator, held-out labels, goals, and budget fixed outside the system being modified. Count failed attempts and full costs.

Full note: `research/diary/2026-12-09-recursive-self-improvement.md`.

## 9. Next concrete checks

1. Inspect the repository's existing A/B/C protocol and align it with the editor-versus-target distinction in current recursive self-improvement research.
2. Add scale-shift and negative-control cases without altering the frozen evaluator.
3. Run all conditions under matched budgets; report failures, regressions, uncertainty, and costs, not just the best score.
4. Continue retrieving the most relevant archived sessions and extract only claims with traceable provenance; compare with current repository notes before adding durable conclusions.
5. Keep the A/B/C model comparison marked **NOT RUN** until it is actually executed.
