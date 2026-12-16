# IAC Mathematical Transfer Probe — 2026-12-17

## Purpose
A first small executable probe connecting three proposed IAC mechanisms to mathematical case studies:
1. Preserve the theorem's scope instead of overgeneralizing.
2. Update a claim only when new evidence supports the correction.
3. Treat a verified counterexample differently from an unverified anomaly.
4. Mark cross-domain transfer as bounded/conditional rather than established.

## Cases and method
12 hand-authored synthetic cases cover scope drift, formalization provenance, evidence-based correction, counterexamples, and bounded transfer. A simple rule-based candidate is compared with a deliberately weak keyword baseline.

## Result
- Candidate rule matched the authored labels: **12/12**.
- Keyword baseline accepted unsupported or overbroad claims in **5 cases**.

This result is only a software sanity check: cases and labels were authored together, and the rule encodes assumptions similar to the labels. It does not measure an LLM, prove semantic understanding, or establish that the full Cognitive Filter works. The baseline is intentionally weak and is not a fair production comparator.

## Interpretation for IAC
The probe makes the proposed distinctions executable, but evidence for effectiveness is still absent. The next valid step is independent review of the cases and labels, then a blinded held-out set evaluated by both a plain model prompt and the Cognitive Filter prompt. Freeze labels before evaluation and record false positives, false negatives, abstentions, latency, and cost.

## Reproduction
```bash
python research/tests/iac_math_transfer_probe.py
```

## Decision
Keep the design as a small research probe; do not promote it to a validated module or expand the rule set based on this result alone.
