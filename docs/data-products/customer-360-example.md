# Marketing Customer 360 Example

## Scenario

Marketing operations wants a trusted Customer 360 product to segment audiences, coordinate campaigns, and understand customer engagement. Today, customer facts are spread across CRM contacts, campaign engagement, order, and consent/opt-in fields.

## Product contract example

| Area | Example |
| --- | --- |
| Product name | `marketing_customer_360` |
| Primary users | Lifecycle marketing, marketing operations, customer success analysts |
| Business purpose | Create consistent customer segments and campaign audiences |
| Grain | One current snapshot row per customer |
| Refresh target | Daily by 07:00 local business timezone |
| Key identifiers | `customer_id`, `email_hash` where permitted |
| Sensitive fields | Email, phone, geography, lifecycle attributes, consent status |
| Access model | Approved marketing roles; restricted PII fields masked by role |
| Critical tests | Unique customer key, valid opt-in flags, lifecycle segment accepted values, non-null customer key |

## Bronze sources

- CRM contact snapshots.
- Email campaign engagement events.
- Marketing opt-in fields from approved CRM/contact sources.

## Silver reusable entities

- `slv_customer_identity`: resolves customer identifiers and permitted contact references.
- `slv_campaign_engagement`: standardizes campaign send and engagement facts.
- `slv_order_summary`: summarizes customer order history for activation-safe segmentation.

## Gold data product

`gld_customer_360` combines reusable entities into one current customer snapshot:

| Field | Description |
| --- | --- |
| `customer_id` | Stable internal customer key |
| `lifecycle_segment` | Current business-approved customer lifecycle segment |
| `campaign_send_count` | Count of campaign sends associated with the customer |
| `last_campaign_sent_at` | Most recent permitted campaign send timestamp |
| `marketing_opt_in` | Whether activation is permitted under current opt-in rules |

## Safe example activation use cases

- Build an audience of opted-in customers with low recent campaign engagement.
- Compare campaign exposure by lifecycle segment and order history.
- Provide marketers with a current governed snapshot for segmentation.

## Example quality checks

- `customer_id` is never null.
- `customer_id` is unique in the current snapshot.
- `lifecycle_segment` only contains approved values.
- `marketing_opt_in` is present and true before activation fields are made available.
- Row counts remain within expected daily variation thresholds unless explained by source changes.

## Stakeholder launch content

### One-paragraph announcement

The Marketing Customer 360 data product is now available for approved marketing users. It provides a current, governed snapshot of customer lifecycle segment, campaign engagement, order history, and opt-in-aware activation fields. Use it for segmentation, campaign planning, dashboarding, and operational analysis where consistent customer definitions are required.

### Usage guidance

Use the Gold product for stakeholder analysis and activation. Use Silver models only when building approved extensions or deeper analytical views. Do not join directly to raw contact or event tables for production audiences unless the product owner approves a new requirement and data governance confirms the access pattern.
