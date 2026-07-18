#!/usr/bin/env python3
"""Validate the worked example is extensible and complete enough for CoCo skill use."""

from __future__ import annotations

from _common import (
    EXPECTED_SKILL_PATHS,
    EXAMPLE_ROOT,
    MEDALLION_LAYERS,
    collect_templates,
    fail,
    parse_frontmatter,
    pass_message,
    placeholders_in,
    repo_path,
    read_text,
)

REQUIRED_PATHS = (
    "spec.md",
    "issue-plan.md",
    "pr-description.md",
    "standards-checklist.md",
    "dbt/dbt_project.yml",
    "dbt/models/schema.yml",
    "dbt/models/bronze/brz_crm_contacts.sql",
    "dbt/models/bronze/brz_campaign_sends.sql",
    "dbt/models/bronze/brz_orders.sql",
    "dbt/models/silver/slv_customer_identity.sql",
    "dbt/models/silver/slv_campaign_engagement.sql",
    "dbt/models/silver/slv_order_summary.sql",
    "dbt/models/gold/gld_customer_360.sql",
    "templates/snowflake/customer_360_ddl.sql.template",
    "templates/openflow/ingestion-flow.yaml.template",
    "templates/tasks/customer_360_refresh.sql.template",
    "templates/semantic/customer_360_semantic_model.yaml.template",
    "templates/observability/customer_360_checks.yaml.template",
    "artifacts/render-values.example.json",
)

EXPECTED_TEMPLATE_PATHS = tuple(
    path for path in REQUIRED_PATHS if path.startswith("templates/")
)


def main() -> None:
    errors: list[str] = []

    for relative in REQUIRED_PATHS:
        path = EXAMPLE_ROOT / relative
        if not path.exists():
            errors.append(f"missing required path: {repo_path(path)}")

    spec_path = EXAMPLE_ROOT / "spec.md"
    if spec_path.exists():
        frontmatter, body = parse_frontmatter(spec_path)
        skills = frontmatter.get("skills", [])
        for skill_path in EXPECTED_SKILL_PATHS:
            if skill_path not in skills and skill_path not in body:
                errors.append(f"spec.md should reference expected skill path {skill_path}")

    for layer in MEDALLION_LAYERS:
        layer_dir = EXAMPLE_ROOT / "dbt" / "models" / layer
        if not layer_dir.exists() or not any(layer_dir.glob("*.sql")):
            errors.append(f"missing dbt SQL files for medallion layer: {layer}")
        for model in layer_dir.glob("*.sql") if layer_dir.exists() else []:
            if f"medallion: {layer}" not in read_text(model).lower():
                errors.append(f"{repo_path(model)} missing medallion label for {layer}")

    template_paths = {repo_path(path) for path in collect_templates()}
    expected_template_paths = {repo_path(EXAMPLE_ROOT / relative) for relative in EXPECTED_TEMPLATE_PATHS}
    missing_templates = expected_template_paths - template_paths
    extra_missing_message = ", ".join(sorted(missing_templates))
    if missing_templates:
        errors.append(f"missing expected platform templates: {extra_missing_message}")
    for template in collect_templates():
        if not placeholders_in(read_text(template)):
            errors.append(f"{repo_path(template)} should contain ${'{'}PLACEHOLDER{'}'} values")

    if errors:
        fail(errors)
    pass_message("example paths, medallion layers, placeholders, and expected skill references are present")


if __name__ == "__main__":
    main()
