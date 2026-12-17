# Repository Landscape Audit — Shroomy/IAC ↔ NOESIS

**Date:** 2026-12-17  
**Branch:** `research/repository-landscape-audit-dec-2026`  
**Scope:** Repository structure, research continuity, cross-repository consistency, provenance of claims/metrics, and integration gaps. This is a read-only evidence review; no tests were added or run as part of this audit.

## Executive finding

The main issue is not a missing test. The project is distributed across at least two repositories, many long-lived research branches, a packaged legacy core, portal/paper materials, and separate metrics files. The conceptual links are richer than the current single-state summary makes visible. There is no verified canonical map in the inspected materials that ties every research claim to its current implementation, evidence artifact, metric-generation source, and current status.

## 1. Repository split and identity

- `Tracer90/iac-research` is the active recovery/reproducibility workspace. Its `RESEARCH_STATE.md` explicitly describes the current direction as a research architecture / living-systems assistant and says the packaged legacy core and historical trading-related material must not be mistaken for the current research objective.
- `Tracer90/synchronization-theory` presents the wider system as **NOESIS**, with a research index spanning 11 domains and 53 claimed discoveries (31 marked implemented, 12 theoretical, 10 proposed).
- These are related but not identical scopes. The relationship needs to be explicit: which concepts are historical source material, which are active IAC hypotheses, which are implemented in the packaged core, and which are not part of the current research objective.
- The IAC root `README.md` fetch returned 404; the existing recovery log also records that no root README was found during its earlier inventory. This makes onboarding and source-of-truth discovery harder.

## 2. Concrete cross-repository metric inconsistency

Both repositories contain a `metrics_master.json` with the same 13 top-level categories, but their values differ. A structural numeric comparison found **71 differing leaf values** (including scenario ordering). This is not necessarily a bug: they may represent different runs or code versions. The problem is that the inspected files do not establish which run, code version, seed, machine, or generator produced each snapshot.

Examples:
- Synchronization throughput: IAC `26,713` vs NOESIS `70,558`.
- Synchronization mean latency: IAC `0.0374 ms` vs NOESIS `0.0142 ms`.
- Brain throughput: IAC `389.3 ops/s` vs NOESIS `511.6 ops/s`.
- Perceptual autonomy: `0.32` vs `0.33`; maturity index: `0.125` vs `0.06`.
- Observer grounded rate: `0.65` vs `0.685`; mean divergence: `0.479` vs `0.574`.
- Feedback totals and profit factor also differ, which is especially important because the current IAC research direction is not trading performance.

