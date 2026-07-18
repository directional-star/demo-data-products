---
title: Marketing Customer 360 Implementation Plan
kind: issue-plan
status: example
medallion_layers:
  - bronze
  - silver
  - gold
---

# Issue Plan: Marketing Customer 360

## Scope

Build a template-first Customer 360 data product demonstrating spec-to-implementation flow without connecting to live Snowflake, Openflow, GitHub, or dbt services.

## Tasks

1. Confirm source placeholders and governance assumptions.
2. Create **bronze** dbt staging models for CRM contacts, campaign sends, and orders.
3. Create **silver** dbt models for normalized identities, campaign engagement facts, and order summaries.
4. Create **gold** dbt model `customer_360` with lifecycle, revenue, and activation-safe attributes.
5. Prepare Snowflake, Openflow, task, semantic, and observability templates.
6. Run local validators from `scripts/data-product-skills`.
7. Review standards checklist before adapting this example to a real environment.

## Acceptance criteria

- All templates use placeholders such as `${DATABASE_NAME}` and contain no real credentials or account identifiers.
- Each model or template clearly labels its medallion layer where applicable.
- Local validators pass from the repository root using Python stdlib only.
- Rendered artifacts can be generated locally without network calls.
