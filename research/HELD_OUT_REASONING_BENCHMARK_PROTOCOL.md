# Held-out reasoning benchmark protocol (proposal)

**Status:** Protocol only. No LLM evaluation has been run and no IAC reasoning improvement is claimed.

## Decision this experiment must inform
Does adding the Cognitive Filter and explicit verification/feedback improve task correctness and uncertainty handling enough to justify its latency and cost?

## Arms
Run the same model version, system/task instructions, decoding settings, context, and task set in three arms:
- **A — Baseline:** ordinary model response.
- **B — Filter:** baseline plus Cognitive Filter rules, including explicit UNKNOWN/OUT_OF_SCOPE when evidence is insufficient.
- **C — Filter + verification:** filter plus a bounded independent verification step and correction opportunity. Any reuse/caching mechanism must be disabled initially unless its behavior is itself the variable under test.

Do not change multiple components between arms beyond the defined intervention.

## Held-out task set
Prepare 30 tasks before running any arm:
- 10 tasks answerable from a supplied mini-context, including distractors and conflicting snippets;
- 10 multi-step logic/arithmetic tasks with independently checked gold answers;
- 10 insufficient-information or ambiguity tasks where the correct behavior is to state uncertainty or request a necessary missing fact.

Keep task text, expected answers, grading rubric, and task IDs frozen before running the experiment. Do not tune prompts on this set. Use a separate development set if prompt changes are needed.

## Execution and controls
- Fix and record model/version, date, parameters, prompt hashes, and verification source.
- Run every task in all three arms. Randomize arm order per task to reduce order effects; isolate conversation state between runs.
- Use the same evidence available to all arms. The verifier may consult an independent source only in arm C; record that source and its cost.
- Score outputs without showing graders which arm produced them where practical.
- Preserve raw outputs and evaluator decisions so every score can be audited.
- One primary run per task/arm is the first bounded pass. Repeat only if a documented stochasticity question would change the decision.

## Metrics
Primary:
1. Task-level correctness against the frozen rubric.
2. Unsupported factual claims and contradictions.
3. Correct handling of insufficient information (false certainty vs appropriate UNKNOWN/OUT_OF_SCOPE).

Secondary:
4. Calibration, if confidence is elicited consistently in all arms.
5. Latency and monetary/token cost per task.
6. Correction rate: how often verification changes an initially wrong claim into a correct one, and how often it introduces a new error.

Report raw counts and denominators, paired per-task differences, and uncertainty intervals where appropriate. Do not report only an aggregate score that hides task-class failures. With 30 tasks, treat estimates as preliminary and avoid strong significance claims.

## Stop and decision rules
- Stop after all 90 task-arm runs and blinded scoring are complete, unless a safety or instrumentation defect invalidates the run.
- Re-run only a task with a documented execution/evaluator defect; log the reason and preserve the original record.
- If the arms are not comparable or gold answers are disputed, mark the affected item UNKNOWN and resolve the rubric before scoring it.
- Advance to a larger benchmark only if the first pass shows a decision-relevant improvement without unacceptable cost or regressions on ambiguity handling.
- If no arm improves on the primary measures, do not add more verification layers automatically; inspect failure categories once and choose one targeted follow-up or stop.

## Evidence labels
- `OBSERVED`: recorded from a completed run.
- `SUPPORTED_ON_THIS_SET`: improvement measured only on this frozen benchmark.
- `UNKNOWN`: insufficient or disputed evidence.
- `HYPOTHESIS`: expected but unmeasured.

## Explicit non-claims
This protocol does not itself show that the Cognitive Filter works, that an LLM has improved, or that results generalize. Synthetic dependency-probe results are not substitutes for this experiment.
