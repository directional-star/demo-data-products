-- medallion: silver
-- Template-only dbt model. Aggregates completed order behavior by customer.

select
    contact_id as customer_id,
    count(*) as completed_order_count,
    sum(order_total_amount) as lifetime_value_amount,
    max(ordered_at) as last_ordered_at
from {{ ref('brz_orders') }}
where lower(order_status) = 'completed'
group by contact_id
