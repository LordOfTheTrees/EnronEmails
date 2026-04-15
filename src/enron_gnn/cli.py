"""Entry point: ``enron-gnn`` console script (subcommands added as pipelines land)."""

from __future__ import annotations

import argparse


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="enron-gnn")
    parser.add_argument("--version", action="version", version="enron-gnn 0.1.0")
    parser.parse_args(argv)


if __name__ == "__main__":
    main()
