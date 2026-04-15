"""Optional W&B / MLflow adapters — no-op when ``RunConfig.tracking_backend == 'none'``."""

from __future__ import annotations

from typing import Any, Literal


def log_params(backend: Literal["none", "wandb", "mlflow"], params: dict[str, Any]) -> None:
    if backend == "none":
        return
    raise NotImplementedError(f"Wire up {backend} in tracking.log_params")
