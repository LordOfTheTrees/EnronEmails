"""Edge semantics: bidirectional vs one-directional handling, reply-all / list explosion hooks."""

from __future__ import annotations

from typing import Any


def edge_key(sender: str, recipient: str, timestamp: Any, thread_id: Any | None) -> tuple[Any, ...]:
    """Build a stable key for parallel edges in the multigraph."""
    return (sender, recipient, timestamp, thread_id)
