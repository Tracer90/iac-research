# Archetypal Model of Dynamic Functional Allocation in Multi-Agent Systems

**Status:** PROPOSED / RESEARCH HYPOTHESIS — NOT IMPLEMENTED, NOT TESTED  
**Project:** Shroomy/IAC / NOESIS  
**Branch:** `research/archetypal-dynamic-agent-roles-dec-2026`  
**Date:** 2026-12-24

## 1. Core idea

Use the twelve zodiac archetypes only as a mnemonic taxonomy for possible agent functions, not as an esoteric claim or a source of predictions. An agent is not restricted to one function. A function may dominate temporarily according to task context, system state, evidence, and resource constraints.

**Hypothesis H-ARCH-01:** A context-adaptive allocation of functional roles can improve task quality or cost-effectiveness over (a) a single generalist agent and (b) a fixed-role multi-agent workflow, provided role allocation is driven by observable task state and validated feedback rather than by archetypal labels themselves.

This hypothesis is distinct from the claim that there is anything scientifically special about the number twelve or the zodiac mapping. The twelve-role set is a design vocabulary and must be compared with simpler role sets.

## 2. Research status and nearby work

These works establish that task-conditioned role allocation, dynamic agent selection, and progress-aware orchestration are active engineering research areas. They do **not** validate the proposed twelve-archetype taxonomy.

1. **MasRouter** (ACL 2025): jointly models collaboration mode determination, role allocation, and LLM routing through a cascaded controller.  
   https://aclanthology.org/2025.acl-long.757/  
   Relevance: closest baseline for joint role allocation and model routing.
2. **AutoAgents** (IJCAI 2024): dynamically generates and coordinates specialized agents based on task content, with an observer role for reflection.  
   https://ijcai.org/proceedings/2024/3  
   Relevance: supports task-dependent teams rather than a permanently fixed team.
3. **ProgRouter** (Findings of EMNLP 2026): routes agents across workflow steps using task progress, quality, time, and cost signals.  
   https://aclanthology.org/2026.findings-emnlp.156/  
   Relevance: supports adaptation during execution, not just at initial task classification.
4. **Mixture-of-Agents** (2024): layers agents that use earlier agents' outputs to improve aggregate responses.  
   https://arxiv.org/abs/2406.04692  
   Relevance: a collaboration baseline; less directly focused on adaptive functional-role weights.

Evidence note: this is a targeted literature scan, not a systematic review. Reported improvements in these papers are author-reported and are not directly comparable across different benchmarks, models, or budgets.

## 3. Provisional functional vocabulary

The archetype names are mnemonic only. Each role must be defined by an executable operation and measurable output.

| ID | Mnemonic | Functional role | Observable output |
|---|---|---|---|
| F01 | Initiator | Generate candidate hypotheses or search branches | Candidate set with novelty and testability notes |
| F02 | Stabilizer | Preserve constraints and invariants | Constraint ledger and invariant violations |
| F03 | Connector | Find relations across sources, tasks, or graph nodes | Candidate links with provenance and relation type |
| F04 | Context Keeper | Maintain provenance, decisions, definitions, and prior corrections | Versioned state / evidence ledger |
| F05 | Generator | Construct candidate explanations, plans, or solutions | One or more candidate models |
| F06 | Analyst | Decompose and inspect details | Subtask structure, calculations, error checks |
| F07 | Arbiter | Compare alternatives against fixed criteria | Comparative decision record |
| F08 | Deep Investigator | Search for counterexamples, hidden assumptions, and failure modes | Falsification attempts and risk list |
| F09 | Transfer Researcher | Test whether a principle transfers to a new domain | Transfer mapping plus boundary conditions |
| F10 | Architect | Allocate resources and order operations | Execution plan with budget |
| F11 | Pattern Breaker | Propose alternative representations or challenge defaults | Alternative model and explicit trade-offs |
| F12 | Synthesizer | Integrate validated findings into a coherent state | Updated model with unresolved conflicts preserved |

Do not assume these twelve roles are optimal. Test them against fewer roles, alternative decompositions, and a no-role baseline. Some functions may be combined; some may need splitting.

## 4. Matrix-first representation

Let the task state at step t be x_t, the available functional roles be F = {F01...F12}, and the context include task type, current uncertainty, unresolved contradictions, remaining budget, and recent progress.

A provisional role-priority vector is:

w_t = softmax(g(x_t, c_t, e_t))

where g is a controller and e_t represents feedback/evidence. The vector indicates relative activation priorities, not immutable agent personalities. A hard routing policy may activate one or more roles; a soft policy may allocate limited tokens or calls among roles.

A relation matrix R_t can represent role interactions:
- positive values: complementary or information-sharing relation;
- negative values: conflict, redundancy, or mutual exclusion;
- zero: no established relation or a transition/unknown state.

