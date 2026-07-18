# CoCo Extensibility

## Role of CoCo

CoCo extends the data product workflow with specialized subagents and hooks. The goal is not to replace ownership or review, but to make good practices easier to apply consistently.

## Example subagents

| Subagent | Responsibility | Example outputs |
| --- | --- | --- |
| Discovery | Inspect current repo, models, docs, and patterns | Source summary, candidate product boundaries, duplicate logic hints |
| Architecture | Draft data product architecture and lineage | Bronze/Silver/Gold map, Mermaid diagrams, contract outline |
| dbt | Assist with transformation standards | Model skeletons, YAML docs, tests, compile review notes |
| Snowflake | Review platform design considerations | Role/access checklist, workload isolation notes, cost-risk observations |
| Docs/media | Create stakeholder-facing material | Executive summary, launch notes, examples, FAQs |
| QA/release | Verify readiness before release | Test summary, documentation completeness, release checklist |

## Example hooks

Hooks can run at workflow boundaries:

- **Pre-design hook**: confirm product owner, business outcome, data classification, and source inventory exist.
- **Pre-review hook**: run dbt parse/compile/test commands, check changed models have docs, and summarize lineage impact.
- **Security hook**: detect sensitive columns and confirm masking or access controls are documented.
- **Cost hook**: flag new incremental/full-refresh models, large joins, or warehouse changes for review.
- **Docs hook**: ensure Gold products include stakeholder-facing summaries, usage examples, and support paths.
- **Release hook**: verify tests, freshness checks, owner metadata, and release notes before publication.

## Extension pattern

A new data product capability can be added by defining:

1. The product template or checklist it extends.
2. The subagent responsible for drafting or validating the artifact.
3. The hook that enforces minimum readiness.
4. The human approval point.
5. The telemetry or feedback loop used to improve future recommendations.

## Guardrails

- Agents may draft definitions, but business owners approve them.
- Agents may recommend access controls, but governance owners approve sensitive data handling.
- Agents may generate tests, but engineers validate that tests represent real failure modes.
- Agents may summarize impact, but release owners decide whether to proceed.
- Hooks should be scoped to the repository and task so they do not block unrelated work.

## Example CoCo-assisted change flow

1. Developer asks CoCo to scaffold `marketing_customer_360`.
2. Discovery subagent summarizes available customer, billing, engagement, and consent sources.
3. Architecture subagent drafts medallion mapping and diagrams.
4. dbt subagent proposes staging, Silver, and Gold model names plus tests.
5. Docs/media subagent prepares executive and stakeholder content.
6. Pre-review hooks run compile, tests, documentation checks, lineage summary, and sensitive-field checks.
7. Human reviewers approve business logic, security, and release timing.
