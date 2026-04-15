#!/usr/bin/env python3
"""
Run pipeline stages. Each stage can either rebuild (discard cached outputs for that
stage) or re-run only (reuse artifacts when present; still executes the stage).

Stages 2+ are not implemented yet; flags define the contract for when they are.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


@dataclass(frozen=True)
class StageRebuild:
    """Per-stage: True = rebuild from scratch; False = use cache, re-run forward only."""

    corpus: bool = False
    graph: bool = False
    features: bool = False
    model: bool = False
    eval: bool = False

    @classmethod
    def from_args(cls, args: argparse.Namespace) -> StageRebuild:
        all_ = getattr(args, "rebuild_all", False)
        corpus = all_ or args.rebuild_corpus or getattr(args, "force_extract", False)
        return cls(
            corpus=corpus,
            graph=all_ or args.rebuild_graph,
            features=all_ or args.rebuild_features,
            model=all_ or args.rebuild_model,
            eval=all_ or args.rebuild_eval,
        )


def _ensure_src_on_path() -> None:
    src = REPO_ROOT / "src"
    if src.is_dir():
        str_src = str(src)
        if str_src not in sys.path:
            sys.path.insert(0, str_src)


def _mode_line(rebuild: bool) -> str:
    return "rebuild (drop cached outputs for this stage)" if rebuild else "re-run only (use cache if present)"


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Enron GNN - run pipeline stages. "
            "Use --rebuild-* to force recomputation; omit to reuse artifacts."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python run.py
      Keep existing maildir; later stages use cache when implemented.
  python run.py --rebuild-corpus
      Re-extract maildir (same as --force-extract).
  python run.py --rebuild-graph --rebuild-features
      Rebuild graph and features only; keep corpus and model checkpoint when implemented.
  python run.py --rebuild-all
      Rebuild every stage when implemented.
""".strip(),
    )

    g = parser.add_argument_group(
        "Rebuild flags (default: re-run only / use cache)",
        "When unset, that stage reuses saved outputs if they exist.",
    )
    g.add_argument(
        "--rebuild-corpus",
        action="store_true",
        help="Re-extract data/raw/maildir from the .tar.gz.",
    )
    g.add_argument(
        "--rebuild-graph",
        action="store_true",
        help="Rebuild multigraph from parsed mail (when implemented).",
    )
    g.add_argument(
        "--rebuild-features",
        action="store_true",
        help="Recompute node features and temporal windows (when implemented).",
    )
    g.add_argument(
        "--rebuild-model",
        action="store_true",
        help="Retrain GNN from scratch (when implemented).",
    )
    g.add_argument(
        "--rebuild-eval",
        action="store_true",
        help="Recompute metrics / rankings from scratch (when implemented).",
    )
    g.add_argument(
        "--rebuild-all",
        action="store_true",
        help="Turn on every --rebuild-* flag.",
    )
    parser.add_argument(
        "--force-extract",
        action="store_true",
        help="Alias for --rebuild-corpus.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    _ensure_src_on_path()

    from enron_gnn.config.schema import PathsConfig, RunConfig
    from enron_gnn.data import discover_raw_mail_roots, ensure_maildir

    parser = _build_parser()
    args = parser.parse_args(argv)
    rb = StageRebuild.from_args(args)

    cfg = RunConfig(paths=PathsConfig(repo_root=REPO_ROOT))

    print("Enron GNN - local run")
    print("======================\n")

    print("Stage 1 - Corpus (implemented)")
    print("  ", _mode_line(rb.corpus))
    print("  Archive:     ", cfg.paths.enron_mail_archive)
    print("  Raw dir:     ", cfg.paths.raw_data_dir)
    print("  Processed:   ", cfg.paths.processed_data_dir)
    maildir = ensure_maildir(cfg.paths, force_extract=rb.corpus)
    users = discover_raw_mail_roots(cfg.paths.raw_data_dir)
    print("  Maildir:     ", maildir)
    print("  User boxes:  ", len(users))
    print()

    print("Stage 2 - Graph construction (not implemented)")
    print("  ", _mode_line(rb.graph))
    print("  Multigraph from parsed messages, entity resolution, edge features.\n")

    print("Stage 3 - Features & temporal windows (not implemented)")
    print("  ", _mode_line(rb.features))
    print()

    print("Stage 4 - Model training (not implemented)")
    print("  ", _mode_line(rb.model))
    print()

    print("Stage 5 - Evaluation (not implemented)")
    print("  ", _mode_line(rb.eval))
    print()

    print("Done. Next: parse maildir -> messages -> graph/build.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
