from dataclasses import dataclass

@dataclass(frozen=True)
class Spec:
    domain: str
    sign: str
    unit: str
    boundary: str

CASES = [
    ("control_integer_domain", Spec("integers", "positive", "m", "closed"), Spec("integers", "positive", "m", "closed"), False),
    ("domain_natural_for_integer_task", Spec("integers", "any", "none", "closed"), Spec("naturals", "any", "none", "closed"), True),
    ("sign_flipped", Spec("reals", "positive", "none", "open"), Spec("reals", "negative", "none", "open"), True),
    ("unit_meters_vs_cm", Spec("reals", "any", "m", "closed"), Spec("reals", "any", "cm", "closed"), True),
    ("boundary_closed_vs_open", Spec("reals", "positive", "none", "closed"), Spec("reals", "positive", "none", "open"), True),
    ("control_same_spec_2", Spec("naturals", "nonnegative", "items", "closed"), Spec("naturals", "nonnegative", "items", "closed"), False),
    ("domain_reals_vs_rationals", Spec("reals", "any", "none", "closed"), Spec("rationals", "any", "none", "closed"), True),
    ("unit_kg_vs_g", Spec("reals", "nonnegative", "kg", "closed"), Spec("reals", "nonnegative", "g", "closed"), True),
    ("control_open_interval", Spec("reals", "positive", "none", "open"), Spec("reals", "positive", "none", "open"), False),
    ("sign_any_vs_positive", Spec("reals", "any", "none", "closed"), Spec("reals", "positive", "none", "closed"), True),
    ("boundary_inclusive_vs_exclusive", Spec("integers", "nonnegative", "items", "closed"), Spec("integers", "nonnegative", "items", "open"), True),
    ("unit_seconds_vs_minutes", Spec("reals", "positive", "s", "closed"), Spec("reals", "positive", "min", "closed"), True),
]

def baseline_validator(source: Spec, encoded: Spec) -> bool:
    # Deliberately models a validator that checks only the encoded derivation,
    # not whether the encoding preserves the source task.
    return True

def fidelity_validator(source: Spec, encoded: Spec) -> bool:
    return source == encoded

baseline_tp = baseline_fp = enhanced_tp = enhanced_fp = 0
for name, source, encoded, planted_mismatch in CASES:
    base_flag = not baseline_validator(source, encoded)
    enhanced_flag = not fidelity_validator(source, encoded)
    baseline_tp += int(base_flag and planted_mismatch)
    baseline_fp += int(base_flag and not planted_mismatch)
    enhanced_tp += int(enhanced_flag and planted_mismatch)
    enhanced_fp += int(enhanced_flag and not planted_mismatch)
    assert enhanced_flag == planted_mismatch, (name, source, encoded, planted_mismatch, enhanced_flag)

positive = sum(int(case[3]) for case in CASES)
negative = len(CASES) - positive
print(f"cases={len(CASES)} planted_mismatches={positive} controls={negative}")
print(f"baseline_detection={baseline_tp}/{positive}; baseline_false_alarms={baseline_fp}/{negative}")
print(f"fidelity_rule_detection={enhanced_tp}/{positive}; fidelity_rule_false_alarms={enhanced_fp}/{negative}")
print("result=PASS (synthetic metadata unit test only; not a benchmark of an LLM or the full Cognitive Filter)")
