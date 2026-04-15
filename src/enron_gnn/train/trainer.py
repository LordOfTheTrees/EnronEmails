"""Orchestration hook for experiment tracking (W&B / MLflow) and checkpoints."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class TrainingRun:
    output_dir: Path
    experiment_name: str = "enron_gnn"
