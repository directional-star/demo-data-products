#!/usr/bin/env python3
"""Render example artifact templates locally using placeholder values."""

from __future__ import annotations

import argparse
from pathlib import Path

from _common import EXAMPLE_ROOT, REPO_ROOT, repo_path
from render_example_artifacts import render


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--values", type=Path, default=EXAMPLE_ROOT / "artifacts" / "render-values.example.json", help="JSON object of placeholder values to use for rendering.")
    parser.add_argument("--output-dir", type=Path, default=EXAMPLE_ROOT / "artifacts" / "rendered", help="Directory for rendered files. Created unless --dry-run/--check is set.")
    parser.add_argument("--dry-run", action="store_true", help="Validate rendering without writing files.")
    parser.add_argument("--check", action="store_true", help="Alias for --dry-run used by approved validation commands.")
    parser.add_argument("--example", type=Path, default=EXAMPLE_ROOT, help="Example root to validate. Defaults to examples/marketing-customer-360.")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    example = args.example if args.example.is_absolute() else REPO_ROOT / args.example
    dry_run = args.dry_run or args.check
    values = args.values
    if values == EXAMPLE_ROOT / "artifacts" / "render-values.example.json":
        values = example / "artifacts" / "render-values.example.json"
    output_dir = args.output_dir
    if output_dir == EXAMPLE_ROOT / "artifacts" / "rendered":
        output_dir = example / "artifacts" / "rendered"
    rendered = render(values, output_dir, dry_run, example)
    action = "Would render" if dry_run else "Rendered"
    for path in rendered:
        print(f"{action}: {repo_path(path)}")


if __name__ == "__main__":
    main()
