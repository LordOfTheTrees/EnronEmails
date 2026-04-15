"""Model interfaces so training code does not depend on a single GNN implementation."""

from __future__ import annotations

from typing import Protocol, runtime_checkable

import numpy as np


@runtime_checkable
class AnomalyScorer(Protocol):
    """Maps node index → scalar anomaly score (e.g. reconstruction error)."""

    def score_nodes(self) -> np.ndarray:
        ...
