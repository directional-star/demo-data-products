# Process Design

## Lifecycle

1. **Discover**: identify stakeholders, decisions, source systems, current pain points, and success criteria.
2. **Define**: write the product contract, model grain, quality expectations, security needs, and release scope.
3. **Design**: map Bronze, Silver, and Gold assets; define lineage, tests, access roles, and consumption interfaces.
4. **Build**: implement models, tests, documentation, and orchestration changes.
5. **Review**: inspect code, lineage, cost impact, security impact, and stakeholder-facing definitions.
6. **Release**: publish documentation, announce availability, and record known limitations.
7. **Operate**: monitor freshness, failures, usage, cost, and stakeholder feedback.
8. **Improve or retire**: evolve the product with versioning or deprecate it when no longer useful.

## Definition of ready

A data product candidate is ready to build when it has:

- A named business owner and technical owner.
- At least one priority stakeholder use case.
- Known upstream systems and data availability assumptions.
- Initial security classification.
- Draft grain, key fields, and core metrics.
- A target release date or milestone.

## Definition of done

A data product is releasable when it has:

- Passing automated tests for critical keys and business rules.
- Documented model and column definitions.
- Reviewed lineage and downstream impact.
- Approved access controls and sensitive data treatment.
- Freshness and operational monitoring.
- Stakeholder-facing usage notes and examples.
- Release notes and a support channel.

## Engineering practices inspired by modern software delivery

Apply proven software engineering practices to analytics code:

- Small, reviewable changes with clear intent.
- Version control for transformations, tests, documentation, and configuration.
- Continuous integration for parse, compile, test, and documentation checks.
- Refactoring as a normal activity when logic becomes duplicated or unclear.
- Explicit interfaces and contracts between layers.
- Automated regression checks before production release.
- Clear ownership boundaries and operational runbooks.
- Post-incident learning when data quality issues escape.

## CoCo-assisted workflow

CoCo can reduce repetitive work while keeping humans accountable:

- A discovery subagent can summarize existing models, owners, and downstream consumers.
- A design subagent can draft product contracts, model skeletons, and Mermaid diagrams.
- A dbt subagent can propose tests, documentation blocks, and naming improvements.
- A Snowflake subagent can review access, cost, warehouse usage, and sensitive-field handling.
- A docs/media subagent can create stakeholder-facing summaries and launch material.
- Hooks can run before review or release to check compile status, test coverage expectations, documentation completeness, lineage changes, and forbidden file edits.

CoCo should assist and accelerate; it should not silently approve business definitions, access decisions, or production releases without accountable owners.
