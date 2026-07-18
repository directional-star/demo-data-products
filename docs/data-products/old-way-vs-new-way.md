# Old Way vs New Way

## Comparison

| Dimension | Old way: project/request model | New way: data product model |
| --- | --- | --- |
| Primary unit | Ticket, report, extract, or dashboard | Maintained product with owner and roadmap |
| User definition | Implied by requester | Explicit personas and use cases |
| Quality | Often manual or dashboard-level spot checks | Automated tests and service expectations |
| Metric logic | Repeated in many reports | Centralized in reusable Silver and Gold models |
| Documentation | Created after the fact, if time permits | Part of the definition of done |
| Change control | Ad hoc edits and manual coordination | Versioning, code review, lineage impact checks |
| Trust model | Individual expert knowledge | Shared contracts, tests, catalog metadata |
| Delivery | One-off fulfillment | Iterative product lifecycle |
| Governance | Access handled late | Security and classification designed up front |
| Automation | Limited scripts | CoCo subagents and hooks embedded in the workflow |

## Stakeholder narrative

The old way makes every important question feel new. Teams spend time finding the right table, reconciling metric definitions, validating dashboard numbers, and asking the same experts for context.

The new way turns repeated analytical needs into maintained products. Stakeholders know where to go, what the data means, how fresh it is, who owns it, and how to request improvements. Engineering teams can change data safely because tests, lineage, standards, and release practices are built into the workflow.

## Practical migration path

1. Select one high-value business capability.
2. Identify current reports, extracts, models, and pain points.
3. Define the target data product contract.
4. Map raw sources into Bronze, Silver, and Gold layers.
5. Add dbt tests, documentation, ownership metadata, and freshness checks.
6. Review Snowflake access, warehouse sizing, clustering needs, and cost controls.
7. Publish the product with a support path and feedback mechanism.
8. Use CoCo hooks to enforce standards and reduce repetitive delivery work.
