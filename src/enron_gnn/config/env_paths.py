"""Filesystem defaults that can be overridden with ``ENRON_MAIL_ARCHIVE``."""

from __future__ import annotations

import os
from pathlib import Path


def default_enron_mail_archive() -> Path:
    """Prefer ``ENRON_MAIL_ARCHIVE``; otherwise the local dataset path you provided."""
    env = os.environ.get("ENRON_MAIL_ARCHIVE")
    if env:
        return Path(env).expanduser()
    return Path(r"E:\Datasets\enron_mail_20150507.tar.gz")
