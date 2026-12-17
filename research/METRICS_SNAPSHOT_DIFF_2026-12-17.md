# Historical Metrics Snapshot Diff — 2026-12-17

**Comparison type:** Exact JSON scalar-leaf comparison, expanding arrays by index; no benchmark was executed.  
**Historical public snapshot:** [NOESIS v2.0 `metrics/metrics_master.json`](https://github.com/Tracer90/synchronization-theory/blob/4243e96e5913456fcf0145c39b792dc6a69daa6a/metrics/metrics_master.json) — blob `c398374cc9da44fb0dba4021616fe853b8257d8b`.  
**Research snapshot:** [`research/metrics_master.json`](https://github.com/Tracer90/synchronization-theory/blob/483a3b1e238e9923d105847da663e9ba18455111/research/metrics_master.json) — blob `f8ecceca2e7dde7efc720c4cdf5db9497c914dae`.  
**Different scalar leaves:** 70.  
**Status:** Historical discrepancy inventory; does not determine which snapshot is correct.

The current public metrics file's later cleanup commit changes only the `dreaming.scenarios` labels relative to the original public snapshot; it does not change numeric leaves. The larger divergence is between the original public snapshot and the separate research snapshot added on 2026-07-19.

| JSON scalar path | Original public snapshot | Research snapshot |
|---|---:|---:|
| `brain.mean_ms` | `1.955` | `2.569` |
| `brain.median_ms` | `2.403` | `1.337` |
| `brain.p95_ms` | `4.463` | `11.958` |
| `brain.p99_ms` | `7.339` | `15.902` |
| `brain.max_ms` | `8.638` | `22.382` |
| `brain.throughput_ops_s` | `511.6` | `389.3` |
| `brain.mean_confidence` | `9.471` | `9.481` |
| `brain.std_confidence` | `0.346` | `0.341` |
| `brain.level_counts.HIGH` | `246` | `259` |
| `brain.level_counts.MEDIUM` | `254` | `241` |
| `optics.stage_distribution.illusion` | `54` | `39` |
| `optics.stage_distribution.integration` | `43` | `47` |
| `optics.stage_distribution.autonomy` | `66` | `64` |
| `optics.stage_distribution.loss` | `37` | `50` |
| `optics.autonomy_rate` | `0.33` | `0.32` |
| `optics.integration_rate` | `0.215` | `0.235` |
| `optics.loss_rate` | `0.185` | `0.25` |
| `optics.illusion_rate` | `0.27` | `0.195` |
| `optics.maturity_index` | `0.06` | `0.125` |
| `optics.mean_meta_awareness` | `0.561` | `0.569` |
| `optics.max_meta_awareness` | `0.995` | `1` |
| `hierarchy.mean_coherence` | `0.911` | `0.91` |
| `hierarchy.median_coherence` | `0.923` | `0.921` |
| `hierarchy.min_coherence` | `0.657` | `0.631` |
| `hierarchy.max_coherence` | `0.991` | `0.982` |
| `hierarchy.std_coherence` | `0.054` | `0.052` |
| `hierarchy.mean_gradient` | `-0.083` | `-0.08` |
| `sync.mean_ms` | `0.0142` | `0.0374` |
| `sync.p95_ms` | `0.0156` | `0.1575` |
| `sync.p99_ms` | `0.0389` | `0.2118` |
| `sync.throughput` | `70558` | `26713` |
| `vector.mean_spread` | `0.738` | `0.748` |
| `vector.max_spread` | `0.984` | `0.99` |
| `vector.mean_overall` | `6.626` | `6.662` |
| `vector.std_overall` | `1.573` | `1.584` |
| `vector.stability_index` | `0.926` | `0.925` |
| `geometry.total_patterns_detected` | `545` | `552` |
| `geometry.avg_per_run` | `1.82` | `1.84` |
| `geometry.per_10` | `18.2` | `18.4` |
| `geometry.pattern_frequency.resonance` | `72` | `75` |
| `geometry.pattern_frequency.cycles` | `72` | `69` |
| `geometry.pattern_frequency.recursion` | `72` | `61` |
| `geometry.pattern_frequency.homeostasis` | `72` | `79` |
| `geometry.pattern_frequency.phase_transition` | `67` | `65` |
| `geometry.pattern_frequency.collective_organism` | `63` | `73` |
| `geometry.pattern_frequency.emergence` | `59` | `62` |
| `observer.mean_div` | `0.574` | `0.479` |
| `observer.std_div` | `1.958` | `1.973` |
| `observer.grounded` | `0.685` | `0.65` |
| `observer.overconf` | `0.24` | `0.23` |
| `observer.underconf` | `0.075` | `0.12` |
| `bias.loss_aversion_detection_rate` | `0.23` | `0.3` |
| `bias.recency_bias_detection_rate` | `0.6` | `0.71` |
| `temporal_memory.mean_ms` | `0.0018` | `0.0022` |
| `temporal_memory.p99_ms` | `0.0041` | `0.0057` |
| `temporal_memory.throughput` | `559848` | `446748` |
| `feedback.win_rate` | `0.54` | `0.55` |
| `feedback.total_pnl` | `355.865` | `426.873` |
| `feedback.mean_win_pnl` | `8.196` | `8.218` |
| `feedback.mean_loss_pnl` | `-5.753` | `-5.301` |
| `feedback.profit_factor` | `1.425` | `1.55` |
| `dreaming.mean_ms` | `0.76` | `0.87` |
| `dreaming.p95_ms` | `3.91` | `2.66` |
| `dreaming.throughput` | `1321.5` | `1153.9` |
| `dreaming.avg_error` | `2.782` | `2.713` |
| `dreaming.scenarios[0]` | `"human_feedback"` | `"regime_change"` |
| `dreaming.scenarios[1]` | `"perfect_market"` | `"human_feedback"` |
| `dreaming.scenarios[3]` | `"regime_change"` | `"self_reflection"` |
| `dreaming.scenarios[4]` | `"edge_case"` | `"perfect_market"` |
| `dreaming.scenarios[5]` | `"self_reflection"` | `"edge_case"` |

## Interpretation guardrails

- Values are copied from immutable Git blobs; the comparison itself is not evidence that either value is valid.
- No averaging, canonical selection, or correction has been applied.
- The cause of each difference remains unknown until source implementation, fixture, environment, and run logs are recovered.
- A changed metric may reflect a changed implementation, run conditions, fixture, manual edit, or an unexplained discrepancy. Do not select among these causes without evidence.
