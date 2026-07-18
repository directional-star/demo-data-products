---
title: Marketing Customer 360 Example PR
kind: pr-description
status: example
medallion_layers:
  - bronze
  - silver
  - gold
---

# PR: Add Marketing Customer 360 Data Product Example

## Summary

Adds a template-only worked example for a Marketing Customer 360 data product, including spec, implementation plan, dbt model examples, Snowflake/Openflow/task/semantic/observability templates, and a standards checklist.

## Medallion coverage

- **Bronze**: source-aligned staging model examples.
- **Silver**: normalized customer, consent, engagement, and order examples.
- **Gold**: activation-safe Customer 360 aggregate example.

## Safety notes

- No real credentials, account IDs, or external endpoints are included.
- All environment-specific values are placeholders.
- Scripts are local-only and use Python standard library modules.

## Validation

Run from the repository root:

```bash
python scripts/data-product-skills/validate-template-safety.py
python scripts/data-product-skills/validate-coco-extensibility.py
python scripts/data-product-skills/validate-coco-skills.py
python scripts/data-product-skills/render-example-artifacts.py --dry-run
```
