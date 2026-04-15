"""Build person-level multigraphs with edge features (volume, timestamps, latency, thread depth, CC)."""

from __future__ import annotations

import networkx as nx


def empty_person_multigraph() -> nx.MultiDiGraph:
    """Return an empty directed multigraph suitable for person nodes."""
    return nx.MultiDiGraph()
