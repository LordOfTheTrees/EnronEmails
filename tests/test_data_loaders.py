"""Maildir discovery without touching the real multi-GB archive."""

from __future__ import annotations

from pathlib import Path

from enron_gnn.data.loaders import discover_raw_mail_roots, resolve_maildir_root


def test_resolve_maildir_nested(tmp_path: Path) -> None:
    maildir = tmp_path / "maildir"
    (maildir / "alice").mkdir(parents=True)
    assert resolve_maildir_root(tmp_path) == maildir


def test_resolve_maildir_when_passed_root(tmp_path: Path) -> None:
    maildir = tmp_path / "maildir"
    maildir.mkdir()
    assert resolve_maildir_root(maildir) == maildir


def test_discover_user_folders(tmp_path: Path) -> None:
    raw = tmp_path / "data" / "raw"
    m = raw / "maildir"
    (m / "zed").mkdir(parents=True)
    (m / "amy").mkdir(parents=True)
    assert discover_raw_mail_roots(raw) == [m / "amy", m / "zed"]
