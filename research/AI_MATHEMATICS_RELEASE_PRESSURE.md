# AI Mathematics Release Pressure — Shroomy/IAC Research Note

**Date:** 2026-12-19  
**Status:** Literature-backed research synthesis; proposed controls are hypotheses until tested in IAC.  
**Related work:** `research/FORMAL_VERIFICATION_FAILURE_MODES.md`, `research/MATHEMATICAL_RADAR.md`, Cognitive Filter / Validate → Verify → Decide.

## 1. Research question

When AI systems produce candidate mathematical results faster than people can audit them, how can a research workflow preserve the difference between:
- a result being proposed;
- a result being checked under a formal or computational representation;
- the representation faithfully expressing the original claim;
- the result being independently reproduced;
- the result being understood and safely incorporated into a working model?

The supplied SciOne video annotation frames this as a verification-capacity bottleneck. Treat the video's specific historical and numerical claims as reported claims until each is checked against primary sources. The structural problem is independently supported by research on faithful formalization, semantic alignment, and model-to-implementation transfer.

## 2. Evidence ledger

### E1 — Formal compilation is not semantic fidelity

**Source:** Zhang et al., *Beyond Compilation: Evaluating Faithful Natural-Language-to-Lean Statement Formalization* (2026), https://academ.us/article/2606.31002/

**Reported finding:** A Lean declaration may type-check while omitting hypotheses, changing domains, or expressing a vacuous/weaker claim. The work studies faithful statement formalization as a separate evaluation problem.

**IAC relevance:** Supports treating specification fidelity as an obligation distinct from proof-step validity.

**Status:** Literature-reported; source abstract/page inspected, not independently reproduced by IAC.

### E2 — Alignment may require inspecting project dependencies

**Source:** *MechAlign: Evaluating Semantic Alignment at the Project Level in Mathematical Formalization* (2026), https://arxiv.org/abs/2610.35269

**Reported approach:** Extracts theorem-statement dependencies and uses project context to review correspondence between a formal result and its informal description.

**IAC relevance:** Supports a dependency-aware audit. A top-level claim cannot be judged from its final declaration alone if its meaning depends on upstream definitions and assumptions.

**Status:** Literature-reported; not independently reproduced by IAC.

### E3 — A proved model may not faithfully represent the original object

**Source:** He, Zhao, Chen, *Diffo: Differential Auditing of Formalizations of Code* (arXiv:2612.15219, December 2026), https://arxiv.org/abs/2612.15219

**Reported results:** The authors describe five minimal reasons why proved theorems about a model can coexist with discrepancies in the original implementation. Their survey reports that 20 of 279 public Lean repositories (7.2%) ran the original and executable model on shared inputs; their tool reports errors in 19 of 34 examined repositories. These are the authors' reported study results, not an IAC experiment.

**IAC relevance:** Use differential tests on shared inputs where a formal or abstract model is intended to describe an executable system. For pure mathematics, use an appropriate independent mathematical audit instead; software differential testing is not a universal proof method.

**Status:** Literature-reported; not independently reproduced by IAC.

### E4 — AI-assisted output volume creates a review-capacity question

**Source:** HSE overview discussing the October 6, 2026 release of 722 mathematical manuscripts grouped into 372 result families: https://www.hse.ru/news/expertise/1218752084.html

**Scope limit:** This supports the reported scale of the release and the fact that results have different verification statuses. It does not by itself establish the video's broader claims about withdrawals, field-wide “dead zones,” or irreversible change. Those claims require separate primary-source verification.

**IAC relevance:** Research throughput and validation throughput should be measured separately.

**Status:** Secondary-source corroboration; individual manuscript statuses not audited here.

## 3. Design proposal — no new subsystem

Extend the existing Cognitive Filter protocol, not the architecture, with explicit result states and separate verification obligations.

### Result-state vocabulary

- `claimed`: a hypothesis, draft proof, generated result, or unverified report.
- `checked`: a named check passed, with its exact scope recorded. This state alone does not mean the whole claim is verified.
- `verified`: the stated claim has passed the required checks for its declared scope, with evidence and assumptions recorded.
- `assimilated`: the result has been incorporated into the working model and survived a later review or a relevant held-out test.

These states are not necessarily a simple linear ladder: a result may be partially checked, contradicted, stale, or blocked. Keep those conditions explicit. Do not promote `claimed` to `verified` because output is fluent, lengthy, or accepted by a compiler.

### Verification obligations

