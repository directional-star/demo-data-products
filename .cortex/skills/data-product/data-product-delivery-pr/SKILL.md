---
name: data-product-delivery-pr
description: Skill for preparing a reviewable delivery package and PR checklist for CoCo data product changes.
---

# Delivery PR Skill

Use this skill before handing off data product work for review.

## Delivery checklist

- Spec is complete and aligns with implementation artifacts.
- Medallion layers and semantic interfaces are documented.
- Quality plan covers grain, freshness, contracts, and key business rules.
- Observability and manual production runbooks are included where needed.
- No live Snowflake, GitHub, dbt Cloud, or network commands are embedded as agent-executable steps.
- Local-only validation has been run when available.

Use `templates/pr-description.md` for concise review notes.
