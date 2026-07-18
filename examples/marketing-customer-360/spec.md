---
title: Marketing Customer 360 Data Product
kind: data-product-spec
owner: marketing-analytics@example.invalid
status: example
medallion_layers:
  - bronze
  - silver
  - gold
skills:
  - .cortex/skills/data-product/SKILL.md
  - .cortex/skills/data-product/data-product-standards/SKILL.md
  - .cortex/skills/data-product/data-product-grill-spec/SKILL.md
  - .cortex/skills/data-product/data-product-openflow-ingest/SKILL.md
  - .cortex/skills/data-product/data-product-dbt-model/SKILL.md
  - .cortex/skills/data-product/data-product-quality-tests/SKILL.md
  - .cortex/skills/data-product/data-product-orchestrate-tasks/SKILL.md
  - .cortex/skills/data-product/data-product-semantic-view/SKILL.md
  - .cortex/skills/data-product/data-product-observability/SKILL.md
  - .cortex/skills/data-product/data-product-delivery-pr/SKILL.md
---

# Marketing Customer 360 Data Product

This worked example shows a plausible customer 360 data product for marketing analytics. It is intentionally template-only: names, schemas, warehouses, and integrations are placeholders and must be replaced before use.

## Purpose

Unify CRM profiles, campaign membership/engagement signals, and order summaries into a governed current Customer 360 table and semantic model for activation and measurement.

## Consumers

- Lifecycle marketing analysts
- Growth experimentation teams
- Customer support analytics partners

## Source domains

| Source | Example placeholder | Notes |
| --- | --- | --- |
| CRM contacts | `${RAW_DATABASE}.${RAW_SCHEMA}.CRM_CONTACTS` | Profile and opt-in attributes |
| Campaign sends | `${RAW_DATABASE}.${RAW_SCHEMA}.CAMPAIGN_SENDS` | Email and paid media exposure |
| Orders | `${RAW_DATABASE}.${RAW_SCHEMA}.ORDERS` | Revenue and recency signals |

## Medallion design

- **Bronze**: lightly typed source-aligned staging models retaining source timestamps and ingestion metadata.
- **Silver**: standardized identity, consent, campaign, and order facts with deduplication and quality checks.
- **Gold**: `customer_360` aggregate with activation-safe attributes and semantic measures.

## Data contract highlights

- Customer identifiers must be pseudonymous or approved business identifiers.
- Marketing opt-in status must be present before an activation segment is exported.
- PII-like columns are represented with placeholders in this example and require classification in a real implementation.
- Freshness target: source ingestion within 4 hours; gold model refresh within 6 hours.

## Expected artifacts

- dbt model examples under `dbt/models/{bronze,silver,gold}`.
- Snowflake DDL template under `templates/snowflake`.
- Openflow ingestion template under `templates/openflow`.
- Task orchestration template under `templates/tasks`.
- Semantic model template under `templates/semantic`.
- Observability checks under `templates/observability`.
