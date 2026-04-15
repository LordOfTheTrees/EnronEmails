#!/usr/bin/env python3
"""Evaluate rankings vs holdout indicted set and optional temporal event alignment."""

from __future__ import annotations

from enron_gnn.eval.validation_events import KNOWN_EVENTS


def main() -> None:
    _ = KNOWN_EVENTS
    raise SystemExit("Load scores and call eval.metrics once model outputs exist.")


if __name__ == "__main__":
    main()
