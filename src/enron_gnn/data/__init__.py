"""Corpus I/O: raw Enron maildirs / metadata paths (no content features in baseline)."""

from enron_gnn.data.archive import (
    ensure_enron_maildir,
    ensure_maildir,
    extract_enron_archive,
)
from enron_gnn.data.loaders import discover_raw_mail_roots, resolve_maildir_root

__all__ = [
    "discover_raw_mail_roots",
    "ensure_enron_maildir",
    "ensure_maildir",
    "extract_enron_archive",
    "resolve_maildir_root",
]
