---
name: data-product-openflow-ingest
description: Skill for planning Openflow-style ingestion contracts and safe bronze/silver landing patterns without executing live ingestion.
---

# Openflow Ingest Skill

Use this skill for ingestion design and source contract documentation.

## Guidance

- Define source ownership, schema evolution policy, load cadence, expected volume, and replay behavior.
- Preserve raw payload fidelity in bronze with ingestion metadata.
- Specify idempotency keys and late-arriving record handling before silver modeling.
- Document operational handoffs as manual runbooks, not executable live commands.

## Artifacts

Use `templates/ingest-contract.md` for source contract notes and expected metadata columns.
