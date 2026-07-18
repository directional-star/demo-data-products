-- medallion: gold
-- Template-only dbt model. Activation-safe aggregate for marketing use cases.

with identity as (
    select * from {{ ref('slv_customer_identity') }}
),
orders as (
    select * from {{ ref('slv_order_summary') }}
),
engagement as (
    select
        customer_id,
        count(*) as campaign_send_count,
        max(sent_at) as last_campaign_sent_at
    from {{ ref('slv_campaign_engagement') }}
    group by customer_id
)

select
    identity.customer_id,
    identity.email_hash,
    identity.country_code,
    identity.marketing_opt_in,
    coalesce(orders.completed_order_count, 0) as completed_order_count,
    coalesce(orders.lifetime_value_amount, 0) as lifetime_value_amount,
    orders.last_ordered_at,
    coalesce(engagement.campaign_send_count, 0) as campaign_send_count,
    engagement.last_campaign_sent_at,
    case
        when coalesce(orders.lifetime_value_amount, 0) >= 1000 then 'high_value'
        when coalesce(orders.completed_order_count, 0) > 0 then 'buyer'
        else 'prospect'
    end as lifecycle_segment
from identity
left join orders using (customer_id)
left join engagement using (customer_id)
where identity.marketing_opt_in = true
