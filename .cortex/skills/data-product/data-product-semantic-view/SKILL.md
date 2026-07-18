---
name: data-product-semantic-view
description: Skill for designing semantic views, governed metrics, dimensions, and consumer-facing data product interfaces.
---

# Semantic View Skill

Use this skill when defining consumption interfaces.

## Standards

- Semantic views should expose product language, not pipeline internals.
- Metrics must define grain, filters, time dimension, owner, and allowed dimensions.
- Dimensions should have stable names, descriptions, and governance classifications.
- Exposures should identify downstream consumers and review expectations.

## Artifact

Use `templates/semantic-contract.yml` as a template for metric and dimension contracts.
