#!/usr/bin/env python3
"""Run the full local-only data product skills validation suite."""

from __future__ import annotations

import importlib.util
import py_compile
from pathlib import Path

from _common import SCRIPTS_ROOT, fail, pass_message

VALIDATORS = (
    "validate-coco-extensibility.py",
    "validate-coco-skills.py",
    "validate-template-safety.py",
)


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main() -> None:
    errors: list[str] = []
    for validator in VALIDATORS:
        path = SCRIPTS_ROOT / validator
        try:
            load_module(path).main()
        except SystemExit as exc:
            if exc.code:
                errors.append(f"{validator} failed with exit code {exc.code}")
        except Exception as exc:  # noqa: BLE001 - validator wrapper should summarize all failures
            errors.append(f"{validator} failed: {exc}")

    for script in sorted(SCRIPTS_ROOT.glob("*.py")):
        try:
            py_compile.compile(str(script), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(str(exc))

    if errors:
        fail(errors)
    pass_message("all local data product skill validations passed")


if __name__ == "__main__":
    main()
