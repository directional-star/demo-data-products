# What Is a Data Product?

A data product is a curated data asset designed, built, documented, and operated for a defined audience and business purpose.

## Data product characteristics

A useful data product is:

- **Outcome-oriented**: tied to a decision, workflow, or customer experience.
- **Owned**: has accountable business and technical owners.
- **Discoverable**: documented in language stakeholders can understand.
- **Trustworthy**: tested for quality, freshness, completeness, and expected relationships.
- **Composable**: built from reusable models and contracts rather than copy-pasted logic.
- **Observable**: monitored for freshness, volume shifts, failures, and downstream impact.
- **Secure by design**: governed with role-based access, masking, minimization, and auditability.
- **Lifecycle-managed**: versioned, reviewed, released, deprecated, and improved over time.

## What it is not

A data product is not merely:

- A dashboard without maintained source models.
- A raw extract sent to business users.
- A one-time analysis notebook.
- A table with no owner, contract, or quality expectations.
- A semantic layer metric that lacks documented upstream lineage.

## Product contract

Each data product should publish a lightweight contract:

| Contract area | Example |
| --- | --- |
| Product name | `customer_360_gold` |
| Users | Marketing operations, lifecycle marketing, customer success |
| Purpose | Segment customers and monitor engagement health |
| Grain | One row per customer per reporting day |
| Refresh | Daily by 07:00 business timezone |
| Quality expectations | Customer key not null, one active profile per customer, valid lifecycle status |
| Access | Approved marketing and customer success roles only |
| Owner | Data product owner and analytics engineering owner |
| Support path | Product channel, issue tracker, documented SLA target |

## Same stack narrative

The model works with the stack already common in modern data teams:

- **Snowflake** for storage, compute isolation, secure data sharing, role-based access, and scalable SQL workloads.
- **dbt** for transformations, tests, documentation, model contracts, semantic definitions, and lineage.
- **Orchestration** for scheduled execution and dependency management.
- **BI and activation tools** for consumption.
- **Catalog and governance tooling** for discovery, ownership, classifications, and audit trails.
- **CoCo** for agent-assisted scaffolding, review, documentation, test creation, and workflow hooks.
