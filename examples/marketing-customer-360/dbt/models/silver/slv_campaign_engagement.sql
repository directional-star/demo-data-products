-- medallion: silver
-- Template-only dbt model. Normalizes outbound campaign exposure events.

select
    send_id,
    contact_id as customer_id,
    campaign_id,
    lower(channel) as channel,
    sent_at,
    date_trunc('day', sent_at) as sent_date
from {{ ref('brz_campaign_sends') }}
where send_id is not null
  and contact_id is not null
