# Data Product Skills Scripts

Local-only helpers for the `examples/marketing-customer-360` worked example.

## Constraints

- Python standard library only.
- Run from the repository root.
- No Snowflake, GitHub, or dbt SDK imports.
- No network calls.
- No shelling out to `gh`, `snow`, `dbt`, or any other CLI.
- Validators may reference expected `.cortex/skills/...` paths, but this script suite does not create or modify `.cortex/skills`.

## Commands

```bash
python scripts/data-product-skills/validate-template-safety.py
python scripts/data-product-skills/validate-coco-extensibility.py
python scripts/data-product-skills/validate-coco-skills.py
python scripts/data-product-skills/render-example-artifacts.py --example examples/marketing-customer-360 --check
```

To render placeholders into local example artifacts:

```bash
python scripts/data-product-skills/render-example-artifacts.py \
  --values examples/marketing-customer-360/artifacts/render-values.example.json \
  --output-dir examples/marketing-customer-360/artifacts/rendered
```

Rendered files remain examples only. Do not commit rendered files containing environment-specific values from a real deployment.
