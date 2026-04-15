"""Locate user-level maildirs under the extracted Enron ``maildir`` tree."""

from __future__ import annotations

from pathlib import Path

from enron_gnn.data.archive import MAILDIR_TOP


def resolve_maildir_root(raw_data_dir: Path) -> Path | None:
    """Return ``.../maildir`` if present; if ``raw_data_dir`` is already ``maildir``, return it."""
    raw_data_dir = Path(raw_data_dir)
    nested = raw_data_dir / MAILDIR_TOP
    if nested.is_dir():
        return nested
    if raw_data_dir.name == MAILDIR_TOP and raw_data_dir.is_dir():
        return raw_data_dir
    return None


def discover_raw_mail_roots(raw_data_dir: Path) -> list[Path]:
    """Return one path per user (direct children of ``maildir``), sorted by name."""
    root = resolve_maildir_root(raw_data_dir)
    if root is None:
        return []
    return sorted(p for p in root.iterdir() if p.is_dir())
