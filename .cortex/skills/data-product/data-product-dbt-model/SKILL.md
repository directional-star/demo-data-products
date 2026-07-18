---
name: data-product-dbt-model
description: Skill for designing dbt model layers, contracts, naming, and transformation patterns for a CoCo data product.
---

# dbt Model Skill

Use this skill when proposing or editing transformation design.

## dbt design standards

- Sources represent external contracts; staging models perform light renaming and typing.
- Intermediate models isolate reusable business logic.
- Marts expose stable facts, dimensions, and aggregates at documented grain.
- Semantic models and metrics reference governed marts, not raw tables.
- Model names should reveal layer and entity, for example `stg_billing__invoice`, `int_orders__deduped`, `fct_subscription_revenue`.

## Snowflake-aware modeling

- Prefer explicit casts and timestamps in UTC.
- Avoid `select *` in shared models.
- Use incremental materialization only when the unique key and update predicate are known.
- Document clustering or search optimization only when justified by query patterns.

## Artifacts

Use `templates/model-contract.yml` and `templates/model-sql.sql` as implementation references. They are templates only.
