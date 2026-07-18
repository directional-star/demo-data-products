---
name: data-product-grill-spec
description: Skill for producing a GRILL-style data product specification covering goals, interfaces, governance, implementation constraints, and acceptance criteria.
---

# GRILL Spec Skill

Use this skill to turn a request into a reviewable data product specification before implementation.

## Output

Create or update a product spec using `templates/grill-spec-template.md`.

## Required sections

- Product goal, consumers, decisions enabled, and non-goals.
- Source systems, ownership, expected latency, and retention.
- Medallion layer mapping: bronze, silver, gold, semantic view.
- Grain, identifiers, dimensions, facts, metrics, and slowly changing behavior.
- Governance: classification, masking, row access, lineage, ownership, and review path.
- Acceptance criteria: quality checks, observability signals, delivery checklist.

## Review questions

- Is the product contract understandable without reading implementation code?
- Are manual production steps clearly separated from local validation?
- Are breaking changes and migration paths documented?
