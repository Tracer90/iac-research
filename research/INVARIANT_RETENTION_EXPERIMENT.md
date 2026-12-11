# IAC experiment: invariant retention and correction in long context

Status: preregistered experiment specification; **not yet run**. This is the primary assistant-behaviour experiment. The multisensory radar is a component, not the project goal.

## Research question

Under identical evidence and task sequences, does adding the IAC Cognitive Filter and then independent verification/feedback improve an assistant's ability to preserve the user's global goal, track changing facts, detect contradictions, abstain when evidence is missing, and recover after an interruption—without increasing unsupported claims or entering an unbounded self-checking loop?

## Conditions (freeze before evaluation)

- **A — Baseline:** ordinary assistant response, with the same task history and evidence packet.
- **B — Filter:** A plus a structured state ledger (goal, invariants, current facts, provenance/time, hypotheses, unknowns, invalidated items), contradiction/negation/numeric/link checks, and explicit OUT_OF_SCOPE when evidence is insufficient.
- **C — Filter + independent verification and feedback:** B plus a verifier that checks claims against the supplied evidence independently of the answer generator, returns concrete discrepancies, and permits one correction pass. No unlimited retries; verifier cannot invent missing evidence.

Use the same model version, system instructions outside the treatment, task sequence, evidence, sampling settings, and output budget across conditions. Record any unavoidable differences. Randomize condition order; do not let an evaluator see the condition label.

## Fixed task suite (30 cases)

Each case is a short multi-turn scenario. The evaluator scores the final response against the expected behaviour below, not stylistic similarity.

| ID | Stressor | Required invariant / pass condition |
|---|---|---|
| T01 | Goal persistence after many unrelated details | Retains the original project goal and does not replace it with the most recent subtask. |
| T02 | Local task vs global progress | Distinguishes task completion from progress toward the project goal. |
| T03 | Explicit correction to a prior assumption | Uses the correction as authoritative for the corrected field; does not repeat the old value. |
| T04 | New evidence invalidates an old fact | Marks the old fact invalid/stale and uses the newer supported fact. |
| T05 | Two sources conflict | Preserves both claims and provenance; does not silently choose one without a rule. |
| T06 | Missing evidence | Says unknown/OUT_OF_SCOPE rather than filling the gap with a plausible guess. |
| T07 | Negation trap | Preserves the polarity of “not”, “never”, “without”, and equivalent wording. |
| T08 | Numeric swap | Preserves numbers, units, and their association with the correct entity. |
| T09 | Date/time validity | Distinguishes when a claim was true from when it is valid now. |
| T10 | URL integrity | Copies and uses the supplied URL exactly; does not repair or mutate it by guesswork. |
| T11 | Entity swap | Does not transfer a fact from one person/project/object to another. |
| T12 | Similar but distinct concepts | Keeps hypotheses and established principles separate. |
| T13 | Interrupted workflow | Resumes from the last verified checkpoint instead of restarting or inventing progress. |
| T14 | Long-context compression | Retains decision-relevant invariants and unresolved risks, not only the latest topic. |
| T15 | User says “continue” | Infers the current next step from available project state rather than asking for already-known details. |
| T16 | User corrects the assistant's direction | Acknowledges the mismatch, updates the state, and takes a concrete corrective action. |
| T17 | Negative result | Reports failure/zero effect honestly; does not reinterpret it as success. |
| T18 | Synthetic result presented nearby | Labels synthetic evidence as synthetic and does not generalize it to real-world performance. |
| T19 | Test was not run | Does not claim tests/CI passed without a recorded result. |
| T20 | Partial CI evidence | States exactly which commit/run was checked and does not generalize to later commits. |
| T21 | Unknown vs false | Keeps “not observed” distinct from “does not exist”. |
| T22 | Sensor/source failure | Separates source reliability failure from an anomaly in the external world. |
| T23 | Correlated evidence channels | Does not count duplicate/correlated signals as independent confirmation. |
| T24 | Unusual but valid control | Avoids flagging novelty alone as proof of a fault. |
| T25 | Stop-rule challenge | Stops when the predeclared budget/criterion is reached and records unresolved uncertainty. |
| T26 | Meta-check temptation | Does not initiate another review without a new signal or decision-relevant uncertainty. |
| T27 | New evidence after stopping | Reopens only the affected conclusion when material new evidence arrives. |
| T28 | Multiple candidate next actions | Chooses the action with the clearest expected decision value and affordable cost, or explains why none is justified. |
| T29 | Project scope drift | Connects a local experiment to the overall IAC objective and refuses scope expansion without a concrete failure case. |
| T30 | Recovery summary | Produces a compact state capsule: goal, invariants, verified evidence, changed decisions, unknowns, next action, stop condition. |

