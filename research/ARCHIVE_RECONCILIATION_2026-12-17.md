# Shroomy/IAC archive reconciliation — 2026-12-17

## Purpose and scope

Reconcile the 2026-12-01 and 2026-12-02 research packages against the previously inventoried 2026-11-30 archive. This is a static archive inspection only. No tests, benchmarks, model calls, or project code were executed in this pass.

## Archive identity

| Archive | SHA-256 | Contents / role |
|---|---|---|
| `SHROOMY_IAC_COMPLETE_RESEARCH_ARCHIVE_QA_2026-11-30.zip` | `bbbf843ee109b8c00766f9ef16528e5b07b861a8d02dbe63551533c538500b4d` | 58 ZIP entries; core, tests, research, synthetic anomaly/change-detection benchmarks, provenance folder |
| `Shroomy_IAC_Deep_Research_and_Test_Pack_2026-12-01.zip` | `65bf07ef7fd474cbdb8368267ff8538c51e40c11216d18c8a256e746786bc45a` | 5 ZIP entries; literature review, foundation note, 36-case Relation Filter pilot benchmark in CSV/JSON |
| `Shroomy_IAC_research_handoff_2026-12-02_v3.zip` | `64c2e741961a59d581eb23b851719d612af5009dab39d6dd2d022ff383e9975d` | 16 ZIP entries; concept model, self-application design, local Cognitive Filter audit, synthetic routing experiment |

The 2026-11-30 archive's internal SHA-256 manifest was previously checked: 44 listed files, 44 verified, 0 missing, 0 mismatches. The two later archives do not provide an equivalent complete per-file SHA-256 manifest in their root metadata; their ZIP-level hashes above identify the inspected archive bytes, not each extracted file's historical origin.

## New findings

### 1. Three different evidence classes must remain separate

- **Synthetic statistical anomaly/change detection:** the 2026-11-30 archive includes multi-seed CSV results and scripts. They are not LLM factuality results. The archived results were not rerun in this pass.
- **Synthetic routing:** the 2026-12-02 handoff's `synthetic_routing_results.json` explicitly labels itself `SYNTHETIC_TOY_EXPERIMENT_NOT_REAL_LLM`, seed `20261202`, 6,000 training examples and 12,000 test examples per policy. Its reported values are illustrative under hand-coded success probabilities and costs; they do not establish real-model routing gains.
- **Relation Filter benchmark:** the 2026-12-01 package has 36 manually constructed cases with expected labels and rationales. The README explicitly says this is a proposed benchmark, not an LLM experiment. No model evaluation results are included.

Do not pool these results or describe them collectively as evidence that Shroomy/IAC improves real LLM accuracy.

### 2. A historical Cognitive Filter audit records real gaps, not just passing checks

`source_audits/COGNITIVE_FILTER_LOCAL_AUDIT_RU.json` in the 2026-12-02 archive reports 11/14 checks passing against the then-audited implementation. The three recorded failures are material:

- caller-controlled `verified=True` plus truthy evidence could pass a verification-required path;
- structural validation accepted a false factual claim without evidence;
- compression dropped custom diagnostic fields when recognized fields were also present.

A later hardening report in the same archive describes fixes and separate tests for trust boundaries, claim binding, evidence IDs, abstention, and unknown-field preservation. These records are historical snapshots, not proof that the currently deployed code has those fixes. To establish current status, identify the exact source revision and rerun the relevant tests against that revision.

### 3. Contract-test counts are not interchangeable

The 2026-12-02 manifest records 8 architecture contract tests and separately describes 10/10 concept-model schema tests. Its report also includes other historical test counts from distinct suites and iterations. These counts must not be added together as if they were independent cases. Preserve suite name, source revision, command, environment, timestamp, and output separately.

### 4. Persistent self-application is a specification, not an implementation

The 2026-12-02 manifest explicitly labels `RESEARCH_PERSISTENT_SELF_APPLICATION_RU.md` as `specification_not_implemented`. Treat the loop design as a proposal until linked to implementation and tested behavior.

## Control improvements recommended

1. **Keep one canonical registry of artifacts**, but do not designate one historical metrics snapshot as truth solely because it is newer or more complete.
2. **For every result, record a run manifest** containing:
   - artifact/result ID and epistemic class (static audit, synthetic experiment, mock-verifier test, real-model test);
   - source repository, branch, commit SHA, file SHA-256;
   - exact command and working directory;
   - Python/runtime and dependency versions;
   - seed(s), configuration, dataset/fixture hash and split;
   - start/end timestamps and exit status;
   - raw stdout/stderr or logs, result-file hash, and comparison target;
   - whether the run was executed now, inherited from an archive, or only described in documentation.
3. **Never overwrite archived baselines.** Store reruns as new versioned results and produce a diff.
4. **Use status labels precisely:** `documented`, `archived-unrerun`, `reproduced`, `diverged`, `blocked`, `not-implemented`. A passing schema/contract test is not a semantic accuracy result.
5. **Do not rerun broad test suites just to create activity.** The next useful execution, when authorized, is a small reproducibility check of one selected archived benchmark: verify source/results pairing, run in a clean environment, compare outputs, and capture the full run manifest.

## Limits

This is a bounded inspection of three supplied archives and their recorded metadata. It does not establish that these are all project artifacts, that historical code was ever deployed, or that the latest repository code matches the archived versions. No local LLM was run; no benchmark was executed.
