"""Primary: AUPRC; secondary: AUROC (avoid fixed-threshold F1)."""

from __future__ import annotations

import numpy as np
from sklearn.metrics import average_precision_score, roc_auc_score


def auprc_auroc(y_true: np.ndarray, scores: np.ndarray) -> tuple[float, float]:
    """Return (AUPRC, AUROC). Raises if only one class present."""
    y = np.asarray(y_true).astype(int)
    s = np.asarray(scores, dtype=float)
    return average_precision_score(y, s), roc_auc_score(y, s)
