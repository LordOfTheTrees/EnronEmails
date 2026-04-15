"""90-day rolling snapshots with weekly step; corpus focus mid-2000–late-2001."""

from __future__ import annotations

from collections.abc import Iterator
from datetime import date, timedelta


def iter_window_ranges(
    corpus_start: date,
    corpus_end: date,
    *,
    window_days: int = 90,
    step_days: int = 7,
) -> Iterator[tuple[date, date]]:
    """Yield (window_start, window_end inclusive) ranges stepping forward by ``step_days``."""
    window = timedelta(days=window_days)
    step = timedelta(days=step_days)
    start = corpus_start
    while start + window <= corpus_end:
        yield start, start + window
        start += step