The meaning of matrix entries must be operationally defined before implementation. Do not equate zero with truth by default. In this experiment, zero means “no relation currently established” unless a separate semantic is explicitly registered.

The system state should also track:
- provenance and evidence status for each claim;
- confidence/uncertainty and its basis;
- contradictions and counterexamples;
- cost consumed and remaining budget;
- whether the last cycle added information or changed the decision.

Proposed project cycle:
OBSERVE → FILTER → MODEL → COMPARE → VERIFY → UPDATE → SYNCHRONIZE.

A cycle that adds no evidence and changes no decision should trigger a stop, a different test, or a documented reason to continue.

## 5. Adaptive update rule — intentionally provisional

A simple interpretable starting point is to update role priorities from measured marginal utility:

U_i = quality_gain_i + λ·information_gain_i + μ·error_reduction_i − α·cost_i − β·redundancy_i

Then update role weights conservatively using observed outcomes, with bounds and a fallback to the baseline. Coefficients must be preregistered or tuned only on a training split; they must not be adjusted after viewing held-out results.

This is a candidate rule, not a validated equation. Avoid treating self-reported model confidence as ground-truth feedback. Prefer external correctness checks, task success, verified error correction, and measured cost.

## 6. Minimal falsifiable experiment

### Conditions
- **A — Generalist baseline:** one agent, no explicit role allocation.
- **B — Fixed roles:** same role set and budget, with a fixed orchestration sequence.
- **C — Adaptive roles:** role activation and allocation adapt to task state and verified progress.
- **C12 — Optional ablation:** adaptive controller with twelve mnemonic labels versus a smaller functional set, to test whether twelve roles add value beyond ordinary specialization.

### Test set
Create a fresh, held-out set of tasks across at least:
1. factual verification and provenance;
2. conflicting evidence / specification changes;
3. mathematical or code verification;
4. planning under explicit resource limits;
5. transfer to an unfamiliar but structurally related domain.

Use enough examples per class for uncertainty intervals; a tiny pilot is for protocol debugging, not for a broad efficacy claim. Freeze tasks, scoring rubric, budgets, and exclusions before running.

### Controls
- Same underlying model(s), tools, input context, and maximum budget where possible.
- Keep role labels hidden or neutralized in an ablation if labels could prime behavior.
- Do not let the evaluator see the condition label before scoring.
- Use an independent evaluator or deterministic checks where feasible.
- Record raw outputs, prompt versions, model identifiers, tool calls, latency, and token/cost data.
- Keep task correctness separate from cost, and report critical errors separately.
- Separate synthetic test results from external/real-world results.

### Primary outcomes
1. Task success / factual correctness under an explicit rubric.
2. Critical unsupported claims and missed contradictions.
3. Verified correction rate after new evidence.
4. Resource use: tokens, external calls, latency, and wall-clock time.
5. Calibration / appropriate abstention where measurable.
6. Transfer performance on held-out task families.

### Falsification conditions
The hypothesis is not supported if adaptive roles:
- fail to outperform fixed roles on the preregistered primary outcome;
- improve quality only by exceeding the allowed budget;
- add no measurable value over a simpler role set;
- show unstable gains that disappear on held-out tasks;
- route based on labels or self-reported confidence without corresponding verified improvement.

## 7. Immediate next action

Before coding the full architecture, create a small benchmark and a transparent routing baseline. Compare:
1. one generalist agent;
2. fixed functional sequence;
3. adaptive functional selection based on explicit task-state signals.

Start with 4–5 roles (Generator, Analyst, Verifier/Deep Investigator, Architect, Synthesizer) and test whether the adaptive controller adds value. Expand to twelve only if the smaller set demonstrates measurable gaps that extra roles can address.

## 8. Open questions

- Is the main benefit from role diversity, dynamic routing, additional inference budget, or merely more samples?
- Do the roles have measurable, stable skill profiles across tasks and contexts?
- Can the controller detect when a role's marginal value has fallen?
- Can the relation matrix learn useful complementarity without overfitting?
- Does the twelve-role mnemonic improve human design/debugging, or merely add conceptual overhead?
- How should prior task outcomes update weights without turning old errors into persistent bias?

## 9. Evidence ledger

- **Observation:** published work exists on adaptive role allocation and multi-agent routing (sources above).
- **Inference:** Shroomy/IAC can use these methods as baselines for a matrix-first controller.
- **Hypothesis:** an evidence-driven adaptive functional allocation can improve quality-cost trade-offs over fixed orchestration.
- **Unknown:** whether the twelve-role vocabulary or the proposed matrix representation provides any additional benefit.
- **Test status:** NOT RUN.
