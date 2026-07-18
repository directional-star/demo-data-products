---
name: data-product-observability
description: Skill for defining observability signals, SLIs, lineage, cost visibility, and incident response expectations for data products.
---

# Observability Skill

Use this skill to make data products operable.

## Required signals

- Freshness by source and product layer.
- Volume and null-rate anomalies on critical entities.
- Test pass/fail summaries tied to ownership.
- Lineage from source to semantic view.
- Cost-sensitive query or warehouse usage assumptions.

## Incident readiness

- Define severity, owner, expected response, and consumer communication path.
- Keep dashboards and alerts as design references unless live systems are explicitly managed outside this skill.

Use `templates/observability-plan.md`.
