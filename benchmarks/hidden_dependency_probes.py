"""Perturbation probes for hidden dependencies.

Synthetic deterministic functions only. A passing probe is evidence about tested
perturbations, not a proof that a dependency is absent.
"""
from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any


def probe_dependencies(
    function: Callable[[Mapping[str, int]], int],
    inputs: Mapping[str, int],
    declared_dependencies: tuple[str, ...],
    probe_values: Mapping[str, tuple[int, ...]],
) -> dict[str, Any]:
    """Probe undeclared variables and report observed output sensitivity."""
    if not set(declared_dependencies).issubset(inputs):
        raise ValueError("declared dependencies must exist in inputs")
    baseline = function(dict(inputs))
    observed = []
    tested = []
    for name in inputs:
        if name in declared_dependencies:
            continue
        candidates = probe_values.get(name, ())
        for candidate in candidates:
            tested.append({"variable": name, "value": candidate})
            changed = dict(inputs)
            changed[name] = candidate
            value = function(changed)
            if value != baseline:
                observed.append({
                    "variable": name,
                    "from": inputs[name],
                    "to": candidate,
                    "baseline_output": baseline,
                    "probe_output": value,
                })
                break
    return {
        "baseline_output": baseline,
        "tested_probes": tested,
        "observed_hidden_dependencies": observed,
        "all_undeclared_variables_probed": all(
            name in probe_values and bool(probe_values[name])
            for name in inputs if name not in declared_dependencies
        ),
        "status": "SENSITIVITY_FOUND" if observed else "NO_SENSITIVITY_OBSERVED",
        "warning": (
            "No observed sensitivity does not prove independence; finite probes "
            "can miss conditional, masked, or interaction-only dependencies."
        ),
    }


def hidden_dependency_demo() -> dict[str, Any]:
    def linear(v: Mapping[str, int]) -> int:
        return 10 * v["x"] + v["y"]

    linear_result = probe_dependencies(
        linear, {"x": 4, "y": 1}, ("x",), {"y": (2, 9)}
    )

    # The hidden dependency activates only at y == 7. Probing 1 and 2 from
    # a baseline of 0 misses it; this is a deliberate false-negative control.
    def conditional(v: Mapping[str, int]) -> int:
        return v["x"] + (100 if v["y"] == 7 else 0)

    conditional_result = probe_dependencies(
        conditional, {"x": 4, "y": 0}, ("x",), {"y": (1, 2)}
    )
    oracle_at_seven = conditional({"x": 4, "y": 7})
    return {
        "linear_hidden_dependency": linear_result,
        "conditional_hidden_dependency": conditional_result,
        "conditional_oracle_at_y_7": oracle_at_seven,
        "conditional_probe_false_negative": (
            conditional_result["status"] == "NO_SENSITIVITY_OBSERVED"
            and oracle_at_seven != conditional_result["baseline_output"]
        ),
        "interpretation": (
            "Perturbation detects dependencies only when chosen probes activate "
            "observable effects. It is a detector, not a completeness certificate."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(hidden_dependency_demo(), indent=2))
