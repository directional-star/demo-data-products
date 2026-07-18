-- medallion: bronze
-- Template-only dbt model. Replace source placeholders before use.

select
    cast(order_id as varchar) as order_id,
    cast(contact_id as varchar) as contact_id,
    cast(order_total_amount as number(18, 2)) as order_total_amount,
    cast(order_status as varchar) as order_status,
    cast(ordered_at as timestamp_ntz) as ordered_at,
    cast(_ingested_at as timestamp_ntz) as ingested_at
from {{ source('raw_marketing', 'orders') }}
