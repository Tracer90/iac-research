# IAC Research State — recovery and reproducibility log

**Last updated:** 2026-12-24  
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
Repository purpose as described in GitHub metadata: research portal for Axis of Transition, Voynich, PTE, and multiple research domains.

Observed repository layout on `main`:
- Static portal files: `index.html`, `ru/index.html`, `en/index.html`, and research papers.
- `axis_of_transition/iac_core_v8.zip` (176,080 bytes) is the packaged core linked from the portal.
- `metrics_master.json` is present.
- No root `README.md`, `pyproject.toml`, `requirements.txt`, or `.github` directory was found in the inspected root listing. This does not prove that no tests exist inside the ZIP.
- Existing Actions history showed six successful/cancelled GitHub Pages deployment runs from 2026-07-15; these are site-deployment runs, not IAC code tests.

A separate branch, `setup/reproducible-iac-ci`, was used to introduce `.github/workflows/iac-reproducibility.yml`. The workflow was subsequently integrated into `main` and has run on GitHub-hosted runners. It validates ZIP integrity, rejects unsafe archive paths/symlinks, safely extracts the archive, compiles Python sources, checks project-local imports, performs a bounded startup probe, and runs regression contracts. The current connector still does not expose arbitrary local terminal access; the GitHub-hosted runner is the execution environment.
- The initial audit and follow-up runs are linked in Sections 8–15.
- Historical status at the time of this audit: the Cognitive Filter verdict correction was isolated on branch `fix/cognitive-filter-verdicts` and proposed in [PR #2](https://github.com/Tracer90/iac-research/pull/2). It was subsequently merged into `main`; see Section 15 and the PR record.

## 6. Next reproducible steps

1. Inspect the core ZIP contents in a real runner and save a file inventory; determine whether it contains Python code, tests, dependencies, and test documentation.
2. Recover any previous evaluation archives/source artifacts and compare them against the ZIP and this repository.
3. Build a minimal independent test set with labelled cases: clean input, malformed/truncated input, plausible falsehood, contradictory sources, duplicated-source illusion, missing context, abstention, and state-labelled zero.
4. Compare at least: baseline, context/provenance-aware filter, filter + trusted verification + abstention, and feedback-enabled version.
5. Record dataset version, seed, environment, exact command, counts, false-positive/false-negative rates, abstention coverage, calibration, runtime, and raw outputs.
6. Run load tests only after correctness and reproducibility are established. Never extrapolate synthetic results to real-world performance without external evaluation.

## 7. Cross-repository context recovered

A second public repository, `Tracer90/synchronization-theory`, describes the wider research project under the name **NOESIS** and contains `research/INDEX.md`, eleven research-domain folders, papers, and a second `metrics/metrics_master.json`. Its README makes strong claims such as "zero hallucination by construction" and formal stability; these are project claims, not independently established by the repository structure alone.

The two `metrics_master.json` files have overlapping categories but differing values (for example, reported sync latency/throughput and brain latency differ). Until their generation scripts, inputs, seeds, and run logs are tied to each file, treat both metric sets as **UNVERIFIED**. This may reflect different runs, but the provenance is not documented in the inspected files.

## 8. First actionable defect found

The second CI audit, [run 47999962552](https://github.com/Tracer90/iac-research/actions/runs/47999962552), confirmed ZIP integrity and Python syntax, then failed the project-local import check:
- `skills/presentation_engine.py:1` imports `core.structure_classifier`
- `skills/presentation_engine.py:2` imports `core.statistical_verifier`
- `skills/presentation_engine.py:3` imports `core.somatic`

No `core/` package is present in the 41-entry archive inventory; equivalent-named modules are under `skills/`. This is a confirmed static packaging/import inconsistency, but whether it breaks normal startup depends on whether `presentation_engine.py` is imported dynamically. Do not patch blindly: inspect the file and loader first. No pytest-style test files were found in the archive.

## 9. Runtime smoke probe

The bounded command `python live.py --probe` ran successfully from the extracted core directory in [run 48000216869](https://github.com/Tracer90/iac-research/actions/runs/48000216869). It printed OS/host information and exited; it was run without `--once`, `--loop`, `--llm`, or `--write`. This is a startup smoke test only, not a functional or semantic test.

The same run correctly ended as **failed overall** because the project-local import audit found the three unresolved `core.*` references. That is the desired fail-visible behavior: a successful smoke probe does not hide a separate static defect.

## 10. First Cognitive Filter behavior probe

In [run 48000465134](https://github.com/Tracer90/iac-research/actions/runs/48000465134), the runtime registry loaded 29 modules, recorded 3 failures, and registered 138 tools. Three functions returned non-empty output: `structure_classify`, `sync_score`, and `negative_check`. These are smoke observations, not accuracy scores.

The exploratory matrix called `negative_check` on five different types of input: a testable factual claim, an obviously false claim, a subjective preference, the project metaphor "Synchronization is life", and explicit uncertainty. All five returned the same verdict `FALSIFIED`, one finding `empirical/no_predictions`, severity 1.0. This is a concrete warning sign: the current tool appears to collapse "not currently falsifiable / no predictions detected" into "falsified", rather than distinguishing false, unverified, subjective, and metaphorical statements. The next step is to inspect the exact rule and build a regression test; do not treat this single probe as a full benchmark.

In the same run, `sync_score` returned `{"score":0.0,"score_source":"text_heuristic","interpretation":"synced"}` for a generic synthetic sentence. One case cannot establish a defect, but it does not demonstrate factual synchronization either. The score needs a documented definition and calibrated test cases against independent outcomes.

## 11. Existing packaged memory is stale

The ZIP's `MEMORY.md` and `MEMORY_ANCHOR.md` contain useful architectural constraints, but their stated update date is 2026-07-02 and they also include environment-specific operational notes from July. Treat them as historical project artifacts, not the current research state. This file is the current recovery log for the December 2026 audit; preserve the distinction rather than overwriting the old memory inside the archive without a controlled migration.

## 12. Confirmed root cause and proposed correction

The source-level inspection confirms why `negative_check` gives the same verdict for every input: `tool_negative_check(text)` always creates a hypothesis with `"falsifiable_predictions": []`; `_empirical_attack()` then emits `no_predictions` at severity 1.0; `attack()` averages severity and labels any score above 0.7 as `FALSIFIED`. This is a **logic/design defect**, not a meaningful empirical test of the statement.

Candidate correction, to implement only with regression coverage:
- Separate epistemic state from truth verdict: no prediction/evidence should mean `UNVERIFIED` (or an explicit `OUT_OF_SCOPE` for non-factual/metaphorical inputs), not `FALSIFIED`.
- Reserve `FALSIFIED` for an actual contradiction, logical inconsistency, or independently evidenced counterexample.
- Keep `SUSPECT` distinct from `UNVERIFIED`; do not use severity as a substitute for evidence status.
- Add regression cases for a supported factual claim, a false claim with a cited counterexample, a subjective preference, a metaphor, explicit uncertainty, and missing predictions. Preserve the raw output and expected label for every case.

## 13. Regression suite status

A repository-level test file, `tests/test_cognitive_filter_regression.py`, is now run by the workflow. In [run 48000830761](https://github.com/Tracer90/iac-research/actions/runs/48000830761), six tests ran: three smoke contracts passed (critical tools registered, structure classifier returns JSON, sync score is numeric); three epistemic regression tests are marked **expected failure** because the current `negative_check` wrongly returns `FALSIFIED` for subjective preference, metaphor, and explicit uncertainty. This makes the defect visible without pretending it is fixed.

The overall workflow remains **failed by design** because the static import audit detects the missing `core` package. The safe startup probe and runtime smoke checks pass. No change has yet been made to the packaged IAC source; the existing behavior is preserved while regression evidence is collected.

## 14. Immediate blocker

The ZIP is available in GitHub. A real GitHub Actions runner executed the first audit: [run 47999838113](https://github.com/Tracer90/iac-research/actions/runs/47999838113). ZIP integrity passed; 41 archive entries / 41 files; 35 Python files passed syntax compilation; no pytest-style test files were found, so pytest execution is **UNVERIFIED**. The latest audit run [48000582253](https://github.com/Tracer90/iac-research/actions/runs/48000582253) includes a bounded safe startup probe, module registry check, and smoke calls; see Sections 8–10.


## 15. Cognitive Filter correction — isolated branch, 2026-12-08

A minimal source correction to the archived core was merged to `main` via [PR #2](https://github.com/Tracer90/iac-research/pull/2) on 2026-12-08.

Observed failure before correction:
- `negative_check` always constructs `falsifiable_predictions=[]`.
- `_empirical_attack` converted missing predictions into severity 1.0.
- `attack()` mapped any mean severity above 0.7 to `FALSIFIED`.
- This made a factual claim, an obviously false claim, a subjective preference, a metaphor, and explicit uncertainty all return the same `FALSIFIED` verdict without evidence.

Correction tested in the isolated CI runner:
- Directly detected contradiction markers (`contradiction_found`, `liar_paradox`, `affirmation_negation_mix`) retain `FALSIFIED`.
- If there are no falsifiable predictions and no direct contradiction marker, verdict is `UNVERIFIED`.
- Other heuristic-only high-severity results become `SUSPECT`, not automatic falsification.
- The original `axis_of_transition/iac_core_v8.zip` was rebuilt with the changed `skills/negative.py` and committed to the isolated branch by CI after regression tests passed.

Verification:
- [CI run 48001536790](https://github.com/Tracer90/iac-research/actions/runs/48001536790): ZIP extraction/rebuild and syntax check passed; **9/9 unittest regression contracts passed** against the patched extracted core; the corrected ZIP was committed to `fix/cognitive-filter-verdicts`.
- The overall workflow remains failed because of a separate unresolved static import in `skills/presentation_engine.py` (`core.structure_classifier`, `core.statistical_verifier`, `core.somatic`). Runtime module loading also reports missing optional dependencies `telegram` and `ffmpeg`. Do not hide these failures or conflate them with the passing Cognitive Filter regression contracts.
- This is a narrow correction to verdict semantics, not evidence that the Cognitive Filter is generally accurate. In particular, a false claim without a verifier/evidence is correctly marked `UNVERIFIED`, not magically detected as false. External verification, contradiction-source provenance, context, and duplicate-source tests remain to be built.

Next:
1. Inspect the PR diff and merge only after reviewing the archive/workflow changes.
2. Decide whether `presentation_engine.py` is active functionality or stale orphan code; repair or quarantine it only after confirming intended imports and API contracts.
3. Add source-grounded cases for supported and contradicted claims, source provenance, context mismatch, duplicate-source illusion, malformed/truncated input, and abstention.
4. Only then run a controlled load test and report per-case false positives, false negatives, abstention rate, and runtime.


## 16. Full CI pass after quarantining orphan module

The next audit, [run 48001933729](https://github.com/Tracer90/iac-research/actions/runs/48001933729), completed with overall **success**:
- ZIP integrity and safe extraction passed.
- Python syntax compilation passed.
- Project-local import audit passed.
- Bounded startup probe passed.
- Cognitive Filter regression contracts: **9/9 passed**.
- Runtime registry: 29 modules loaded, 138 tools registered.
- Two non-core modules remain unavailable because their external packages are absent: `service_bot` requires `telegram`; `telegram_insight` requires `ffmpeg`. They are reported, not silently treated as loaded.

To clear the static import defect without inventing compatibility classes, the unreferenced `skills/presentation_engine.py` was quarantined as `legacy/presentation_engine.py.disabled` inside the packaged ZIP. The audit found no references to `PresentationEngine` or its missing classes elsewhere in the bundled Python files, and the module defined no `tool_*` functions. Its source is preserved, but the dynamic skills loader no longer imports it. This is a conservative packaging repair; if the presentation feature is needed later, it must be reimplemented against real available APIs and receive its own tests.

The corrected archive and research-state update are in `main` via [PR #2](https://github.com/Tracer90/iac-research/pull/2). The reproducible repeated-call benchmark was merged via [PR #3](https://github.com/Tracer90/iac-research/pull/3).


## 17. Repeated-call Cognitive Filter load smoke — 2026-12-08

The deterministic smoke benchmark in [CI run 48002202439](https://github.com/Tracer90/iac-research/actions/runs/48002202439) completed successfully on GitHub Actions, Python 3.12.16:
- 7 synthetic cases × 500 repetitions = **3,500 calls**.
- Contract matrix: **3,500/3,500 expected verdicts**, no contract failures.
- Latency: mean **0.0696 ms**, p50 **0.0645 ms**, p95 **0.1090 ms**, p99 **0.1533 ms**, max **3.8624 ms**.
- Reported sequential call throughput: **14,369.17 calls/s**.
- The JSON report was uploaded as the `cognitive-filter-load-smoke` workflow artifact.

Interpretation limits:
- These are local runner measurements for a small synthetic matrix, not phone/Termux performance, concurrent load, sustained throughput, memory growth, or end-to-end LLM latency.
- The false claim about the Moon also returns `UNVERIFIED`, because no independent verifier or evidence is supplied. This is the intended fail-closed behavior; it does **not** show that the system can detect the false claim.
- The next benchmark should compare baseline and context/provenance-aware verification against a labelled dataset, with explicit false-positive/false-negative rates, abstention coverage, and independent source evidence.


## 18. Research note: OpenAI's claimed smooth 4D Poincaré counterexample — 2026-12-08

### Question
What exactly is claimed, what is machine-checked, what has been independently reproduced, and what remains open? How does this inform IAC/Cognitive Filter design?

### Evidence ledger

**A. Primary release — observed**
- OpenAI's public repository: https://github.com/openai/math
- Scope note for Family 381: https://github.com/openai/math/blob/main/lean/docs/381.md
- Repository README explicitly describes its contents as mathematical manuscripts and proof artifacts produced by an unnamed internal model; it says results have different verification stages, some unformalized results could have issues, and the collection is raw research data rather than polished papers.
- The Family 381 scope note states that the Lean formalization differs from the arguments in the accompanying papers. It says the formalized construction produces a smooth manifold homeomorphic to the standard 4-sphere and uses a nonabelian monopole count to rule out a diffeomorphism.
- The 2026-12-07 Anadolu Agency article reports six manuscripts and says mathematicians had not yet independently confirmed the conclusions: https://www.aa.com.tr/ru/наука-и-технология/openai-заявила-о-разработке-доказательства-опровергающего-четырехмерную-гипотезу-пуанкаре/4150281
- Nature's 2026-12-05 report likewise says specialist review was incomplete: https://www.nature.com/articles/d41586-026-03994-0

**B. Independent formal-check report — reported by the auditor, not rerun by IAC**
- A third-party audit page updated 2026-12-06 reports an independent clean Lean build and replay with three proof-kernel checkers, and a direct check that the formal statement describes a compact, Hausdorff, second-countable smooth 4-manifold homeomorphic but not diffeomorphic to the standard S^4: https://gocheckyourself.org/open-problems/poincare/gcy-audit/
- IAC has read the audit report but has NOT itself rebuilt the Lean project or rerun those checkers. Record this as **independent verification reported by a third party**, not as a test run by this project.
- The third-party report itself distinguishes the machine-checked formal theorem from remaining human review of the definitions and manuscripts. Thus the blanket phrase “not independently verified” in news reporting may lag a narrower independent formal replication; it does not mean broad mathematical peer review is complete.

**C. Scope distinction — essential**
- The claim concerns the *smooth four-dimensional Poincaré conjecture*: whether every smooth homotopy 4-sphere is diffeomorphic to the standard S^4.
- “Homeomorphic” (topologically equivalent) is weaker than “diffeomorphic” (equivalent with the smooth structure preserved). An exotic 4-sphere would be homeomorphic to S^4 but not diffeomorphic to it.
- Do not conflate this with the three-dimensional Poincaré conjecture proved by Grigori Perelman, nor with the four-dimensional *topological* Poincaré theorem.
- The formalized headline result is the existence of an exotic smooth 4-sphere. Broader claims in the six-paper family—including infinitely many exotic spheres and results in the Khovanov/skein approach—must be tracked separately; they are not all established merely because the headline Lean theorem checks.
- Formal proof checking establishes that a formal proposition follows in the proof assistant's logic under its stated dependencies. It does not by itself guarantee that the proposition matches every intended informal concept, nor that companion papers' unformalized arguments follow.

### Cognitive Filter applied to this assistant's own answer

| Claim | Verdict | Reason |
|---|---|---|
| OpenAI published six related manuscripts and Lean artifacts | SUPPORTED BY PRIMARY REPOSITORY | Visible repository tree, commit, README and Family 381 scope note |
| The smooth 4D conjecture has been disproved | FORMAL RESULT REPORTED; HUMAN MATHEMATICAL REVIEW OPEN | Primary project says this; third-party audit reports kernel checks, but IAC has not independently rerun them and broad specialist review remains incomplete |
| The formalized theorem is identical to every argument in the papers | FALSE | The primary scope note explicitly says the Lean proof differs from the accompanying papers |
| The Lean theorem proves infinitely many exotic 4-spheres and all companion claims | NOT SUPPORTED BY THE FORMALIZATION SCOPE NOTE | The existence theorem and broader manuscript claims are distinct; inspect each theorem's formalization status separately |
| The IAC project has reproduced the Lean proof | FALSE | We inspected sources and the external audit only; no Lean build was run by IAC |
| This event validates IAC's own Cognitive Filter | NOT ESTABLISHED | It is a useful case study for provenance/scope discipline, not an evaluation result for IAC |

### Architecture lessons for IAC

1. **Three layers of truth:** (i) source says the claim; (ii) formal artifact proves a precise statement; (iii) specialists agree the statement faithfully captures the intended mathematical problem. Never collapse these layers.
2. **Evidence lineage:** retain source URL, artifact/commit, exact theorem name, proof checker/build version, independent reproduction status, and human-review status.
3. **Scope and entailment:** a verified theorem must not automatically certify adjacent prose, companion papers, generalizations, or “infinitely many” consequences unless those follow from the checked statement.
4. **Independence is not repetition:** several outlets repeating the same release are not independent mathematical verification. A separate clean build and independent kernels are a different kind of evidence from press coverage.
5. **Zero/unknown provenance:** “not checked by this project” differs from “failed”, “false”, and “no evidence exists”. Preserve who checked what, by which method, and when.
6. **Self-filter protocol:** before stating a major claim, enumerate its smallest testable subclaims; retrieve primary artifacts; map each claim to the exact evidence; search for scope mismatches and counterevidence; state what this assistant did not independently execute.

### Research status
- Article read: YES.
- Primary OpenAI repository README and Family 381 scope note read: YES.
- Independent third-party formal-audit report read: YES; its claimed checks have not been reproduced locally by IAC.
- Lean build by IAC: NOT RUN.
- Independent human peer review settled: NOT ESTABLISHED by sources inspected.
- Use as a Cognitive Filter case study: READY.
- Next experiment: construct a small evidence graph with nodes for press claim, primary manuscript, Lean theorem, independent checker report, and human review; test whether the filter prevents status leakage from one node to another.



## 19. Memory architecture research — 2026-12-08

### Sources inspected
- CoALA, *Cognitive Architectures for Language Agents* (Sumers et al., 2023): https://arxiv.org/abs/2309.02427. Conceptual framework for working memory, episodic/semantic/procedural long-term memory, internal retrieval/reasoning/learning, and external grounding/action.
- Pink et al., *Position: Episodic Memory is the Missing Piece for Long-Term LLM Agents* (2025 preprint): https://arxiv.org/abs/2502.06975. Argues for episodic memory properties that support instance-specific, context-sensitive adaptation; this is a position paper, not proof that one implementation is best.
- Xiong et al., *How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior* (ACL 2026): https://aclanthology.org/2026.acl-long.27.pdf. Reports that agents tend to imitate retrieved similar experiences; inaccurate memories can propagate, and superficially successful experiences may mislead future behavior.
- Huang et al., *Harness the Memory: A Holistic Evaluation of Memory Substrates in Memory Agents* (2026 preprint): https://arxiv.org/abs/2608.15008. Reports no single memory substrate dominates all regimes; broader retrieval may help long-context QA but can hurt sequential decisions by displacing action-critical context. Treat as a preprint result, not a universal rule.

### Working design hypothesis for IAC — not yet implemented or benchmarked
Keep the memory *types* separate from the memory *trust state*. A record may be episodic, semantic, or procedural while independently being VERIFIED, SUPPORTED, DISPUTED, UNVERIFIED, STALE, or SUPERSEDED.

1. **Working memory:** small active state for the current task — objective, current hypothesis, unresolved questions, immediate next action.
2. **Episodic log:** append-only record of what was observed, which tool was used, input/output, timestamp, failures, and what changed. Do not silently rewrite old episodes.
3. **Semantic/project memory:** compact, curated invariants and decisions with links back to the episodes and sources from which they were derived.
4. **Procedural memory:** version-controlled skills, test protocols, and known-good workflows. A repeated pattern becomes a rule only after replay/test/review; do not promote one lucky outcome automatically.
5. **Evidence/provenance envelope (orthogonal metadata):** source/artifact URI, source timestamp, retrieval timestamp, exact claim supported, verification method, verifier identity/type, independent-reproduction status, confidence/uncertainty, contradiction links, freshness, and supersession link.
6. **Retrieval and consolidation:** retrieve narrowly for the current goal; use lexical and semantic retrieval where available; consolidate only high-value lessons, while retaining the original trace. Surface stale or conflicting memory rather than choosing silently.
7. **Memory mutation gate:** a new observation can append evidence; changing a durable invariant or procedure requires a reason and a test. Preserve old versions and the reason for change.

### Why this fits the current Poincaré case
The news claim, OpenAI's manuscript, the exact Lean theorem, the third-party checker report, and human expert review are related but are not interchangeable memory items. A summary such as “OpenAI disproved Poincaré” loses the exact dimension, smooth-vs-topological distinction, formalized scope, and verification state. The evidence graph should retain each item separately and link it to the claims it supports.

### Self-application and limits
- I used CoALA as a taxonomy, not as a ready-made implementation.
- The ACL 2026 study provides evidence that memory quality and replay policies matter, which supports adding a provenance/quality gate; it does not prove that the proposed IAC schema will improve performance.
- This architecture proposal is a **DESIGN HYPOTHESIS**. No comparative IAC memory experiment has been run yet.
- Next measurable test: seed matched agents with (A) raw conversation summary, (B) structured facts only, (C) episodic + semantic + procedural records with provenance/freshness, then measure exact recall, source attribution, stale-memory use, contradiction handling, and false-confidence rate on held-out questions. Avoid using the same model to both generate the gold labels and score its own memory without independent checks.


## 20. First executable provenance-memory prototype — 2026-12-08

### Implemented and merged via [PR #6](https://github.com/Tracer90/iac-research/pull/6); originating branch `feat/provenance-memory-prototype`
- `memory/evidence_graph.py`: dependency-free Python prototype with typed records, explicit trust statuses, typed provenance/dependency edges, append-only record IDs, zero-state labels, structural validation, and dependency traversal.
- `tests/test_memory_evidence_graph.py`: contract tests for source-to-claim status isolation, absence-vs-conflict zero distinction, overwrite rejection, supersession history, invalid edge endpoints, invalid zero labels, and independent verification as a separate record.
- `tests/fixtures/poincare_memory_graph.json`: scoped fixture separates the existence of a press report, the formal theorem's status as not independently reproduced by IAC, the existence of a third-party audit report, and the unresolved human-review status. This fixture is about memory structure, not a new mathematical verification.
- `.github/workflows/memory-architecture.yml`: dedicated Python 3.12 CI for syntax, contract tests, and fixture integrity. This is intentionally separate from the archive audit workflow.

### Design constraints
- A record's status is local to that record. A source marked `SUPPORTED` does not automatically promote a linked theorem or adjacent claim.
- `zero_state` distinguishes `absent`, `compensated`, `conflicting`, `transition`, and `no_op`; identical numeric zero does not erase the causal interpretation.
- Corrections are represented as new records and explicit `supersedes` links; existing records are not overwritten.
- The prototype does not yet implement persistence, retrieval ranking, automatic source checking, temporal decay, semantic embeddings, concurrent access, or integration into the archived IAC core.

### Verification status
- Code and tests were committed on the feature branch and merged into `main` via PR #6.
- CI verification: **PASS** in [memory workflow run 48004774790](https://github.com/Tracer90/iac-research/actions/runs/48004774790): syntax compilation, all 7 `unittest` contract tests, and the 4-record/3-edge Poincaré fixture validation passed. The repository's broader archive audit also passed in [run 48004774757](https://github.com/Tracer90/iac-research/actions/runs/48004774757). These results verify the prototype's contracts only, not factual accuracy or memory effectiveness.
- This is a minimal executable memory contract, not yet the A/B/C memory effectiveness experiment. The next step is inspect the CI results, fix any failures, then add adversarial propagation cases and a deterministic A/B/C retrieval benchmark with fixed labels and equal context/token budgets.

## 21. Durable append-only memory log — 2026-12-08

### Implemented and merged via [PR #7](https://github.com/Tracer90/iac-research/pull/7); originating branch `feat/append-only-memory-store`
- `memory/store.py` persists graph mutations as JSONL events with sequence numbers, previous-hash links, and SHA-256 entry hashes.
- Reload validates sequence continuity, hash continuity, envelope shape, event types, and graph constraints before returning memory.
- Failed duplicate-record validation must not append a corrupt event; tests cover reopen-and-append, graph round-trip, duplicate rejection, payload tampering, and malformed/truncated JSON.
- The memory workflow now runs both graph and persistence contract tests.

### Security/epistemic limit
The hash chain detects an edited event when the existing chain/head is trusted. It is not a digital signature and cannot detect an attacker rewriting the entire file and recomputing every hash. External head-hash anchoring, file locking, crash-safe fsync/atomicity, concurrent writers, encryption, and integration into the packaged IAC core are not implemented.

### Verification status
- Implementation and tests were committed on the feature branch and merged into `main` via PR #7.
- CI verification: **PASS** in [memory workflow run 48005089611](https://github.com/Tracer90/iac-research/actions/runs/48005089611): syntax compilation, all 12 memory contract tests (7 graph + 5 persistence), and the Poincaré fixture validation passed. The repository archive audit also passed in [run 48005089694](https://github.com/Tracer90/iac-research/actions/runs/48005089694). These are implementation-contract results, not evidence of improved semantic memory or factual accuracy.


## 22. Adversarial audit: dependency direction and impact discovery — 2026-12-08

### Self-application finding
The initial memory graph stored typed edges but did not yet expose a clear operation for finding records that must be reconsidered when a source changes. The supersession contract was also ambiguous: the original test encoded `old_version -supersedes-> new_version`, opposite to the natural reading that the new record supersedes the old one. This was a real semantic contract gap found by inspecting the implementation and tests, not a factual-accuracy failure.

### Change merged via [PR #8](https://github.com/Tracer90/iac-research/pull/8)
- Standardized supersession direction: `new_version -supersedes-> old_version`.
- Added `superseded_by(record_id)`, which follows reverse supersession links to find newer versions.
- Added `dependents(record_id)`, which follows `derived_from` links in reverse to find claims/decisions transitively dependent on a source.
- Kept status mutation separate: finding an affected record does not automatically mark it false, stale, or verified.
- Added tests for transitive dependent discovery, unchanged epistemic statuses, and multi-version supersession chains.

### Verification status
- Memory workflow passed: [run 48006671292](https://github.com/Tracer90/iac-research/actions/runs/48006671292). The run covered the graph/store contracts and Poincaré fixture on the tested PR commit.
- A later commit corrected historical wording in `RESEARCH_STATE.md`; that documentation-only commit has no observed CI status yet.
- A follow-up persistence test is now being added to ensure dependency traversal survives reload; see Section 23.
- This remains a structural prototype. It does not yet calculate freshness, automatically enqueue review tasks, resolve conflicting evidence, or integrate with the packaged IAC core.


## 23. Controlled memory evaluation preparation — 2026-12-08

### Durable dependency traversal test
- Added a persistence regression test to `tests/test_memory_store.py`: a source → claim → decision dependency chain is saved, reopened from JSONL, and queried with `dependents()`.
- The test also asserts that impact discovery does not silently rewrite epistemic statuses.
- Verification: **PASS** in [PR memory workflow run 48007621762](https://github.com/Tracer90/iac-research/actions/runs/48007621762) and [main-branch run 48007663243](https://github.com/Tracer90/iac-research/actions/runs/48007663243): all 19 memory tests passed, including persistent dependency traversal and synthetic fixture checks. The workflow also validated the Poincaré scope fixture (4 records, 3 edges; status isolation preserved). The IAC reproducibility audit also passed on the merge commit in [run 48007663126](https://github.com/Tracer90/iac-research/actions/runs/48007663126).

### A/B/C evaluation protocol
- Added `benchmarks/memory_abcs_protocol.md`.
- Conditions: A = compact conversation summary; B = structured facts with status/source fields; C = provenance graph with events, versions, and typed dependencies.
- The protocol requires equal evidence and context budgets, frozen prompts/model versions, held-out cases, independent gold labels, raw retrieval traces, and reporting of unsupported claims, stale-memory use, provenance accuracy, conflict preservation, impact recall/precision, abstention quality, and context efficiency.
- Added a synthetic 12-case fixture at `benchmarks/memory_abcs_cases.json` covering recall, attribution, stale status, contradiction, supersession, dependency impact, zero-state distinctions, freshness, unanswerable control, irrelevant retrieval, interruption recovery, and claim scope.
- Added `tests/test_memory_benchmark_fixture.py` to validate the fixture schema, graph relations, negative control, and status distinctions. CI paths include the fixture and its tests.
- This is evaluation infrastructure only. No A/B/C model benchmark has been run and no performance improvement is claimed.

### Next gate
The persistence test, synthetic 12-case fixture, and structured scorer are now implemented and CI-verified. Next: run the same 12 cases under A/B/C memory conditions with the same model/version and equal context budget, retain raw retrieval traces, and obtain blinded human review of free-text correctness. Do not connect this prototype to the packaged IAC core until the actual comparison reports quality, stale-use, unsupported-claim, and conflict-handling results.


## 24. Structured A/B/C scorer — 2026-12-08

### Implemented and merged via [PR #11](https://github.com/Tracer90/iac-research/pull/11); originating branch `feat/memory-abcs-scorer-clean`
- Extended the synthetic 12-case fixture with `forbidden_record_ids` and `expected_statuses` so citation and status behavior can be scored reproducibly.
- Added `benchmarks/score_memory_abcs.py` to validate response coverage and calculate evidence-ID recall/precision, forbidden retrieval rate, unknown citation count, abstention accuracy, and explicit status accuracy.
- Added `tests/test_memory_abcs_scorer.py` for perfect-trace arithmetic, forbidden/unknown citations, missing/duplicate responses, and incorrect status labels.
- Documented the JSONL response contract and the scorer's boundary: it does not judge free-text semantic correctness, which still requires blinded human review.
- Added an explicit `benchmarks` package marker for reliable test imports.

### Verification status
- CI **PASS** in [memory workflow run 48008460390](https://github.com/Tracer90/iac-research/actions/runs/48008460390): 24 tests passed, including scorer arithmetic, fail-closed rubric validation, fixture integrity, and persistent dependency traversal; the Poincaré status-isolation fixture also passed. The IAC reproducibility audit passed in [run 48008460371](https://github.com/Tracer90/iac-research/actions/runs/48008460371).
- The first failed runs are retained in history: one exposed contradictory M08 labels; a second exposed shared mutable-list aliasing in the test helper. Both were corrected and the clean rerun passed.
- These results validate scoring code and fixtures only. They are not an A/B/C model benchmark and do not show that memory C performs better.


### Adversarial fixture correction — 2026-12-08
- First scorer CI run failed in three scorer tests because case M08 listed `claim_calibrated` as both required and forbidden evidence. This was a real rubric contradiction, not a production-code or factual-memory failure.
- Corrected M08 to require only the newer recheck claim/source while forbidding the stale claim.
- Added fail-closed validation in the scorer and tests ensuring a case cannot label the same record as both required and forbidden.
- The initial CI failure is preserved as evidence of the validation process; the corrected run passed in [memory workflow run 48008460390](https://github.com/Tracer90/iac-research/actions/runs/48008460390).


### Test-fixture aliasing defect found on rerun — 2026-12-08
- After correcting the M08 rubric overlap, CI still failed because the test helper reused the fixture's `required_record_ids` list by reference. A negative test appended a forbidden ID to its response and inadvertently mutated the shared gold fixture, causing later tests to observe a false contradiction.
- Fixed the helper to copy evidence-ID lists and status maps when constructing responses.
- This is a test isolation / shared-mutable-state defect. The prior failures are preserved rather than rewritten as passing results.
- Fresh CI for the isolated fix passed in [memory workflow run 48008460390](https://github.com/Tracer90/iac-research/actions/runs/48008460390), with 24 tests passing.


### Merge record
- PR #11 merged into `main` at commit `f97d15a6d44cb9dfadb5a9fd5032df911080143b`.
- Post-merge main-branch verification also passed: [memory workflow run 48008538455](https://github.com/Tracer90/iac-research/actions/runs/48008538455) ran all 24 tests successfully and passed the Poincaré status-isolation fixture; [IAC reproducibility audit run 48008538541](https://github.com/Tracer90/iac-research/actions/runs/48008538541) completed successfully.
- The A/B/C model comparison itself remains **NOT RUN**.


## 24. Self–reality synchronization and dynamic structure — 2026-12-24

Research note: [`research/SELF_REALITY_SYNCHRONIZATION.md`](research/SELF_REALITY_SYNCHRONIZATION.md).

- **Working hypothesis:** a system calibrates its self-model through interaction with reality, and updates its world-model by examining the limits and biases of its own perception. This is reciprocal synchronization, not a one-way “study self, then study world” pipeline.
- **Core loop:** model of self → interaction → observed feedback/mismatch → correction of both models → next interaction. Synchronization is iterative discrepancy correction, not proof of perfect correspondence.
- **Dynamic strategy principle:** do not assume one fixed algorithm. A system may copy/trace, imitate, fit, recombine, generate alternatives, search for counterexamples, prune, or reorganize depending on task state, evidence, uncertainty, and resources.
- **Generation vs reconstruction:** plausible completion is not the same as source-faithful recovery. Keep generated/inferred details distinct from source-supported details; test with held-out evidence.
- **Self-application observation:** in the 2026-12-24 conversation, the assistant prematurely compressed several analogies into a single cleanup cycle and then a general model. The user corrected this: the target is a flexible changing structure, not one universal algorithm. Later turns refined the idea to reciprocal self/world-model calibration. This documents interaction-level correction only; it is not evidence about hidden model internals or proof of the hypothesis.
- **Operational correction:** preserve alternatives longer; do not prematurely collapse metaphors into architecture; keep observation, inference, hypothesis, and test status separate; consult project records for continuity; ask questions only when they materially affect the next action.
- **Proposed test:** compare fixed strategy, context-selected strategy, and feedback-adaptive strategy on reproducible synthetic tasks with hidden structure and distractor patterns. Measure held-out prediction, false pattern detections, correction success, calibration, transfer, and cost. Pre-register scoring and preserve seeds/raw outputs.
- **Status:** hypothesis/design note only. Experiment **NOT RUN**; no performance claim made.


## 25. Concept-to-results architecture synthesis — 2026-12-24

Added [research/CONCEPT_ARCHITECTURE_TO_RESULTS.md](research/CONCEPT_ARCHITECTURE_TO_RESULTS.md).

- Integrated recent discussions into nine complex concepts: reciprocal self–reality synchronization; structure from partial signals; adaptive strategy selection; reconstruction vs generation; biological/cultural evolution; resource/cognitive trade-offs; invariants vs representation; external memory/provenance graph; human–AI review.
- Derived ten operational principles and processes for intake, candidate generation, verification, dependency review, human review, and memory maintenance.
- Recorded the 3–6–9 / ABC connection narrowly: digital roots relate to residues modulo 9; no additional relation to ABC quality has been demonstrated.
- Specified a proposed comparison of fixed, context-selected, and feedback-adaptive strategies, with held-out accuracy, false pattern rate, correction after contradiction, calibration/abstention, transfer, and cost as outcomes.
- Reviewer labels: ACCEPT, CORRECT, REJECT, NEEDS_EVIDENCE, OUT_OF_SCOPE, DEFER.
- Self-audit warning: the common architecture may be a useful organizational abstraction, not a shared causal mechanism across evolution, cognition, generative models, and mathematics.
- **Status:** documentation added on research branch. The adaptive-strategy experiment is **NOT RUN**; no new performance claim is made. Main branch remains unchanged.
