#!/usr/bin/env python3
"""Validate that example templates and scripts are local-only and credential-safe."""

from __future__ import annotations

import ast

from _common import (
    EXAMPLE_ROOT,
    PLACEHOLDER_PATTERN,
    SAFETY_PATTERNS,
    SCRIPTS_ROOT,
    fail,
    iter_text_files,
    pass_message,
    repo_path,
    read_text,
)

FORBIDDEN_IMPORT_ROOTS = {"snowflake", "dbt", "github", "git", "requests"}
FORBIDDEN_CALLS = {
    "subprocess.run",
    "subprocess.call",
    "subprocess.check_call",
    "subprocess.check_output",
    "subprocess.Popen",
    "os.system",
    "os.popen",
    "urllib.request.urlopen",
}


def dotted_name(node: ast.AST) -> str | None:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        parent = dotted_name(node.value)
        return f"{parent}.{node.attr}" if parent else node.attr
    return None


def validate_script_ast(path, text: str) -> list[str]:
    errors: list[str] = []
    try:
        tree = ast.parse(text, filename=str(path))
    except SyntaxError as exc:
        return [f"{repo_path(path)} is not valid Python: {exc}"]

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".", 1)[0]
                if root in FORBIDDEN_IMPORT_ROOTS:
                    errors.append(f"{repo_path(path)} imports forbidden module {alias.name!r}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".", 1)[0]
            if root in FORBIDDEN_IMPORT_ROOTS:
                errors.append(f"{repo_path(path)} imports from forbidden module {node.module!r}")
        elif isinstance(node, ast.Call):
            name = dotted_name(node.func)
            if name in FORBIDDEN_CALLS:
                errors.append(f"{repo_path(path)} uses forbidden network/shell call {name}")
    return errors


def main() -> None:
    errors = []

    if not EXAMPLE_ROOT.exists():
        errors.append(f"missing example root: {repo_path(EXAMPLE_ROOT)}")

    for path in iter_text_files(EXAMPLE_ROOT):
        text = read_text(path)
        for label, pattern in SAFETY_PATTERNS:
            for match in pattern.finditer(text):
                if PLACEHOLDER_PATTERN.search(match.group(0)):
                    continue
                errors.append(f"{repo_path(path)} contains unsafe {label}: {match.group(0)[:80]}")

    for path in sorted(SCRIPTS_ROOT.glob("*.py")):
        text = read_text(path)
        errors.extend(validate_script_ast(path, text))

    if errors:
        fail(errors)
    pass_message("templates contain placeholders only, and scripts avoid SDK imports, network calls, and shell-outs")


if __name__ == "__main__":
    main()
