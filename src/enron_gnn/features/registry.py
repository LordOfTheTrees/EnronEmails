"""Feature groups for staged ablations (topology → temporal → behavioral → content-derived)."""

from __future__ import annotations

from enum import Enum


class FeatureGroup(str, Enum):
    TOPOLOGY = "topology"
    TEMPORAL = "temporal"
    BEHAVIORAL = "behavioral"
    CONTENT_DERIVED = "content_derived"
