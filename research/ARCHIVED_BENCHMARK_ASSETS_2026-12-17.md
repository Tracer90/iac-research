# Archived Benchmark Assets — Recovery Audit (2026-12-17)

**Status:** Source/result inventory and integrity check only. No benchmark or project test was executed in this pass.

## 1. Archive located in ChatGPT Library

- File: `SHROOMY_IAC_COMPLETE_RESEARCH_ARCHIVE_QA_2026-11-30.zip`
- SHA-256: `bbbf843ee109b8c00766f9ef16528e5b07b861a8d02dbe63551533c538500b4d`
- Archive scope: `SHROOMY_IAC_FOUNDATION_HANDOFF_2026-11-30`
- Internal SHA-256 manifest: 44 listed files; **44 verified, 0 missing, 0 mismatches**.
- The archive manifest was checked against extracted file bytes. This establishes archive-internal consistency, not scientific validity of the claims or benchmark outputs.

Two additional Library archives were also materialized and inventoried:
- `Shroomy_IAC_research_handoff_2026-12-02_v3.zip`, SHA-256 `64c2e741961a59d581eb23b851719d612af5009dab39d6dd2d022ff383e9975d`.
- `Shroomy_IAC_Deep_Research_and_Test_Pack_2026-12-01.zip`, SHA-256 `65bf07ef7fd474cbdb8368267ff8538c51e40c11216d18c8a256e746786bc45a`.

These archives contain Shroomy/IAC research assets. They are **not** the missing historical NOESIS `collect_all_metrics.py` pipeline, and their metrics must not be conflated with the NOESIS `metrics_master.json` snapshots.

## 2. Preserved synthetic experiment source/results

Within the 2026-11-30 archive:

| Artifact | SHA-256 | Observed shape/status |
|---|---|---|
| `04_RESEARCH/original_experiments/multiseed_robustness_benchmark.py` | `1aa0b6c0a64e367025750f26224a6b2e35e943a8cd0c75a7c53ab5e6a67f77a8` | Source; NumPy; 30 seeds, two noise families, six scenarios, six signal methods |
| `04_RESEARCH/original_experiments/multiseed_robustness_results.csv` | `0082bc63e63eaa53e31c426e294880492669070f8835fd16d4dc6e09e6ec7bf6` | 72 aggregate rows; contains thresholds, FPR, power and approximate intervals |
| `04_RESEARCH/original_experiments/triad_hybrid_benchmark.py` | `1a53aa6e6849385fac6f5bf9b64f4af640ad84bf5d981085637fd27ffdfaf387` | Source |
| `04_RESEARCH/original_experiments/triad_hybrid_benchmark_results.csv` | `00a7603767f1e372ca32c47de6ffa050d2fa0e73fdc63b52cf9e8ca490369a4d` | 144 rows |
| `04_RESEARCH/original_experiments/triad_change_detection_experiment.py` | `e0a705f038393c8873be4842f67b71abe60ff5cd4ceddd1d604476e59f89f21b` | Source |
| `04_RESEARCH/original_experiments/triad_change_detection_results.csv` | `f06de12f76dd5b13e0a9126dd4a5e819ff800c2b3420d8c13f2ac12b5a2e8ff5` | 9 rows |
| `04_RESEARCH/zero_axis_temporal_experiment.py` | `66b8e4d16ac53e3fcae2445739dbd836f0276165a56b9a549b11a77f96258e10` | Source |
| `04_RESEARCH/zero_axis_temporal_experiment_results.json` | `bb013ecfbc5396c092b67db67cd1ad462cb979840754bc2939a29f3a6f093006` | Stored aggregate result |

## 3. What the existing multi-seed experiment actually says

The archived report describes a synthetic comparison of mean difference, CUSUM/bridge-like scan, sign-only, ternary deadzone, magnitude-scale, and hybrid signals across Gaussian and Student-t noise with six change scenarios. The script sets 30 seeds, 1,200 null and 1,200 alternative sequences per seed/condition, and calibrates thresholds on null sequences within each seed/condition.

The report's own valid interpretation is conditional:
- No method is universally best.
- Magnitude matters for scale changes; sign alone does not capture every anomaly class.
- A hybrid broadens signal coverage but does not automatically outperform each component.
- Synthetic statistical detection results do not establish factuality or LLM improvement.

### Reproducibility caveat

The CSV has 72 rows matching the documented grid (2 families × 6 scenarios × 6 methods). The script and CSV are preserved together, and the archive manifest verifies their bytes. **The benchmark was not re-executed here**, so the stored CSV has not yet been independently regenerated from the stored script in this pass. Its statistical conclusions remain archived reported results pending a clean rerun.

The report also uses approximate normal intervals over 30 seed-level values; these are not bootstrap intervals and do not guarantee nominal coverage. Thresholds are recalibrated per seed and condition, so the results do not directly define one transferable production threshold.

## 4. Control improvements suggested by the recovered assets

Use this archive as a source of known benchmark patterns, not as the new global metric source.

1. Preserve the script, raw aggregate output, archive hash, internal manifest, environment and run command together.
2. On the next authorized benchmark run, regenerate into a new output file and compare every CSV cell to the stored result. Record the first mismatch rather than overwriting the baseline.
3. Split calibration and evaluation seeds. The historical per-seed threshold calibration is useful for controlled comparison but optimistic for threshold transfer.
4. Add an explicit run manifest and code/fixture hashes for every future experiment.
5. Keep separate evidence labels: source integrity, result-file integrity, successful rerun, statistical validity, external generalization. Passing one layer must not imply the next.
6. Keep these Shroomy/IAC synthetic detector results separate from the NOESIS legacy metrics until the latter's generator and lineage are independently recovered.

## 5. Relationship to the NOESIS metrics investigation

The missing NOESIS collector and runtime sources were not found in the reachable trees of the two connected GitHub repositories. The Shroomy/IAC archives do contain independent benchmark code/results, but they do not establish the provenance of the NOESIS JSON values.

See:
- [Metrics provenance recovery plan](METRICS_PROVENANCE_RECOVERY.md)
- [Exact historical NOESIS snapshot diff](METRICS_SNAPSHOT_DIFF_2026-12-17.md)

**Next action:** retain this recovered benchmark inventory, then choose a controlled rerun of one archived synthetic benchmark only after the user authorizes execution. Do not mix it into the legacy NOESIS metric series.
