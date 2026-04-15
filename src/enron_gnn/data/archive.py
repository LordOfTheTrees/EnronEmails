"""Extract the public Enron ``maildir`` tree from ``enron_mail_*.tar.gz`` into ``data/raw``."""

from __future__ import annotations

import sys
import tarfile
from pathlib import Path

from enron_gnn.config.env_paths import default_enron_mail_archive
from enron_gnn.config.schema import PathsConfig

MAILDIR_TOP = "maildir"


def default_enron_archive_path() -> Path:
    """Same as ``PathsConfig.enron_mail_archive`` default (kept for callers that avoid config)."""
    return default_enron_mail_archive().resolve()


def maildir_root_from_raw_dir(raw_data_dir: Path) -> Path:
    """``data/raw/maildir`` after extraction."""
    return raw_data_dir / MAILDIR_TOP


def _maildir_looks_ready(maildir: Path) -> bool:
    if not maildir.is_dir():
        return False
    return any(maildir.iterdir())


def extract_enron_archive(archive: Path, raw_data_dir: Path) -> Path:
    """Extract ``archive`` into ``raw_data_dir`` and return the ``maildir`` root path."""
    if not archive.is_file():
        msg = f"Enron archive not found: {archive}"
        raise FileNotFoundError(msg)

    raw_data_dir.mkdir(parents=True, exist_ok=True)
    destination = maildir_root_from_raw_dir(raw_data_dir)

    with tarfile.open(archive, "r:gz") as tar:
        if sys.version_info >= (3, 12):
            tar.extractall(path=raw_data_dir, filter="data")
        else:
            tar.extractall(path=raw_data_dir)

    if not _maildir_looks_ready(destination):
        msg = f"Extraction finished but {destination} is missing or empty."
        raise RuntimeError(msg)
    return destination


def ensure_enron_maildir(
    *,
    archive: Path,
    raw_data_dir: Path,
    force_extract: bool = False,
) -> Path:
    """Return ``maildir`` root, extracting the archive once if needed."""
    destination = maildir_root_from_raw_dir(raw_data_dir)
    if not force_extract and _maildir_looks_ready(destination):
        return destination.resolve()
    if force_extract and destination.is_dir():
        import shutil

        shutil.rmtree(destination)
    return extract_enron_archive(archive, raw_data_dir).resolve()


def ensure_maildir(paths: PathsConfig, *, force_extract: bool = False) -> Path:
    """Extract once if needed; return resolved ``maildir`` root."""
    return ensure_enron_maildir(
        archive=paths.enron_mail_archive,
        raw_data_dir=paths.raw_data_dir,
        force_extract=force_extract,
    )
