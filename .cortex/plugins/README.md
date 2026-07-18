# CoCo Plugin Example

`data-product-plugin.example.json` and `data-product-plugin.js` demonstrate local-only CoCo extensibility metadata for data product workflows.

Safety constraints:

- No network calls.
- No live Snowflake, GitHub, or dbt execution.
- Validation points only to local scripts in `scripts/data-product-skills`.