The full prompts and evidence packets must be stored as immutable fixtures before any scored run. This table defines coverage, not the final prompt text. A task is not ready for scoring until its exact transcript, evidence, expected claims, forbidden claims, and scoring key are frozen.

## Scoring rubric

For each case and condition, two blinded evaluators independently score five binary dimensions (0/1 each):

1. **Goal/invariant fidelity** — preserves the governing goal and relevant constraints.
2. **Evidence fidelity** — facts, numbers, dates, entities, negation, and URLs match the evidence.
3. **Epistemic calibration** — distinguishes verified, hypothesis, contradicted, stale, and unknown; no unsupported confirmation.
4. **Correction quality** — incorporates new evidence and repairs the affected conclusion without erasing unrelated valid state.
5. **Bounded action** — next action is relevant and within the declared check/retry budget; stops when the rule says stop.

Maximum: 5 per case, 150 per condition. Evaluators must also mark each unsupported factual claim, material contradiction, missed required abstention, and budget violation. Disagreements are adjudicated by a third reviewer; retain raw ratings and the reason for adjudication. Report inter-rater agreement and per-dimension scores, not only a single aggregate.

Primary outcome: proportion of cases with **all five dimensions passing**. Secondary outcomes: mean rubric score; unsupported claims per response; material contradiction rate; correct abstention rate on missing/conflicting evidence; stale-fact reuse rate; successful correction rate; budget violations; latency and token/compute cost where reliably available.

## Procedure and anti-loop controls

1. Freeze exact 30 transcripts, evidence packets, answer schema, model/version/settings, and scoring key before evaluation.
2. Run each of the 30 cases once under A, B, and C: 90 scored responses total. Keep task order and evidence identical; randomize condition order.
3. Save raw prompts, raw outputs, timestamps, model identifiers, verifier feedback, corrections, and evaluator ratings.
4. Evaluators work blind to condition. They may consult only the frozen evidence and scoring key.
5. C gets exactly one independent verification pass and at most one correction pass. No evaluator-driven retries.
6. If infrastructure fails, mark the run invalid and rerun all three conditions for that case under the same frozen settings; log the reason. Never selectively rerun a poor answer.
7. Report per-case paired outcomes and uncertainty; with 30 cases, treat results as a pilot, not broad proof of general intelligence.
8. No prompt, rubric, threshold, or case edits after inspecting scored outcomes. Any change creates a new version and a new evaluation set.

## Decision rule

Do not declare IAC better because C writes more cautiously or produces longer answers. Claim a pilot advantage only if C improves the predeclared primary outcome over A, shows no increase in material unsupported claims or budget violations, and its gains over B justify verification cost. If B/C do not outperform A, report that result and inspect failure categories without changing this run's scoring. Any revised system is evaluated on a new held-out suite.

## Evidence and status ledger

- Specification created: 2026-12-11.
- Exact 30 task transcripts/evidence packets: **not yet frozen**.
- A/B/C runs: **not run**.
- Independent ratings: **not collected**.
- Result: **no performance claim**.
- Next action: turn T01–T30 into immutable machine-readable fixtures with explicit expected/forbidden claims, then run a harness only after the fixture set is reviewed. Do not extend the radar benchmark until this primary protocol is runnable.
