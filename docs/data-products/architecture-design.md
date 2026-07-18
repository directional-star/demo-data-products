# Architecture Design

## Design principles

- Preserve the current platform where possible; improve how it is organized and operated.
- Separate raw ingestion, standardized business entities, and product-ready consumption layers.
- Use contracts and automated checks before data reaches stakeholders.
- Prefer transparent SQL transformations, modular models, and reviewable changes.
- Treat security, lineage, cost, and operability as first-class architecture concerns.

## Medallion architecture

| Layer | Purpose | Example assets | Quality posture |
| --- | --- | --- | --- |
| Bronze | Land source-aligned data with minimal transformation | Raw CRM account events, web events, support ticket snapshots | Freshness, ingestion completeness, schema drift detection |
| Silver | Clean, conform, deduplicate, and standardize reusable entities | Customer, account, campaign, order, subscription, ticket | Keys, relationships, accepted values, deduplication rules |
| Gold | Publish outcome-specific data products | Customer 360, campaign performance, revenue retention | Product contract tests, semantic metrics, stakeholder documentation |

## Snowflake design practices

Use Snowflake capabilities deliberately:

- Isolate workloads with purpose-specific virtual warehouses for ingestion, transformation, BI, and experimentation.
- Define databases and schemas around lifecycle boundaries such as `RAW`, `ANALYTICS`, and `PRODUCTS` or equivalent domain schemas.
- Use role-based access control with least privilege and clear ownership roles.
- Apply masking policies, row access policies, and tagging for sensitive fields.
- Monitor query history, warehouse usage, and task performance to manage cost.
- Prefer scalable SQL patterns and avoid unnecessary materialization of intermediate models.
- Use clustering or search optimization only when query patterns and volume justify the cost.
- Retain raw data sufficiently for replay while applying retention rules for regulated data.

## dbt design practices

Use dbt to make transformations maintainable:

- Keep staging models source-aligned and lightly transformed.
- Build intermediate models for reusable business logic that should not be exposed directly.
- Publish marts or Gold models with clear grains, owners, and descriptions.
- Add schema tests for uniqueness, not-null keys, accepted values, relationships, and custom business rules.
- Use source freshness where upstream timing matters.
- Document models and columns as part of the same pull request as code changes.
- Use model contracts where downstream stability is required.
- Keep naming conventions consistent and explicit about grain and domain.
- Review lineage before changing shared models.

## Data contracts

A data product contract should specify:

- Input sources and expected source freshness.
- Output model names, grains, primary keys, and business definitions.
- Allowed schema changes and versioning expectations.
- Quality checks required before publication.
- Access roles and sensitive data handling.
- Support and escalation path.

## Consumption patterns

Gold data products can support multiple consumers:

- Executive dashboards.
- Operational BI.
- Reverse ETL and activation.
- Experimentation analysis.
- Machine learning feature exploration.
- Governed extracts for partners or internal teams.

A single product may have multiple interfaces, but each interface should preserve the same core definitions and contract.