1. **Target fidelity:** Does the encoded/formalized statement preserve the source claim, domain, assumptions, quantifiers, units, boundary conditions, and intended scope?
2. **Internal validity:** Are the derivation steps valid under the encoded premises and rules?
3. **Dependency integrity:** Are required lemmas, definitions, axioms, and assumptions present, valid, and within the intended scope?
4. **External correspondence:** Where a model represents an external object or implementation, has the correspondence been tested or otherwise justified?
5. **Independent reproduction:** Can a materially independent method reproduce the result or detect the same failure?
6. **Assimilation review:** Does the result remain useful after context changes, counterexample search, or an appropriate held-out test?

Record exactly which obligations were checked. Never compress them into one green/red indicator.

## 4. Review-capacity control

**Hypothesis:** When candidate generation exceeds review capacity, the workflow's main failure risk shifts from generating a candidate to misclassifying its status or losing its provenance.

Proposed queue fields:
- candidate ID and exact claim;
- provenance/source and version;
- current status;
- estimated impact if false;
- cheapest discriminating test;
- dependency links;
- review cost and elapsed time;
- next review trigger or expiry time (TTL);
- disposition: retain as hypothesis, test, verify, reject, or archive with reason.

Prioritize by expected decision value and risk, not by novelty or prose quality. TTL means “review or explicitly renew the hold,” not automatic acceptance or deletion. Do not set numerical quotas until actual review-time and error data are collected.

Track two different delays:
- **signal-to-detection latency:** time until a possible problem is noticed;
- **detection-to-resolution latency:** time until the claim is resolved or its uncertainty is explicitly bounded.

Also track the cost of rollback if a false claim has already changed a rule or downstream conclusion.

## 5. Minimal falsifiable experiment

### Objective

Test whether specification-fidelity and dependency checks improve the detection of misleading-but-locally-valid outputs without causing excessive false alarms.

### Dataset

Construct a small, frozen, labelled set of 10–20 cases, including:
- unchanged source and formal statement;
- omitted hypothesis;
- changed domain or boundary;
- sign/unit mismatch;
- weaker theorem than the source claim;
- valid local derivation with a false or unsupported premise;
- invalidated upstream dependency with stale downstream conclusions;
- valid analogy with an invalid cross-domain transfer;
- correct partial result presented as a complete result.

Do not tune on the final evaluation cases. Have labels reviewed independently where feasible.

### Conditions

- **A — baseline:** existing Cognitive Filter / ordinary review.
- **B — fidelity-aware:** same task and evidence, plus explicit target-fidelity and dependency checks.

Keep inputs, evidence, scoring rubric, and resource limits identical except for the mechanism being tested. Blind the evaluator to condition where practical.

### Metrics

- mismatch detection rate and false-positive rate;
- correct identification of the *type* of mismatch;
- unsupported promotion to `verified`;
- correct invalidation of dependent claims, while preserving unrelated claims;
- time and cost per resolved case;
- agreement between independent reviewers.

Report counts and denominators, individual failure cases, and uncertainty. A 10–20 case pilot can reveal failure modes but cannot establish broad general effectiveness. Follow with held-out cases if the pilot is informative.

### Stop conditions

Do not claim improvement if:
- B merely rejects more cases without identifying the mismatch;
- the same examples were used to tune the filter and score it;
- labels depend only on the filter's own judgement;
- provenance or source conditions differ between A and B;
- gains in detection come with an unacceptable false-positive increase.

## 6. Research diary entry

**Date:** 2026-12-19  
**Hypothesis:** Separating local proof validity from source-claim fidelity and dependency integrity will catch some high-impact errors that a single “passed verification” state misses.  
**Status:** Literature-supported hypothesis; not yet tested by IAC on independent cases.  
**Basis:** E1–E3 above and the existing `FORMAL_VERIFICATION_FAILURE_MODES.md`.  
**Falsifiable prediction:** On a held-out labelled set containing locally valid but semantically mismatched statements, condition B will reduce unsupported acceptance relative to condition A. It may also increase review cost or false alarms; those outcomes must be reported.  
**Next minimal test:** Freeze and independently label 10–20 cases, then run paired A/B scoring without tuning on the evaluation set.  
**Not established:** IAC performance gains, an optimal review quota/TTL, or the video's claims about irreversible changes to mathematics.

## 7. Decision

Adopt the vocabulary and experiment protocol as a **proposal for testing**, not as a proven improvement. Preserve the existing architecture. The next meaningful progress signal is a clean held-out A/B result, not another conceptual expansion.
