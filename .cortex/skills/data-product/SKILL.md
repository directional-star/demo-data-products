---
name: data-product
description: Parent skill for designing and delivering CoCo data products with nested standards, specification, ingestion, modeling, testing, orchestration, semantics, observability, and PR delivery skills.
---

# Data Product Parent Skill

Use this parent skill when work touches a data product from idea through delivery. Prefer the nested skills below rather than inventing ad hoc process.

## Nested skill order

1. `data-product-standards` — shared architecture, safety, and engineering guardrails.
2. `data-product-grill-spec` — write or refine the product contract/specification.
3. `data-product-openflow-ingest` — plan ingestion patterns and contracts.
4. `data-product-dbt-model` — design transform models and dbt project conventions.
5. `data-product-quality-tests` — define data quality, contract, and regression tests.
6. `data-product-orchestrate-tasks` — describe local-safe task orchestration and runbooks.
7. `data-product-semantic-view` — publish semantic and consumption interfaces.
8. `data-product-observability` — define freshness, lineage, SLIs, and incident signals.
9. `data-product-delivery-pr` — prepare reviewable delivery artifacts.

## Safety rules

- Do not run live Snowflake, GitHub, dbt Cloud, warehouse, or network commands from these skills.
- Any production action must be written as a manual checklist or template for a human operator.
- Keep generated artifacts reviewable, deterministic, and source-controlled.
- Validate locally only through repository scripts such as `python scripts/data-product-skills/validate-coco-skills.py` when present.

## Architecture principles

- Use medallion architecture: bronze/raw fidelity, silver/conformed quality, gold/product-ready marts and semantic views.
- Apply Martin Fowler-style engineering practices: small cohesive modules, refactoring discipline, automated checks, evolutionary design, clear boundaries, and continuous integration readiness.
- Prefer Snowflake best practices in design notes: explicit schemas, least privilege, clustering only with evidence, controlled task ownership, warehouse sizing guidance, tagging, masking where needed, and cost-aware queries.
- Prefer dbt best practices: source declarations, staging/intermediate/mart layers, tests close to models, contracts for shared marts, incremental models with clear predicates, documentation, exposures, and semantic metrics.
