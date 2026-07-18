# Diagrams

Mermaid labels that include punctuation are quoted to keep rendering deterministic across Markdown viewers.

## Medallion data product flow

```mermaid
flowchart LR
  source_crm["CRM: accounts and contacts"] --> bronze["Bronze: source-aligned raw history"]
  source_events["Product events: activity stream"] --> bronze
  source_billing["Billing: subscriptions and invoices"] --> bronze
  source_support["Support: tickets and cases"] --> bronze
  bronze --> silver_identity["Silver: customer identity"]
  bronze --> silver_engagement["Silver: daily engagement"]
  bronze --> silver_subscription["Silver: subscription status"]
  bronze --> silver_consent["Silver: consent status"]
  silver_identity --> gold["Gold: marketing customer 360"]
  silver_engagement --> gold
  silver_subscription --> gold
  silver_consent --> gold
  gold --> dashboard["BI: executive and operational dashboards"]
  gold --> activation["Activation: consent-aware audiences"]
  gold --> analysis["Analysis: governed exploration"]
```

## Data product lifecycle

```mermaid
flowchart TD
  discover["Discover: users, decisions, pain points"] --> define["Define: contract, grain, quality expectations"]
  define --> design["Design: architecture, access, lineage"]
  design --> build["Build: models, tests, docs"]
  build --> review["Review: code, data, security, cost"]
  review --> release["Release: publish, announce, support"]
  release --> operate["Operate: monitor, measure, improve"]
  operate --> define
```

## Same stack, stronger operating model

```mermaid
flowchart TB
  subgraph stack["Existing analytics stack"]
    warehouse["Snowflake: warehouse and governance"]
    dbt["dbt: transformations and tests"]
    orchestrator["Orchestration: schedules and dependencies"]
    catalog["Catalog: discovery and ownership"]
    bi["BI and activation: consumption"]
  end

  subgraph operating_model["Data product operating model"]
    contract["Product contract: users, grain, SLA target"]
    quality["Quality: tests and freshness checks"]
    ownership["Ownership: business and technical owners"]
    lifecycle["Lifecycle: version, release, deprecate"]
  end

  warehouse --> contract
  dbt --> quality
  orchestrator --> lifecycle
  catalog --> ownership
  contract --> product["Trusted data product"]
  quality --> product
  ownership --> product
  lifecycle --> product
  product --> bi
```

## CoCo subagents and hooks

```mermaid
flowchart LR
  request["Request: build or change data product"] --> discovery["Subagent: discovery"]
  discovery --> architecture["Subagent: architecture"]
  architecture --> dbt_agent["Subagent: dbt"]
  dbt_agent --> docs_agent["Subagent: docs and media"]
  docs_agent --> hooks["Hooks: compile, tests, docs, lineage, security"]
  hooks --> human_review["Human review: business, engineering, governance"]
  human_review --> release["Release: monitored data product"]
```

## Risk controls

```mermaid
flowchart TD
  change["Change: model, source, or access update"] --> tests{"Automated tests pass?"}
  tests -- "No: fix before release" --> fix["Fix: code, data, or expectation"]
  fix --> tests
  tests -- "Yes: continue" --> lineage{"Lineage impact reviewed?"}
  lineage -- "No: review consumers" --> impact["Impact review: dashboards and activation"]
  impact --> lineage
  lineage -- "Yes: continue" --> security{"Sensitive data controlled?"}
  security -- "No: add controls" --> controls["Controls: masking, roles, policies"]
  controls --> security
  security -- "Yes: release" --> release["Release with notes and monitoring"]
```
