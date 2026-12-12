# Research connection — recursive self-improvement and IAC evaluation

**Date:** 2026-12-09  
**Project:** Shroomy/IAC  
**Status:** Literature synthesis; design implications are hypotheses until tested in this repository.

## Why the topic matters
The Habr article «ИИ начал ускорять сам себя? У GPT-6.2 Astra уровень High по самоулучшению, а лаборатории ищут тормоз» describes AI as increasingly useful in AI research and engineering. Its central caution is important: capability to assist researchers is not the same as a demonstrated autonomous, indefinitely accelerating self-improvement loop. Treat specific model names, release details, and reported organizational metrics as claims requiring primary-source confirmation; this note focuses on the evaluation principles.

## Primary research reviewed

### 1. Waiting for Gödel: Do Self-Improving Agents Improve at Improving?
Surina, Foster, Kirsch, Hughes; arXiv:2612.06167, dated 2026-12-03.  
https://arxiv.org/abs/2612.06167

The paper distinguishes the agent that edits a system (the editor) from the system being edited (the target). Rising task scores do not by themselves establish recursive self-improvement. Its evaluation compares initial and evolved editors on the same targets under matched budgets. In its reported harness-based experiments across five models and three benchmarks, self-modification improved task validation scores, but evolved editors did not consistently make better edits than the initial editors; they did produce fewer tokens per edit. This is a useful negative result: improvement in the artifact is not necessarily improvement in the improvement process.

### 2. Recursive self-improvement of AI research agents
Srikanth et al.; arXiv:2609.26457, dated 2026-09-22.  
https://arxiv.org/abs/2609.26457

The AIDE^2 paper describes a two-loop system that modifies an AI research agent's harness and keeps changes only after benchmark evaluation. It reports seven successive accepted improvements in an eight-day run and transfer to held-out benchmarks. This is evidence for bounded, evaluated improvement in a particular system, not proof of unlimited or universal self-improvement. The study also makes the harness layer—search policy, context handling, memory, and verification—an explicit object of optimization.

### 3. Recursive self-improvement in AI: survey
ACTAVA Research, published 2026-09-30; survey/preprint landing page.  
https://www.actava.ai/research/recursive-self-improvement

The survey distinguishes answer revision, memory retention, weight updates, and modification of the improvement process. It recommends testing unseen tasks, retention of prior skills, transfer, whether the improver itself improves at equal budget, and total cost. It also warns about self-grading, drift from training on own outputs, regressions, and editing the scoreboard.

## Synthesis for Shroomy/IAC

The strongest connection is not «the system loops, therefore it evolves». It is:

**Candidate change → independent evaluation → retain or reject → test transfer and regression → preserve provenance.**

Map this to the existing IAC filter:
- **Validate:** check the proposed change, test input, and evaluation setup are well-formed.
- **Verify:** use a frozen evaluator, held-out cases, and where possible external ground truth; do not let the system being improved rewrite its own scoring rules.
- **Decide:** accept, reject, or mark inconclusive; keep rollback capability.
- **Memory:** record the version, source, timestamp, test cases, budget, outcome, regressions, and why the change was retained.
- **Synchronization with reality:** feedback must be able to falsify the system's preferred explanation, not merely reward self-consistency.

## Proposed IAC experiment (not yet run)

Compare three procedures on the same frozen set of dialogue-reasoning cases:

- **A — Single pass:** answer directly from the source material.
- **B — Structured memory:** extract claims with provenance, time, status, and dependencies, then answer.
- **C — Multiscale loop:** preserve the raw observation, compress to a core, expand candidate connections, seek counterexamples, return to the source, then answer.

Keep the rubric and labels fixed before scoring. Include both positive examples and negative controls where an attractive pattern fails under a scale or context change. Score meaning preservation, unsupported additions, correct uncertainty labels, counterexample handling, stale/conflicting information, and abstention quality. If feasible, blind the scorer to condition labels. Use identical source material and a fixed token/time budget; count all attempts, not only successful ones.

Critical distinction: this experiment tests a dialogue-processing method. It does not by itself establish model-weight self-improvement or recursive self-improvement. To claim recursion, later rounds must improve the procedure that produces improvements, not merely improve a single answer.

## Immediate application to this assistant
For each substantial research response, I should keep an internal claim ledger: source/observation, interpretation, status, alternative explanation, and next check. On compression, compare the summary with the original. On expansion, tag new connections as hypotheses. If a prior answer sounds certain but lacks evidence, downgrade it rather than inheriting its confidence. Do not claim persistent learning or improved capability from a single successful conversation.

## Open checks
1. Inspect the repository's existing A/B/C protocol and align it with the editor-vs-target distinction from the December paper.
2. Add scale-shift and negative-control cases without altering the frozen evaluator.
3. Run all conditions under matched budgets and report the full result table, including failures and regressions.
4. Verify whether the archive contains any actual source artifacts/logs behind older reported self-improvement claims; do not infer implementation from narrative alone.

No new benchmark was executed as part of this literature note; no performance gain is claimed.
