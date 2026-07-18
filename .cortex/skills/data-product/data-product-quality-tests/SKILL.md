---
name: data-product-quality-tests
description: Skill for specifying data quality tests, regression checks, and acceptance gates for data products.
---

# Quality Tests Skill

Use this skill to convert product risk into tests.

## Test categories

- Contract tests: required columns, data types, grain, uniqueness, not-null fields.
- Relationship tests: source-to-mart referential integrity and orphan detection.
- Domain tests: accepted values, valid ranges, state transitions, currency/date rules.
- Freshness tests: source and product latency expectations.
- Regression tests: reconciliations against known totals or sample fixtures.

## Guidance

- Put tests as close as possible to the model or contract they protect.
- Every gold or semantic artifact should have at least grain and freshness coverage.
- Prefer deterministic local validation and static checks in hooks.

Use `templates/quality-plan.md` for planning.
