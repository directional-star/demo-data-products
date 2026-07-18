#!/usr/bin/env python3
"""Validate CoCo-style frontmatter, worked-example artifacts, and local rendering."""

from __future__ import annotations

import tempfile
from pathlib import Path
import re

from _common import EXAMPLE_ROOT, MEDALLION_LAYERS, REPO_ROOT, fail, parse_frontmatter, pass_message, repo_path, read_text
from render_example_artifacts import render_example_artifacts

REQUIRED_MARKDOWN = {
    "spec.md": "data-product-spec",
    "issue-plan.md": "issue-plan",
    "pr-description.md": "pr-description",
    "standards-checklist.md": "standards-checklist",
}

REQUIRED_PHRASES = {
    "issue-plan.md": ("Acceptance criteria", "bronze", "silver", "gold"),
    "pr-description.md": ("Summary", "Validation", "Safety notes"),
    "standards-checklist.md": ("Security and governance", "Observability", "Medallion layers"),
}


def validate_parent_skill_routes(errors: list[str]) -> None:
    skill_root = REPO_ROOT / ".cortex" / "skills" / "data-product"
    discovered = set()
    for skill_file in skill_root.rglob("SKILL.md"):
        frontmatter, _ = parse_frontmatter(skill_file)
        name = frontmatter.get("name")
        if isinstance(name, str):
            discovered.add(name)
    parent = skill_root / "SKILL.md"
    _, body = parse_frontmatter(parent)
    for referenced in re.findall(r"`(data-product[^`]+)`", body):
        if referenced not in discovered:
            errors.append(f"{repo_path(parent)} references missing skill name: {referenced}")


def validate_skill_template_references(errors: list[str]) -> None:
    skill_root = REPO_ROOT / ".cortex" / "skills" / "data-product"
    for skill_file in skill_root.rglob("SKILL.md"):
        _, body = parse_frontmatter(skill_file)
        for reference in re.findall(r"`(templates/[^`]+)`", body):
            target = skill_file.parent / reference
            if not target.exists():
                errors.append(f"{repo_path(skill_file)} references missing template: {reference}")


def validate_example_contract_consistency(errors: list[str]) -> None:
    text_paths = [EXAMPLE_ROOT / "spec.md", EXAMPLE_ROOT / "issue-plan.md"]
    combined = "\n".join(read_text(path).lower() for path in text_paths if path.exists())
    forbidden_without_models = ("web_events", "web events", "consent state")
    for phrase in forbidden_without_models:
        if phrase in combined:
            errors.append(f"marketing customer 360 contract references unsupported scope: {phrase}")
    project = EXAMPLE_ROOT / "dbt" / "dbt_project.yml"
    if project.exists() and "+materialized: incremental" in read_text(project):
        errors.append(f"{repo_path(project)} uses incremental materialization without explicit example incremental predicates")


def main() -> None:
    errors: list[str] = []

    validate_parent_skill_routes(errors)
    validate_skill_template_references(errors)
    validate_example_contract_consistency(errors)

    for relative, expected_kind in REQUIRED_MARKDOWN.items():
        path = EXAMPLE_ROOT / relative
        if not path.exists():
            errors.append(f"missing markdown file: {repo_path(path)}")
            continue
        frontmatter, body = parse_frontmatter(path)
        if frontmatter.get("kind") != expected_kind:
            errors.append(f"{repo_path(path)} frontmatter kind should be {expected_kind!r}")
        if not frontmatter.get("title"):
            errors.append(f"{repo_path(path)} frontmatter requires title")
        layers = frontmatter.get("medallion_layers")
        if layers != list(MEDALLION_LAYERS):
            errors.append(f"{repo_path(path)} frontmatter medallion_layers should be bronze, silver, gold")
        for phrase in REQUIRED_PHRASES.get(relative, ()): 
            if phrase not in body:
                errors.append(f"{repo_path(path)} missing required phrase: {phrase}")

    dbt_schema = EXAMPLE_ROOT / "dbt" / "models" / "schema.yml"
    if dbt_schema.exists():
        schema_text = read_text(dbt_schema).lower()
        for layer in MEDALLION_LAYERS:
            if f"{layer} layer" not in schema_text:
                errors.append(f"{repo_path(dbt_schema)} should describe the {layer} layer")
    else:
        errors.append(f"missing {repo_path(dbt_schema)}")

    try:
        with tempfile.TemporaryDirectory(prefix="customer-360-render-") as directory:
            rendered = render_example_artifacts(output_dir=Path(directory), dry_run=False)
            if len(rendered) < 5:
                errors.append("rendered fewer than five example artifacts")
            for path in rendered:
                if not path.exists():
                    errors.append(f"render did not create expected artifact: {path}")
    except Exception as exc:  # validators should report, not traceback, for expected failures
        errors.append(f"rendering example artifacts failed: {exc}")

    if errors:
        fail(errors)
    pass_message("CoCo frontmatter, skill artifacts, dbt metadata, and rendering are valid")


if __name__ == "__main__":
    main()