Sources:
- [IAC metrics](https://github.com/Tracer90/iac-research/blob/main/metrics_master.json)
- [NOESIS metrics](https://github.com/Tracer90/synchronization-theory/blob/main/metrics/metrics_master.json)
- [IAC recovery log, cross-repository section](https://github.com/Tracer90/iac-research/blob/main/RESEARCH_STATE.md)

**Required interpretation:** both metric snapshots remain UNVERIFIED as comparative evidence until tied to versioned generator scripts, inputs, seeds, environment, commands, and raw run logs. Do not silently select one as canonical or average them.

## 3. Claim-strength mismatch

The NOESIS README advertises claims including “zero hallucination by construction,” provable Lyapunov stability, and structural correspondence to physics. The IAC recovery log correctly cautions that these are project claims and are not established merely by repository structure or the presence of formal artifacts.

This is a documentation/provenance inconsistency: public-facing summaries use stronger language than the cautious research-state ledger. Each claim should be split into:
1. exact formal proposition or operational definition;
2. implementation location and version;
3. evidence type (unit/contract test, synthetic simulation, formal proof, independent reproduction, real-world evaluation);
4. what remains outside the verified scope.

A checked state-machine invariant must not be presented as proof of zero hallucinations in open-ended language generation. A structural analogy to physics must not be presented as an established physical correspondence without a precise mapping and independent evidence.

Sources:
- [NOESIS README](https://github.com/Tracer90/synchronization-theory/blob/main/README.md)
- [NOESIS research index](https://github.com/Tracer90/synchronization-theory/blob/main/research/INDEX.md)
- [IAC recovery log](https://github.com/Tracer90/iac-research/blob/main/RESEARCH_STATE.md)

## 4. Research streams that should be connected, not flattened into one score

The current branch inventory includes separate streams for:
- provenance-aware memory and append-only event history;
- dependency direction and impact traversal;
- hidden-dependency probes and nonzero-baseline masking;
- invariant retention;
- multisensory anomaly radar;
- attention / multiscale diary;
- cross-disciplinary links;
- mathematical radar and safe computation reuse;
- adaptive refinement;
- OneDrive chat triage.

These are not unrelated modules. A plausible dependency map is:

**Observation channels → anomaly vector → candidate explanation → claims with provenance → typed dependency graph → bounded verification / next observation → decision → external feedback → versioned memory update.**

Cross-cutting invariants already visible across the notes:
- failure to detect is not evidence of absence;
- provenance and context must survive compression;
- dependent conclusions should be reviewed when source facts change;
- uncertainty, contradiction, missing evidence, stale evidence, and falsification are different states;
- correlated copies of one source do not constitute independent corroboration;
- anomaly detection and verification need explicit budgets and stop rules;
- a numeric zero must retain a typed meaning and underlying provenance;
- analogies generate hypotheses but do not validate them.

This dependency map is a synthesis of existing research notes, not a claim that the full end-to-end system has been implemented.

## 5. Status gaps visible in the inspected artifacts

- The Memory A/B/C protocol explicitly says no model benchmark has been run. Its scorer validates structured traces and cannot score free-text semantic correctness by itself.
- The Multisensory Anomaly Radar document is a research proposal, not an implemented detector or evidence of improved LLM reasoning.
- The dependency-probe coverage report describes a deterministic synthetic sweep with a generated oracle. It informs probe coverage under the generated functions, not general real-world or LLM performance.
- The mathematical transfer probe reports 12/12 matches on hand-authored cases whose labels were authored alongside the prototype. Its own report correctly calls this a sanity check, not an independent benchmark.
- `RESEARCH_STATE.md` is a useful recovery log but is not yet a complete index of the many current research branches and their integration state.

## 6. Main omissions to resolve

1. **Canonical project map:** one index linking every active concept to its source document, branch, code/artifact, evidence status, dependencies, and next decision.
2. **Claim registry:** unique IDs, exact claims, provenance, scope, status, last-reviewed date, and supersession links.
3. **Metric lineage:** a manifest beside every metric snapshot with commit SHA, generator path/version, seed, environment, command, input data, and raw output location.
4. **Cross-repository ownership:** decide which repository is canonical for architecture, research claims, code, metrics, and publication language; add explicit version links between them.
5. **Status vocabulary:** harmonize terms such as proposed, implemented, contract-tested, synthetic-evaluated, formally checked, independently reproduced, and externally validated.
6. **Integration map:** show which research threads feed into the current anomaly/provenance/dependency/feedback architecture and which remain historical or speculative.
7. **Scope guard:** separate active Shroomy/IAC research from historical NOESIS/trading material without deleting potentially useful provenance.

## 7. Recommended order of work

1. Build the canonical claim-and-artifact index first; do not write new tests until the repository's evidence map is clear.
2. Reconcile the two metrics files by recovering their generators and provenance; if the origins cannot be recovered, label both snapshots as historical/unverified rather than inventing lineage.
3. Review the NOESIS index claims against the actual cited files and classify each as implemented, implemented-but-unverified, formally checked within a stated scope, synthetic-only, theoretical, or proposed.
4. Link current IAC research streams through the dependency map above, preserving uncertainty and source boundaries.
5. Only after the map is stable, choose the smallest integration gap with the highest consequence for the current research objective.

## Audit limits

This was a targeted repository-level review of the recovery log, selected branch documents, the NOESIS index/README, both metrics snapshots, branch names, and search results. It was not a complete file-by-file audit of every branch or every artifact in the packaged ZIP. No tests were run for this audit, and no scientific claim was independently validated by this review.


## Second-pass review — topology and hidden integration gaps (2026-12-17)

This pass revisited the branch inventory, the recovery log, the NOESIS README/index, the memory A/B/C protocol, and the dependency-probe report. It is still a targeted audit, not a complete checkout of every branch.

### A. The repository topology itself is part of the problem

The branch listing exposes at least 26 named branches in IAC Research, including separate streams for:
- memory retrieval A/B/C, provenance memory, append-only memory, and memory scoring;
- dependency direction, hidden-dependency probes, and nonzero-baseline masking;
- invariant retention and multisensory anomaly radar;
- adaptive refinement and mathematical transfer;
- attention/multiscale diary, cross-disciplinary links, OneDrive chat triage;
- Cognitive Filter verdict semantics and load smoke;
- CI setup, formal verification research, and landscape recovery.

A branch name proves that a line of work exists, but not that it is merged, current, compatible, or reproducible. The inspected material does not provide a complete branch-to-artifact-to-main integration ledger. This makes the visible repository look like a set of parallel projects even where the research concepts form a dependency chain.

### B. A more faithful conceptual graph

The earlier five-stage diagram is too linear. The system appears to need a graph with multiple feedback loops, not a single pipeline:

1. **Human/world interaction and raw observations** — includes embodied/environmental cues and external outcomes. These are inputs, not automatically ground truth.
2. **Perceptual attention and anomaly detection** — selects salient signals and preserves channel-specific evidence; must retain missingness, disagreement, noise, and the possibility that the chosen probes cannot see the anomaly.
3. **Claims and provenance** — every extracted fact or hypothesis links to source, time, context, transformation, and confidence/status.
4. **Typed dependency/event graph** — records support, contradiction, derivation, supersession, and dependency-impact relations; changes propagate only along justified edges.
5. **Cognitive Filter / epistemic control** — validates input, checks evidence and scope, decides answer/qualify/abstain, and uses explicit verification budgets.
6. **Action and external feedback** — decisions may generate new observations; outcomes update the evidence graph, not merely a global confidence score.
7. **Memory consolidation and retrieval** — compresses useful history but keeps pointers to source events, unresolved contradictions, and invalidated conclusions.
8. **Meta-learning / research governance** — updates procedures only from evaluated failures and held-out evidence; prevents the system from treating its own prior output as independent confirmation.

Important loops:
- feedback → revised claim/source status → dependency invalidation → targeted re-check;
- retrieval → current task context → attention/probe choice → new observation;
- error/anomaly → candidate rule change → held-out evaluation → accept/reject rule change;
- human correction ↔ model proposal, with neither side treated as an infallible oracle.

This graph is a candidate synthesis from repository documents and prior project context. It is not a statement that these eight parts already exist as one integrated implementation.

### C. The current research strands are linked by shared invariants

| Shared invariant | Research strands it connects | Failure if not integrated |
|---|---|---|
| A miss is not proof of absence | hidden-dependency probes, anomaly radar, abstention | undetected dependency is incorrectly marked absent |
| Evidence keeps its provenance and context | memory A/B/C, chat triage, Cognitive Filter, mathematical claim audit | copied or stale evidence is treated as independent/current |
| Source changes invalidate dependent conclusions | dependency graph, append-only memory, versioned claims, safe computation reuse | old results survive after assumptions change |
| Aggregates must not erase disagreement | multisensory radar, ternary state, contradiction handling, metrics comparison | opposite signals cancel and appear as zero/no change |
| Verification is budgeted and stoppable | active sampling, bounded refinement, anti-loop rules | repeated checking consumes resources without changing a decision |
| Claim scope must survive transformation | formal verification, mathematical radar, memory compression | a narrow theorem becomes a broad claim |
| Feedback must be external or independently grounded | reality synchronization, human correction, outcomes, source checks | self-consistency is mistaken for truth |
| A hypothesis is not promoted by analogy alone | cross-disciplinary links, geometry/physics mappings, visual thinking | metaphor becomes an asserted mechanism |

### D. Newly explicit documentation contradictions

1. **“Reproducible metrics” badge vs. metric lineage:** the NOESIS README labels metrics reproducible and cites seed=42, but the inspected metrics JSON does not itself identify the generator revision, exact command, runtime environment, input fixture, or raw execution log. Seed alone is insufficient to reproduce a result.
2. **Strong architecture claims vs. evidence vocabulary:** NOESIS presents zero hallucination and physical correspondences as key properties; IAC's recovery log uses a more careful evidence standard. These must be reconciled in public-facing documentation.
3. **Declared discovery inventory vs. current research direction:** the NOESIS index includes speculative physics/cosmology, financial/trading, and consciousness claims alongside formal software artifacts. The current IAC focus is a narrower epistemic architecture for context, provenance, contradictions, anomaly detection, and correction. A relationship map must preserve provenance without making every historical or speculative strand part of the active core.
4. **Research protocols exist but model-level evaluations are absent:** memory A/B/C explicitly remains a protocol draft; dependency probing is a synthetic oracle-known experiment; the mathematical transfer probe is hand-labelled; multisensory radar is still a proposal. These results are useful at different levels but cannot be collapsed into one “IAC validated” status.

### E. Revised central hypothesis (candidate, not established)

**IAC is best treated as a context-preserving correction architecture:** it maintains a revisable model of claims and dependencies, detects where current evidence is incomplete or inconsistent, chooses bounded observations/checks that can discriminate between explanations, and updates only the affected conclusions while preserving history and uncertainty.

This framing connects the current active strands more directly than treating IAC as merely a Cognitive Filter or as the full seven-layer NOESIS architecture. It also provides a testable boundary: does this architecture improve correction and scope preservation under held-out contradictory, stale, copied, incomplete, and context-shifted evidence, at an acceptable cost?

### F. Updated confidence ledger

- **Observed from repository:** two repositories; a large multi-branch IAC workspace; NOESIS has a broad cross-domain index; two metrics snapshots differ; the memory protocol explicitly says no A/B/C model benchmark has been run; dependency sweep is synthetic; mathematical transfer probe is hand-labelled.
- **Strong interpretation:** research continuity and integration metadata are currently weaker than the volume of research artifacts; the main bottleneck is traceability and synthesis, not lack of proposed mechanisms.
- **Hypothesis:** the shared core is a context-preserving correction loop built around provenance + typed dependencies + anomaly-guided bounded verification + feedback.
- **Unknown:** which branches are intended to merge, which artifacts are canonical, whether NOESIS metrics can be regenerated exactly, and whether the integrated architecture outperforms simpler baselines on independent tasks.
- **Next decisive action:** construct a claim/artifact/dependency registry from the actual files and branch diffs, then reconcile the canonical state. Do not add more mechanisms or tests until that registry exposes a concrete gap.


## Third-pass check — branch ancestry and integration risk

A direct GitHub compare against `main` confirms that the branch problem is not only naming or documentation:

| Branch | Compare to `main` | What the comparison shows |
|---|---|---|
| `research/mathematical-radar-dec-2026` | 75 commits ahead, 0 behind | A large research stack is isolated from main, including semantic/specification drift notes, mathematical transfer probe, safe reuse, dependency tests, and experiment log. |
| `experiment/multisensory-radar-benchmark-dec-2026` | 74 commits ahead, 0 behind | A large stack includes dependency probes, safe reuse, cache policy, multisensory radar, CI workflow changes, and related tests. |
| `experiment/memory-retrieval-abcs` | 11 ahead, 9 behind; diverged | Memory fixture/protocol and store changes are not a simple fast-forward from main. |
| `fix/memory-dependency-direction` | 5 ahead, 10 behind; diverged | Evidence-graph direction changes and tests live on a divergent line. |

This makes one crucial omission explicit: **the default branch is not a reliable view of the full current research state**. A file absent from `main` may exist on an active research branch; conversely, the same topic may have different revisions across divergent branches. A branch listing alone is not enough to determine which version should win.

The two large branches share a base at the current main commit but represent parallel development histories. Their file sets overlap (e.g. dependency and reuse benchmarks) and may contain duplicate or evolving implementations. I did not merge, cherry-pick, or assume equivalence. Before integration, compare overlapping files and their tests, preserve distinct experimental intent, then choose a canonical implementation deliberately.

### Revised risk ranking

1. **Critical — no canonical integrated state:** active research is split across parallel branches, some substantially ahead of `main`, with divergent memory branches.
2. **High — missing claim/artifact lineage:** concepts, implementation status, evidence quality, and metric origin are not consistently linked.
3. **High — cross-repository metric and claim mismatch:** numeric snapshots differ and public-facing NOESIS claims are stronger than the current IAC evidence ledger.
4. **High — experiment maturity is mixed:** protocols, synthetic-oracle sweeps, software contract tests, and model-level evaluations coexist but are easy to misread as one evidence class.
5. **Medium — conceptual graph is too linear:** the project needs typed evidence/dependency relationships and feedback loops, not just a layer stack or a single aggregate score.

### Safe integration rule

Do not merge the largest branch just because it has the most work. First build a file-level overlap table across `main`, `research/mathematical-radar-dec-2026`, `experiment/multisensory-radar-benchmark-dec-2026`, `experiment/memory-retrieval-abcs`, and `fix/memory-dependency-direction`. For each overlapping artifact record: purpose, latest commit, test coverage, evidence status, dependencies, and whether it supersedes another version. Then make a small integration proposal with explicit conflict resolutions.
