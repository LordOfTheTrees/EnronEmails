"""Exclude indicted executives from training; names never enter feature pipelines."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class HoldoutSet:
    """Resolved person IDs or canonical names held out from fit — populated from external list."""

    person_ids: frozenset[str] = field(default_factory=frozenset)
