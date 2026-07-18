---
name: data-product-standards
description: Standards for safe, maintainable CoCo data products using medallion architecture, Snowflake, dbt, and disciplined engineering practices.
---

# Data Product Standards

Apply these standards before changing or proposing any data product artifact.

## Medallion architecture

- **Bronze:** immutable or append-only raw capture, source metadata, load timestamps, no business logic beyond safe parsing.
- **Silver:** conformed entities, deduplication, normalized naming, quality filters, audited transformations.
- **Gold:** product-facing facts, dimensions, aggregates, semantic views, and governed consumption contracts.

## Engineering practices

- Make small, reversible changes with explicit intent.
- Separate specification, implementation, validation, and delivery concerns.
- Favor simple composable modules over clever pipelines.
- Treat schemas and tests as executable design documentation.
- Refactor when product language or source behavior changes; avoid hidden coupling.

## Snowflake guidance

- Use role- and schema-based separation for raw, conformed, and product layers.
- Prefer explicit column lists, deterministic casts, UTC timestamps, and stable surrogate keys.
- Plan masking, row access, object tags, and retention in the spec before implementation.
- Document warehouse sizing assumptions and cost-sensitive joins; do not create live objects from this skill.

## dbt guidance

- Use `sources`, `staging`, `intermediate`, `marts`, `semantic_models`, and `exposures` intentionally.
- Add generic tests for not-null, uniqueness, accepted values, relationships, and freshness where applicable.
- Use contracts on shared marts and semantic outputs.
- Keep incremental model predicates clear and idempotent.

## Safety

All commands in examples must be local-only validation or formatting. Live dbt/Snowflake/GitHub operations belong only in manual templates.
