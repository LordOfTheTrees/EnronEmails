"""Typed defaults aligned with `enron_gnn_architecture.md` (temporal windows, no-imputation policy)."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Literal

from enron_gnn.config.env_paths import default_enron_mail_archive


@dataclass(frozen=True)
class TemporalConfig:
    """Rolling snapshot parameters."""

    window_days: int = 90
    step_days: int = 7
    min_active_days_in_window: int = 90


@dataclass(frozen=True)
class GraphBuildConfig:
    """Multigraph and reciprocity-related construction choices (thresholds TBD empirically)."""

    preserve_multigraph: bool = True
    reciprocity_min_exchanges: int | None = None  # set after sensitivity analysis


@dataclass(frozen=True)
class PathsConfig:
    """Standard data layout under the repo root."""

    repo_root: Path = field(default_factory=lambda: Path.cwd())
    enron_mail_archive: Path = field(default_factory=default_enron_mail_archive)
    raw_data_dir: Path | None = None
    processed_data_dir: Path | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self, "repo_root", Path(self.repo_root).expanduser().resolve()
        )
        if self.raw_data_dir is None:
            object.__setattr__(self, "raw_data_dir", self.repo_root / "data" / "raw")
        if self.processed_data_dir is None:
            object.__setattr__(
                self, "processed_data_dir", self.repo_root / "data" / "processed"
            )
        object.__setattr__(
            self,
            "enron_mail_archive",
            Path(self.enron_mail_archive).expanduser().resolve(),
        )
        object.__setattr__(self, "raw_data_dir", Path(self.raw_data_dir).resolve())
        object.__setattr__(
            self, "processed_data_dir", Path(self.processed_data_dir).resolve()
        )


@dataclass(frozen=True)
class RunConfig:
    """Top-level bundle for scripts and experiments."""

    temporal: TemporalConfig = field(default_factory=TemporalConfig)
    graph: GraphBuildConfig = field(default_factory=GraphBuildConfig)
    paths: PathsConfig = field(default_factory=PathsConfig)
    feature_groups: tuple[
        Literal["topology", "temporal", "behavioral", "content_derived"], ...
    ] = ("topology", "temporal", "behavioral")
    tracking_backend: Literal["none", "wandb", "mlflow"] = "none"
