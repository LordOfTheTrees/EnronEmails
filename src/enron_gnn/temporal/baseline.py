"""Personal baselines: anomaly as deviation from own history, not peers."""

from __future__ import annotations


def deviation_from_personal_baseline(
    current_value: float,
    historical_values: list[float],
) -> float | None:
    """Return simple deviation metric; ``None`` if insufficient history (no imputation)."""
    if not historical_values:
        return None
    baseline = sum(historical_values) / len(historical_values)
    return current_value - baseline
