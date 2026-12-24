# Matrix-first research framework for Shroomy/IAC

**Date:** 2026-12-18  
**Status:** proposed research framework; not a validated unified theory.  
**Purpose:** make matrices the main formal workstream while using philosophical abstraction to generate hypotheses that can be formalized and tested.

## 1. Core distinction

Avoid the blanket statement “nothing changes; only relations change.” Separate four possible sources of change:

- **Element state:** a component's own state or properties change.
- **Relations:** links, weights, dependencies, or influence between components change.
- **Configuration/operator:** the rule or transformation applied to the system changes.
- **Context/observation:** boundary conditions, reference frame, measurement, or observer position changes.

A real system may change on several levels at once. The useful question is which levels changed and which invariants survived.

## 2. Matrix as a representation, not the system itself

A matrix can encode different things depending on its semantics:
- adjacency/weight matrix: pairwise relations;
- transition matrix: state-transition probabilities or weights under stated assumptions;
- linear operator matrix: a transformation relative to a chosen basis;
- data matrix: observations organized by features and samples;
- dependency matrix: directed dependencies among claims or computational nodes.

These meanings are not interchangeable. Every matrix must state what its rows, columns, entries, units, direction, time/version, and zero values mean.

A basis change may change the matrix representation while leaving the underlying linear operator unchanged. Conversely, identical numeric matrices can mean different things if their element semantics differ.

## 3. Mathematical ladder

1. Vectors and state spaces.
2. Matrix multiplication and composition.
3. Rank, null spaces, basis changes, eigenstructure and invariant subspaces.
4. Transition matrices, repeated application, cycles and stability.
5. Tensors and multilinear maps when pairwise linear structure is insufficient.
6. Nonlinear/time-varying operators and graph-based models where required.

Do not assume the most complex representation is better. Prefer the simplest representation that preserves the information needed for the question.

## 4. Bridge to philosophical abstractions

Use philosophy to propose candidate questions, not to bypass formal work.

| Philosophical lens | Candidate formal question | Main caution |
|---|---|---|
| Persistence and change | Which quantities remain invariant under a transformation? | Invariance is always relative to a specified transformation and representation. |
| Whole and parts | What information is lost by decomposing a system into components? | Pairwise matrices may omit higher-order interactions. |
| Opposition | Can two effects be represented as signed contributions, competing operators, or incompatible constraints? | A binary opposition is not always an adequate model. |
| Zero / transition | Does zero mean absence, cancellation, equilibrium, unknown, or a transition state? | A numeric zero without type/context is ambiguous. |
| Cycle / spiral | Does repeated application return to the same state, a periodic orbit, or a changed state? | A spiral drawing is not evidence of a universal spiral law. |
| Observer / context | Does a change reflect the system or the measurement/reference frame? | Do not confuse representation changes with physical changes. |
| Emergence / thought | Can a new system-level property arise from changed organization of familiar elements? | This does not establish a universal theory of cognition. |

## 5. Formalization protocol

For every proposed bridge:
1. Write the plain-language claim.
2. Define the mathematical object and its semantics.
3. State assumptions and excluded cases.
4. Derive a prediction that could fail.
5. Construct a minimal example and a counterexample.
6. Compare against a simple baseline or independent oracle.
7. Record source, version, raw result, and epistemic status.
8. Only then consider transfer to IAC or cognition.

## 6. First minimal experiment

Choose a small deterministic system and represent it in three ways:
- state vector;
- pairwise relation/transition matrix;
- graph or tensor if pairwise representation loses a required dependency.

Apply a known transformation and compare:
- state prediction;
- invariants;
- sensitivity to basis or label changes;
- information lost by each representation;
- behavior when an element state changes but relations do not, and when relations change but element states do not.

The goal is not to show that all representations agree. It is to identify exactly what each one can and cannot preserve.

## 7. Candidate cognition hypothesis

**Hypothesis:** some novel thought content may arise through reconfiguration of relations, weights, or contextual roles among familiar representations.

Alternatives to distinguish:
- genuinely new input;
- change in internal/body state;
- retrieval of previously stored material;
- stochastic or uncontrolled association;
- retrospective interpretation that makes a connection appear stronger than it was.

A useful test must record the sequence as close to occurrence as practical and later check whether the proposed relation predicts anything independently observable. Subjective coherence alone is not validation.

## 8. Stop rule and continuity

This document extends the existing Mathematical Radar; it does not replace prior work or reset the project. Do not repeat an already-covered conceptual cycle unless new evidence, a new formal distinction, a contradiction, or a better experiment appears. Preserve prior versions and negative findings.

**Next decision:** build the minimal vector/matrix/graph comparison before claiming any cognitive or philosophical transfer.
