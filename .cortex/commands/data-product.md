---
name: data-product
description: Slash command guidance for invoking the CoCo data product parent skill and nested workflow.
---

# `/data-product`

Use this command to start or continue a CoCo data product workflow.

## Suggested prompt

```text
/data-product <product-name or request>
Use .cortex/skills/data-product as the parent skill. Start with standards and GRILL spec, then proceed through ingestion, dbt model, quality, orchestration, semantic view, observability, and delivery PR as needed. Keep production actions manual/template-only.
```

## Expected output

- Short plan naming the nested skills used.
- Reviewable markdown/YAML/SQL templates where relevant.
- Local-only validation notes.
