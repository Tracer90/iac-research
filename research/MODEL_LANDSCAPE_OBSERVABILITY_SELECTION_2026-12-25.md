# IAC Research Note — Model Plurality, Observability, and Predictive Selection

**Date:** 2026-12-25  
**Status:** conceptual transfer / research hypothesis; not a physics result and not an experiment.

## Source
- User-supplied structured summary of Alexey Semikhatov interview, “Можно ли доказать существование других миров?”: https://www.youtube.com/watch?v=4ejuz0rzpDo
- String landscape review: Iosif Bena and Mariana Graña, *String cosmology and the landscape* (2017), https://doi.org/10.1016/j.crhy.2017.04.001
- Stanford Encyclopedia of Philosophy, *Many-Worlds Interpretation of Quantum Mechanics*: https://plato.stanford.edu/entries/qm-manyworlds/
- Vaidman, *Why the Many-Worlds Interpretation?* (2022), https://doi.org/10.3390/quantum4030018

## Central transfer
The useful connection to Shroomy/IAC is not “the multiverse proves our architecture.” It is a method for handling a large set of candidate models when only some properties are constrained by observation.

**Candidate model ≠ observed fact ≠ confirmed explanation.** A model can be internally coherent and still lack a discriminating empirical prediction. A model-selection process must therefore track both explanatory fit and what would distinguish it from alternatives.

## Concepts → principles → process → actions → result

### Concepts
- **Model landscape:** many candidate explanations satisfy some shared constraints.
- **Observation boundary:** some claims are directly tested; others are inferred or currently inaccessible.
- **Selection pressure:** evidence can rule out models or change their relative support; compatibility alone does not uniquely select one.
- **Interpretation vs prediction:** two accounts may share observable predictions while differing in ontology or interpretation.

### Transferable principles
1. Keep candidate explanations plural until evidence discriminates between them.
2. Store the observation, interpretation, and confidence/provenance separately.
3. Every testable hypothesis should state a discriminating prediction and a condition that would count against it.
4. “Not currently testable” is a status, not proof of falsehood or truth.
5. Do not treat the number of possible models as a probability distribution unless a justified measure/prior is specified.
6. Prefer the simplest model only when simplicity is made explicit and balanced against predictive adequacy; simplicity alone is not proof.
7. Update the model when observations conflict; do not silently rewrite the original hypothesis or evaluation criteria.

### IAC workflow
1. Generate a small, explicit set of competing hypotheses (not an unbounded list).
2. Record each hypothesis with scope, assumptions, source/provenance, status, predicted observation, and falsifier.
3. Identify the cheapest observation or held-out case that best separates the candidates.
4. Freeze the prediction and scoring rule before seeing the outcome.
5. Compare outcome with prediction; preserve both successful and failed predictions.
6. Update confidence/status once, with a recorded reason. Reopen only for new evidence or a material contradiction.
7. If no available observation discriminates between candidates, report **UNDERDETERMINED**, not “confirmed.”

## Proposed status vocabulary
- OBSERVED: directly recorded with source and context.
- REPLICATED: independently repeated under a documented protocol.
- INFERRED: follows from stated assumptions and evidence, but is not directly observed.
- HYPOTHESIS: candidate explanation with a testable consequence not yet tested.
- UNDERDETERMINED: current evidence does not discriminate among relevant alternatives.
- UNTESTABLE_CURRENTLY: no operational discriminating test is presently available.
- CONTRADICTED: conflicts with a specified observation or frozen requirement.
- SUPERSEDED: replaced by a newer version; retain the old record and why it changed.

These are proposed labels for IAC, not claims about the terminology used by physics.

## Research question for Shroomy/IAC
Does explicit separation of (a) observed data, (b) model assumptions, (c) predicted outcome, and (d) actual outcome improve model selection under ambiguity—without increasing false certainty or discarding unrelated valid conclusions?

### Minimal falsifiable test
Create a blinded synthetic set with:
- cases where two hypotheses predict different outcomes;
- cases where both predict the same outcome;
- stale evidence after a context change;
- missing data that should yield UNDERDETERMINED;
- a control case where a valid unrelated conclusion must be preserved.

Compare a frozen baseline with a condition that uses the proposed record/status contract. Score correct selection, unjustified certainty, false rejection, preservation of independent conclusions, and cost. Freeze cases and scoring before execution. Synthetic results must be labeled synthetic and cannot establish real-world validity.

## Physics-specific cautions
- The often-quoted 10^500 string-vacuum count is a landscape estimate discussed in the literature, not a census of observed universes; estimates and construction assumptions vary.
- The weak anthropic principle is a selection argument about observer-compatible conditions; it does not by itself establish a multiverse.
- Everettian many-worlds is an interpretation of quantum mechanics with active debates about probability and interpretation; do not present it as direct experimental proof of parallel universes.
- A claim about false-vacuum decay requires a specified physical model and rates; an analogy to “phase transition” is not a prediction by itself.
- “Reality is a simulation” is not licensed by the existence of mathematical laws; it needs its own discriminating evidence.

## Decision
**Adopt the epistemic procedure as a candidate IAC design rule; do not import the physics claims as project evidence.** The next practical test should use fixed cases and blind scoring, aligned with the Specification Fidelity pilot. This note does not modify executable code and reports no new experiment.
