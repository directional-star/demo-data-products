# Best Practices and Coding Standards

## General standards

- Prefer simple, readable transformations over clever SQL.
- Make model grain explicit in names, descriptions, and tests.
- Keep business definitions close to the model that implements them.
- Avoid hidden logic in BI tools when it belongs in governed transformations.
- Use version control, peer review, and automated checks for all production changes.
- Include stakeholder-facing documentation for every Gold data product.

## Naming conventions

Example patterns:

| Asset type | Pattern | Example |
| --- | --- | --- |
| Source | `source_system__object` | `crm__contacts` |
| Staging | `stg_<source>__<object>` | `stg_crm__contacts` |
| Silver entity | `silver_<domain>_<entity>` | `silver_customer_identity` |
| Intermediate | `int_<domain>_<purpose>` | `int_marketing_engagement_rollup` |
| Gold product | `gold_<domain>_<product>_<grain>` | `gold_marketing_customer_360_daily` |
| Snapshot | `snap_<domain>_<entity>` | `snap_customer_account_status` |

## SQL style

- Use common table expressions to separate logical steps.
- Name CTEs for intent, such as `deduplicated_contacts` or `daily_engagement`.
- Avoid `select *` in production models except controlled staging patterns.
- Cast data types explicitly when source systems are inconsistent.
- Prefer deterministic deduplication with documented ordering rules.
- Keep timezone handling explicit.
- Use clear boolean field names such as `is_active_customer` or `has_email_consent`.

## dbt standards

- Add model descriptions and column descriptions for published models.
- Add tests for primary keys, foreign-key-like relationships, accepted values, and critical not-null fields.
- Use source freshness checks for important upstream data.
- Store reusable business logic in macros only when it improves consistency and readability.
- Avoid unnecessary ephemeral complexity for logic that needs easy debugging.
- Materialize models based on access pattern, data volume, and recomputation cost.
- Review generated documentation and lineage as part of pull request review.
- Use exposures or equivalent metadata to connect models to dashboards and activation jobs.

## Snowflake standards

- Use separate warehouses or resource monitors for different workload classes when appropriate.
- Apply query tags or equivalent metadata for traceability.
- Grant access through roles, not individual users.
- Use secure views, masking, row access policies, and tags for sensitive fields where needed.
- Review clustering, search optimization, and materialized views for cost-benefit fit before adoption.
- Avoid long-running transformations on BI-serving warehouses.
- Monitor failed queries, credit consumption, spill behavior, and concurrency pressure.

## Review checklist

Before release, confirm:

- Product owner and technical owner are named.
- Model grain and primary key are documented.
- Critical tests pass.
- Sensitive fields are classified and controlled.
- Freshness expectations are monitored.
- Downstream impact has been reviewed.
- Stakeholder usage notes are accurate.
- Any quantitative benefits are framed as targets or ranges unless measured.
