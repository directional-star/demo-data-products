-- medallion: bronze
-- Template-only dbt model. Replace source placeholders before use.

select
    cast(send_id as varchar) as send_id,
    cast(contact_id as varchar) as contact_id,
    cast(campaign_id as varchar) as campaign_id,
    cast(channel as varchar) as channel,
    cast(sent_at as timestamp_ntz) as sent_at,
    cast(_ingested_at as timestamp_ntz) as ingested_at
from {{ source('raw_marketing', 'campaign_sends') }}
