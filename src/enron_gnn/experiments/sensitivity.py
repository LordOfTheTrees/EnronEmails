"""Single-factor ablations feeding Article 3."""

from __future__ import annotations

from enum import Enum


class SensitivityAxis(str, Enum):
    RECIPROCITY_THRESHOLD = "reciprocity_threshold"
    WINDOW_LENGTH = "window_length"
    FEATURE_GROUPS = "feature_groups"
    EDGE_WEIGHTING = "edge_weighting"
    AGGREGATION = "aggregation"
    GNN_DEPTH = "gnn_depth"
