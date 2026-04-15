"""Reference dates for post-hoc temporal checks (not training boundaries)."""

from __future__ import annotations

from datetime import date

KNOWN_EVENTS: dict[date, str] = {
    date(2001, 8, 14): "Skilling resignation",
    date(2001, 10, 16): "Earnings restatement announced",
    date(2001, 10, 31): "SEC investigation opens",
    date(2001, 12, 2): "Bankruptcy filing",
}
