---
title: Marketing Customer 360 Standards Checklist
kind: standards-checklist
status: example
medallion_layers:
  - bronze
  - silver
  - gold
---

# Standards Checklist

Use this checklist before adapting the example to a real data platform.

## General

- [ ] Replace every `${PLACEHOLDER}` with an approved environment-specific value.
- [ ] Keep development, test, and production databases separate.
- [ ] Confirm ownership, support channel, and escalation path.
- [ ] Confirm all source data is authorized for marketing analytics use.

## Medallion layers

- [ ] **Bronze** models preserve source lineage and ingestion metadata.
- [ ] **Silver** models deduplicate records and normalize identifiers.
- [ ] **Silver** models enforce consent and suppression rules before activation.
- [ ] **Gold** models expose only activation-approved Customer 360 attributes.

## Security and governance

- [ ] No secrets, private keys, tokens, or account identifiers are committed.
- [ ] Sensitive fields are classified according to local policy.
- [ ] Role grants follow least privilege.
- [ ] Data sharing and activation destinations are reviewed.

## Observability

- [ ] Freshness targets are defined per source.
- [ ] Row-count and null-rate checks exist for key models.
- [ ] Consent coverage and identifier match-rate checks exist.
- [ ] Alert recipients are placeholders until approved.
