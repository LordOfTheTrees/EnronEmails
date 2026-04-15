#!/usr/bin/env python3
"""Ensure the corpus is extracted and report maildir stats (graph build TBD)."""

from __future__ import annotations

from enron_gnn.config.schema import RunConfig
from enron_gnn.data import discover_raw_mail_roots, ensure_maildir


def main() -> None:
    cfg = RunConfig()
    maildir = ensure_maildir(cfg.paths)
    users = discover_raw_mail_roots(cfg.paths.raw_data_dir)
    print(f"Maildir root: {maildir}")
    print(f"User mailboxes: {len(users)}")
    print("Next: implement graph construction from parsed messages.")


if __name__ == "__main__":
    main()
