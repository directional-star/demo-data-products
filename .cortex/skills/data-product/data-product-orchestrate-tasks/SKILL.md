---
name: data-product-orchestrate-tasks
description: Skill for designing safe task orchestration, dependencies, schedules, and manual runbooks for data products.
---

# Orchestrate Tasks Skill

Use this skill to describe orchestration without executing live systems.

## Design requirements

- Define dependency graph from ingestion through semantic publication.
- State schedule, freshness target, retry behavior, backfill policy, and ownership.
- Separate local validation from production execution.
- Document idempotency and rollback expectations.

## Safety

Do not include executable production commands. Put production task creation or changes in `templates/manual-runbook.md` for human review.
