"""Smoke test: package imports without torch extras."""

from enron_gnn.config.schema import RunConfig
from enron_gnn.eval.validation_events import KNOWN_EVENTS
from enron_gnn.temporal.windows import iter_window_ranges
from datetime import date


def test_run_config_defaults() -> None:
    cfg = RunConfig()
    assert cfg.temporal.window_days == 90
    assert cfg.temporal.step_days == 7


def test_known_events_count() -> None:
    assert len(KNOWN_EVENTS) == 4


def test_iter_windows() -> None:
    ranges = list(
        iter_window_ranges(date(2000, 1, 1), date(2000, 4, 1), window_days=30, step_days=30)
    )
    assert len(ranges) >= 2
